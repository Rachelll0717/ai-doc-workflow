"""
图片OCR翻译处理器 - 使用 EasyOCR
"""

import os
import easyocr
from translator import safe_translate

# 全局 Reader 实例（只初始化一次）
_reader = None

def get_reader():
    """获取 EasyOCR Reader 实例（懒加载）"""
    global _reader
    if _reader is None:
        print("📷 正在初始化 EasyOCR 引擎...")
        # 首次运行会自动下载模型（约200MB），需要联网
        _reader = easyocr.Reader(['ch_sim', 'en'])  # 简体中文 + 英文
        print("✅ EasyOCR 引擎已就绪")
    return _reader


def process_image(file_path: str, target_lang: str = "zh-CN") -> dict:
    """
    识别图片中的文字
    """
    print(f"📷 开始处理图片: {file_path}")
    
    try:
        # 获取 OCR 实例
        reader = get_reader()
        
        # 识别图片
        result = reader.readtext(file_path)
        
        if not result:
            return {
                "success": False,
                "error": "未识别到文字",
                "original_text": "",
                "translated_text": "",
                "language": "未知",
                "text_count": 0
            }
        
        # 提取识别的文字
        texts = []
        for detection in result:
            text = detection[1]  # 识别出的文字
            confidence = detection[2]  # 置信度
            texts.append(text)
            print(f"  📝 {text} (置信度: {confidence:.2f})")
        
        original_text = "\n".join(texts)
        print(f"📝 共识别 {len(texts)} 段文字")
        
        # 检测语言
        import re
        has_chinese = bool(re.search('[\u4e00-\u9fff]', original_text))
        has_english = bool(re.search('[a-zA-Z]', original_text))
        
        if has_chinese and not has_english:
            detected_lang = "中文"
        elif has_english and not has_chinese:
            detected_lang = "英文"
        elif has_chinese and has_english:
            detected_lang = "中英混合"
        else:
            detected_lang = "未知"
        
        # 翻译
        need_translate = True
        if target_lang == "zh-CN" and has_chinese:
            need_translate = False
        elif target_lang == "en" and not has_chinese and has_english:
            need_translate = False
        
        if need_translate and original_text.strip():
            translated_text = safe_translate(original_text, target_lang)
        else:
            translated_text = original_text
        
        return {
            "success": True,
            "original_text": original_text,
            "translated_text": translated_text,
            "language": detected_lang,
            "text_count": len(texts)
        }
        
    except Exception as e:
        print(f"❌ 图片处理失败: {e}")
        return {
            "success": False,
            "error": str(e),
            "original_text": "",
            "translated_text": "",
            "language": "未知",
            "text_count": 0
        }


def process(file_path: str, output_path: str = None, target_lang: str = "zh-CN") -> dict:
    """统一处理器接口"""
    return process_image(file_path, target_lang)