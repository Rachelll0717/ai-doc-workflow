import openpyxl
from translator import safe_translate
import time

def process(file_path, output_path, target_lang="zh-CN"):
    """
    处理大型 Excel 文件 - 保持格式，分批翻译
    """
    print(f"📊 开始处理 Excel: {file_path}")
    
    # 加载工作簿（保持格式）
    wb = openpyxl.load_workbook(file_path)
    
    total_translated = 0
    
    for sheet_name in wb.sheetnames:
        ws = wb[sheet_name]
        print(f"📊 处理工作表: {sheet_name}")
        
        # 收集所有需要翻译的文本
        cells_to_translate = []
        texts_to_translate = []
        
        for row in ws.iter_rows():
            for cell in row:
                if cell.value and isinstance(cell.value, str):
                    text = cell.value.strip()
                    # 只翻译有意义的文本（长度 > 2，不是纯数字）
                    if len(text) > 2 and not text.isdigit():
                        # 跳过已经是中文的文本
                        if not any('\u4e00' <= char <= '\u9fff' for char in text[:10]):
                            cells_to_translate.append(cell)
                            texts_to_translate.append(text)
        
        print(f"📝 发现 {len(texts_to_translate)} 个需要翻译的单元格")
        
        # 分批翻译（每批 5 个，避免超时）
        batch_size = 5
        for i in range(0, len(texts_to_translate), batch_size):
            batch_texts = texts_to_translate[i:i+batch_size]
            batch_cells = cells_to_translate[i:i+batch_size]
            
            print(f"🔄 翻译批次 {i//batch_size + 1}/{(len(texts_to_translate)-1)//batch_size + 1}")
            
            # 逐个翻译（更稳定）
            for j, (cell, text) in enumerate(zip(batch_cells, batch_texts)):
                try:
                    print(f"  📝 {text[:50]}...")
                    translated = safe_translate(text, target_lang)
                    if translated and translated != text:
                        cell.value = translated
                        total_translated += 1
                    time.sleep(0.5)  # 避免 API 限流
                except Exception as e:
                    print(f"  ❌ 翻译失败: {e}")
                    # 保留原文
                    pass
        
        print(f"  ✅ 工作表 '{sheet_name}' 完成")
    
    # 保存
    wb.save(output_path)
    print(f"💾 保存成功: {output_path}")
    print(f"📊 总计翻译: {total_translated} 个单元格")
    
    return output_path