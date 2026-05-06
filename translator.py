from deep_translator import GoogleTranslator
from concurrent.futures import ThreadPoolExecutor, as_completed
import time
from cache_manager import cache

def safe_translate(text, target_lang="zh-CN", max_retries=3):
    """单个文本翻译，带重试机制和缓存"""
    if text is None:
        return ""
    
    if not isinstance(text, str):
        text = str(text)
    
    if not text or not text.strip():
        return text
    
    # 检查是否已经是中文（如果目标语言是中文）
    chinese_count = sum(1 for c in text if '\u4e00' <= c <= '\u9fff')
    if target_lang == "zh-CN" and len(text) > 0 and chinese_count / len(text) > 0.3:
        print(f"⏭️ 跳过已是中文: {text[:50]}...")
        return text
    
    # 截取前500字符用于缓存
    cache_text = text[:500]
    
    # 1. 检查缓存
    cached = cache.get(cache_text, target_lang)
    if cached:
        return cached
    
    # 2. 调用翻译 API
    for attempt in range(max_retries):
        try:
            # 限制文本长度，避免超过 API 限制
            text_to_translate = text[:3000]
            
            translator = GoogleTranslator(source='auto', target=target_lang)
            translated = translator.translate(text_to_translate)
            
            # 如果翻译结果包含分隔符，说明有问题
            if '|||' in translated:
                time.sleep(1)
                continue
            
            # 保存到缓存
            cache.set(cache_text, target_lang, translated)
            return translated
            
        except Exception as e:
            print(f"翻译失败 (尝试 {attempt+1}/{max_retries}): {e}")
            time.sleep(2)
    
    return text  # 失败时返回原文


def batch_translate(texts, target_lang="zh-CN", max_workers=3):
    """批量翻译文本 - 使用缓存 + 并发"""
    if not texts:
        return []
    
    results = []
    
    # 先检查缓存，找出需要翻译的文本
    need_translate = []
    need_indexes = []
    cached_results = [None] * len(texts)
    
    for i, text in enumerate(texts):
        if text is None:
            cached_results[i] = ""
        elif not text or not text.strip():
            cached_results[i] = text
        else:
            # 检查是否已经是中文
            chinese_count = sum(1 for c in text if '\u4e00' <= c <= '\u9fff')
            if target_lang == "zh-CN" and len(text) > 0 and chinese_count / len(text) > 0.3:
                cached_results[i] = text
                print(f"⏭️ 跳过已是中文: {text[:30]}...")
            else:
                # 检查缓存
                cache_text = text[:500]
                cached = cache.get(cache_text, target_lang)
                if cached:
                    cached_results[i] = cached
                else:
                    need_translate.append(text)
                    need_indexes.append(i)
    
    print(f"📝 总 {len(texts)} 段，缓存命中 {len(texts) - len(need_translate)} 段，需翻译 {len(need_translate)} 段")
    
    # 翻译需要翻译的文本
    if need_translate:
        with ThreadPoolExecutor(max_workers=max_workers) as executor:
            future_to_index = {
                executor.submit(safe_translate, text, target_lang): idx 
                for idx, text in enumerate(need_translate)
            }
            
            for future in as_completed(future_to_index):
                orig_idx = need_indexes[future_to_index[future]]
                try:
                    translated = future.result()
                    cached_results[orig_idx] = translated
                except Exception as e:
                    print(f"翻译任务失败: {e}")
                    cached_results[orig_idx] = need_translate[future_to_index[future]]
    
    return cached_results


def translate_text(text: str, target_lang="zh-CN"):
    """翻译单段文本"""
    return safe_translate(text, target_lang)