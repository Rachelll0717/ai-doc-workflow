# import os
# from translator import batch_translate

# def process(file_path, output_path, target_lang="zh-CN"):
#     """
#     处理 TXT 文件
#     """
#     print(f"📄 开始处理 TXT 文件: {file_path}")
    
#     # 读取原文件（尝试多种编码）
#     content = None
#     encodings = ['utf-8', 'gbk', 'gb2312', 'latin-1']
    
#     for encoding in encodings:
#         try:
#             with open(file_path, 'r', encoding=encoding) as f:
#                 content = f.read()
#             print(f"✅ 使用编码 {encoding} 读取成功")
#             break
#         except UnicodeDecodeError:
#             continue
    
#     if content is None:
#         raise Exception("无法读取文件，尝试的编码都失败了")
    
#     # 按段落分割（保留空行）
#     paragraphs = content.split('\n\n')
    
#     # 过滤空段落
#     non_empty_paragraphs = []
#     empty_indices = []
    
#     for i, p in enumerate(paragraphs):
#         if p.strip():
#             non_empty_paragraphs.append(p)
#         else:
#             empty_indices.append(i)
    
#     print(f"📝 共 {len(paragraphs)} 个段落，其中 {len(non_empty_paragraphs)} 个非空段落")
    
#     # 批量翻译非空段落
#     if non_empty_paragraphs:
#         translated_paragraphs = batch_translate(non_empty_paragraphs, target_lang)
#         print(f"✅ 翻译完成，共 {len(translated_paragraphs)} 段")
#     else:
#         translated_paragraphs = []
    
#     # 重新组合（保留空行位置）
#     result_paragraphs = []
#     trans_idx = 0
    
#     for i, p in enumerate(paragraphs):
#         if p.strip():
#             if trans_idx < len(translated_paragraphs):
#                 result_paragraphs.append(translated_paragraphs[trans_idx])
#                 trans_idx += 1
#             else:
#                 result_paragraphs.append(p)
#         else:
#             result_paragraphs.append(p)  # 保留空行
    
#     # 重新组合内容
#     translated_content = '\n\n'.join(result_paragraphs)
    
#     # 确保输出路径是 .txt 格式
#     if not output_path.endswith('.txt'):
#         output_path = output_path.replace('.docx', '.txt')
#         output_path = output_path.replace('.pdf', '.txt')
#         output_path = output_path.replace('.xlsx', '.txt')
    
#     # 保存翻译后的文件
#     with open(output_path, 'w', encoding='utf-8') as f:
#         f.write(translated_content)
    
#     print(f"💾 保存到: {output_path}")
    
#     return output_path

import os
import time
from translator import safe_translate

def process(file_path, output_path, target_lang="zh-CN"):
    """
    处理 TXT 文件
    """
    print(f"📄 开始处理 TXT: {file_path}")
    
    # 确保输出是 .txt 格式
    base = os.path.splitext(output_path)[0]
    output_path = f"{base}.txt"
    print(f"📝 输出路径: {output_path}")
    
    # 读取文件
    content = None
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
    except UnicodeDecodeError:
        try:
            with open(file_path, 'r', encoding='gbk') as f:
                content = f.read()
        except Exception as e:
            print(f"读取失败: {e}")
            return None
    
    if content is None:
        return None
    
    print(f"📝 原文长度: {len(content)} 字符")
    
    # 按段落分割
    paragraphs = content.split('\n\n')
    print(f"📝 共 {len(paragraphs)} 个段落")
    
    # 翻译每个段落
    translated_paragraphs = []
    for i, para in enumerate(paragraphs):
        if para.strip():
            print(f"🔄 翻译段落 {i+1}/{len(paragraphs)}...")
            translated = safe_translate(para, target_lang)
            translated_paragraphs.append(translated)
            time.sleep(0.5)  # 避免 API 限流
        else:
            translated_paragraphs.append(para)
    
    # 重新组合
    result = '\n\n'.join(translated_paragraphs)
    
    # 保存文件（确保文件被正确关闭）
    try:
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(result)
        print(f"💾 保存成功: {output_path}")
    except Exception as e:
        print(f"保存失败: {e}")
        return None
    
    return output_path