"""
PPT/PPTX 翻译处理器
"""

import os
from pptx import Presentation
from translator import safe_translate
import time

def process(file_path: str, output_path: str, target_lang: str = "zh-CN") -> str:
    """
    处理 PPT 文件
    """
    print(f"📊 开始处理 PPT: {file_path}")
    
    try:
        # 尝试打开文件
        prs = Presentation(file_path)
    except Exception as e:
        print(f"❌ 无法打开 PPT 文件: {e}")
        # 如果是格式问题，尝试用 zipfile 检查
        import zipfile
        if zipfile.is_zipfile(file_path):
            raise Exception("PPTX 文件格式有问题，请用 PowerPoint 打开后另存为新文件")
        else:
            raise Exception("文件不是有效的 PPTX 格式，请转换为 .pptx 后重试")
    
    translated_count = 0
    
    for slide_idx, slide in enumerate(prs.slides):
        print(f"📊 处理幻灯片 {slide_idx + 1}/{len(prs.slides)}")
        
        for shape in slide.shapes:
            if not shape.has_text_frame:
                continue
            
            for paragraph in shape.text_frame.paragraphs:
                for run in paragraph.runs:
                    if run.text and run.text.strip():
                        text = run.text.strip()
                        
                        if len(text) <= 2 or text.isdigit():
                            continue
                        
                        try:
                            translated = safe_translate(text, target_lang)
                            if translated and translated != text:
                                run.text = translated
                                translated_count += 1
                                print(f"  ✅ 翻译: {text[:30]}...")
                            time.sleep(0.05)
                        except Exception as e:
                            print(f"  ❌ 翻译失败: {e}")
    
    print(f"📊 翻译完成: {translated_count} 处")
    
    prs.save(output_path)
    print(f"💾 保存成功: {output_path}")
    
    return output_path