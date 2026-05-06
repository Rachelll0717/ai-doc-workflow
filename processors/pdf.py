"""
PDF 翻译处理器 - 生成 PDF 输出
"""

import os
import PyPDF2
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from translator import safe_translate
import platform

def get_chinese_font():
    """获取中文字体"""
    system = platform.system()
    
    if system == "Windows":
        font_paths = [
            "C:/Windows/Fonts/simsun.ttc",  # 宋体
            "C:/Windows/Fonts/msyh.ttc",    # 微软雅黑
        ]
    elif system == "Darwin":  # macOS
        font_paths = [
            "/System/Library/Fonts/PingFang.ttc",
        ]
    else:  # Linux
        font_paths = [
            "/usr/share/fonts/truetype/droid/DroidSansFallbackFull.ttf",
        ]
    
    for font_path in font_paths:
        if os.path.exists(font_path):
            try:
                pdfmetrics.registerFont(TTFont('ChineseFont', font_path))
                return 'ChineseFont'
            except:
                continue
    
    # 如果没有中文字体，返回默认字体
    return 'Helvetica'

def process(file_path: str, output_path: str, target_lang: str = "zh-CN") -> str:
    """处理 PDF 文件，生成翻译后的 PDF"""
    print(f"📄 开始处理 PDF: {file_path}")
    
    # 确保输出路径是 .pdf
    if not output_path.endswith('.pdf'):
        output_path = output_path.replace('.txt', '.pdf')
    
    # 提取原 PDF 中的文本
    text = ""
    with open(file_path, 'rb') as f:
        reader = PyPDF2.PdfReader(f)
        for page_num, page in enumerate(reader.pages):
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n\n"
            print(f"📄 处理第 {page_num + 1} 页")
    
    if not text.strip():
        print("⚠️ 未提取到文本")
        # 创建错误提示 PDF
        doc = SimpleDocTemplate(output_path, pagesize=A4)
        story = []
        story.append(Paragraph("无法提取 PDF 中的文本", ParagraphStyle('Title', fontName='Helvetica', fontSize=16)))
        story.append(Paragraph("可能是扫描件或图片格式，请使用 OCR 功能。", ParagraphStyle('Body', fontName='Helvetica', fontSize=12)))
        doc.build(story)
        return output_path
    
    # 翻译
    print(f"📝 原文长度: {len(text)} 字符，开始翻译...")
    translated = safe_translate(text[:8000], target_lang)
    
    # 创建 PDF
    font_name = get_chinese_font()
    
    # 样式
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontName=font_name,
        fontSize=16,
        textColor=colors.HexColor('#1f2937'),
        spaceAfter=20
    )
    body_style = ParagraphStyle(
        'CustomBody',
        parent=styles['Normal'],
        fontName=font_name,
        fontSize=11,
        leading=18,
        textColor=colors.HexColor('#374151')
    )
    
    # 构建 PDF
    doc = SimpleDocTemplate(output_path, pagesize=A4, topMargin=20*mm, bottomMargin=20*mm)
    story = []
    
    # 标题
    story.append(Paragraph(f"翻译结果：{os.path.basename(file_path)}", title_style))
    story.append(Spacer(1, 10))
    
    # 翻译内容
    lines = translated.split('\n')
    for line in lines:
        if line.strip():
            # 转义特殊字符
            line = line.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
            story.append(Paragraph(line, body_style))
            story.append(Spacer(1, 5))
        else:
            story.append(Spacer(1, 10))
    
    doc.build(story)
    print(f"💾 保存成功: {output_path}")
    return output_path