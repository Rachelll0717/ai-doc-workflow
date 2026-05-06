from docx import Document
from translator import batch_translate
import shutil
import os

def process(file_path, output_path, target_lang="zh-CN"):
    """
    处理 Word 文档 - 先复制，再处理副本
    """
    print(f"📄 开始处理 DOCX: {file_path}")
    
    # 先复制原文件到输出路径（保留所有格式和图片）
    shutil.copy2(file_path, output_path)
    print(f"📋 已复制原文件到: {output_path}")
    
    # 打开副本进行文本修改
    doc = Document(output_path)
    
    # 收集所有需要翻译的文本
    text_list = []
    run_list = []
    
    # 处理段落
    for paragraph in doc.paragraphs:
        for run in paragraph.runs:
            if run.text and run.text.strip():
                # 跳过可能是图片的 run
                if not run.element.xpath('.//a:blip'):
                    text_list.append(run.text)
                    run_list.append(run)
    
    # 处理表格
    for table in doc.tables:
        for row in table.rows:
            for cell in row.cells:
                for paragraph in cell.paragraphs:
                    for run in paragraph.runs:
                        if run.text and run.text.strip():
                            text_list.append(run.text)
                            run_list.append(run)
    
    print(f"📝 发现 {len(text_list)} 个需要翻译的文本块")
    
    # 批量翻译
    if text_list:
        print(f"🔄 开始批量翻译...")
        translated_list = batch_translate(text_list, target_lang)
        
        # 替换文本
        for i, run in enumerate(run_list):
            if i < len(translated_list):
                run.text = translated_list[i]
        
        print(f"✅ 翻译完成，共修改 {len(translated_list)} 个文本块")
    
    # 保存
    doc.save(output_path)
    print(f"💾 保存成功: {output_path}")
    
    return output_path