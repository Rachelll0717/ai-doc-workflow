import os
import re
from translator import batch_translate

def process(file_path, output_path, target_lang="zh-CN"):
    """
    处理 Markdown 文件
    保留 Markdown 语法，只翻译纯文本内容
    """
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # 提取需要翻译的文本块
    # 跳过代码块、链接等
    lines = content.split('\n')
    translated_lines = []
    
    for line in lines:
        # 跳过代码块
        if line.strip().startswith('```'):
            translated_lines.append(line)
            continue
        
        # 跳过链接
        if re.match(r'^\[.*\]\(.*\)$', line.strip()):
            translated_lines.append(line)
            continue
        
        # 翻译纯文本行
        if line.strip() and not line.strip().startswith('#'):
            translated = batch_translate([line], target_lang)[0]
            translated_lines.append(translated)
        else:
            # 保留标题、空行等
            translated_lines.append(line)
    
    translated_content = '\n'.join(translated_lines)
    
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(translated_content)
    
    return output_path