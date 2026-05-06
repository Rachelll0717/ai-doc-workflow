"""
PDF 报告导出模块
"""

import os
from datetime import datetime
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.units import mm
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import platform

def get_chinese_font():
    """获取中文字体"""
    system = platform.system()
    
    if system == "Windows":
        font_paths = [
            "C:/Windows/Fonts/simsun.ttc",
            "C:/Windows/Fonts/msyh.ttc",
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
    
    return 'Helvetica'


def export_analysis_report(analysis_result, filename, target_lang, output_path):
    """
    导出分析报告为 PDF
    """
    font_name = get_chinese_font()
    
    # 使用横向页面
    page_size = landscape(A4)
    
    doc = SimpleDocTemplate(
        output_path,
        pagesize=page_size,
        topMargin=15*mm,
        bottomMargin=15*mm,
        leftMargin=15*mm,
        rightMargin=15*mm
    )
    
    styles = getSampleStyleSheet()
    
    # 主标题样式
    main_title_style = ParagraphStyle(
        'MainTitleStyle',
        parent=styles['Title'],
        fontName=font_name,
        fontSize=20,
        alignment=TA_CENTER,
        spaceAfter=15*mm,
        textColor=colors.HexColor('#1f2937')
    )
    
    # 标题样式
    title_style = ParagraphStyle(
        'TitleStyle',
        parent=styles['Heading1'],
        fontName=font_name,
        fontSize=14,
        spaceBefore=8*mm,
        spaceAfter=4*mm,
        textColor=colors.HexColor('#3b82f6')
    )
    
    # 正文样式
    body_style = ParagraphStyle(
        'BodyStyle',
        parent=styles['Normal'],
        fontName=font_name,
        fontSize=10,
        leading=16,
        textColor=colors.HexColor('#374151'),
        alignment=TA_LEFT
    )
    
    story = []
    
    # 主标题
    story.append(Paragraph("📊 文档分析报告", main_title_style))
    story.append(Spacer(1, 5*mm))
    
    # 基本信息
    display_filename = filename[:60] + "..." if len(filename) > 60 else filename
    info_data = [
        ["原文件名:", display_filename],
        ["分析时间:", datetime.now().strftime("%Y-%m-%d %H:%M:%S")],
        ["目标语言:", target_lang],
    ]
    
    info_table = Table(info_data, colWidths=[35*mm, 120*mm])
    info_table.setStyle(TableStyle([
        ('FONTNAME', (0, 0), (-1, -1), font_name),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('TEXTCOLOR', (0, 0), (0, -1), colors.HexColor('#6b7280')),
        ('TEXTCOLOR', (1, 0), (1, -1), colors.HexColor('#1f2937')),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
    ]))
    story.append(info_table)
    story.append(Spacer(1, 8*mm))
    
    # 智能摘要
    summarize = analysis_result.get('summarize')
    if summarize and summarize.strip():
        story.append(Paragraph("📝 一、智能摘要", title_style))
        story.append(Spacer(1, 2*mm))
        content = summarize.replace('\n', '<br/>')
        story.append(Paragraph(content, body_style))
        story.append(Spacer(1, 8*mm))
    else:
        story.append(Paragraph("📝 一、智能摘要", title_style))
        story.append(Spacer(1, 2*mm))
        story.append(Paragraph("暂无摘要内容", body_style))
        story.append(Spacer(1, 8*mm))
    
    # 关键词
    keywords = analysis_result.get('keywords', [])
    if keywords and len(keywords) > 0:
        story.append(Paragraph("🏷️ 二、关键词提取", title_style))
        story.append(Spacer(1, 2*mm))
        keywords_html = "、".join(keywords)
        story.append(Paragraph(keywords_html, body_style))
        story.append(Spacer(1, 8*mm))
    else:
        story.append(Paragraph("🏷️ 二、关键词提取", title_style))
        story.append(Spacer(1, 2*mm))
        story.append(Paragraph("暂无关键词", body_style))
        story.append(Spacer(1, 8*mm))
    
    # 文档分类
    classify = analysis_result.get('classify')
    if classify:
        story.append(Paragraph("📂 三、文档分类", title_style))
        story.append(Spacer(1, 2*mm))
        
        if isinstance(classify, dict):
            category = classify.get('category', '未知')
            confidence = classify.get('confidence', 0)
            story.append(Paragraph(f"文档类别：{category}", body_style))
            if confidence:
                story.append(Paragraph(f"置信度：{confidence}%", body_style))
        else:
            story.append(Paragraph(str(classify), body_style))
        story.append(Spacer(1, 8*mm))
    else:
        story.append(Paragraph("📂 三、文档分类", title_style))
        story.append(Spacer(1, 2*mm))
        story.append(Paragraph("暂无分类结果", body_style))
        story.append(Spacer(1, 8*mm))
    
    # 翻译结果
    translated = analysis_result.get('translated')
    if translated and translated.strip():
        story.append(Paragraph("🌐 四、翻译结果", title_style))
        story.append(Spacer(1, 2*mm))
        content = translated[:2500]
        content = content.replace('\n', '<br/>')
        story.append(Paragraph(content, body_style))
        if len(translated) > 2500:
            story.append(Paragraph("<i>...（内容过长，已截断）</i>", body_style))
        story.append(Spacer(1, 8*mm))
    
    # 页脚
    footer_style = ParagraphStyle(
        'FooterStyle',
        parent=styles['Normal'],
        fontName=font_name,
        fontSize=9,
        alignment=TA_CENTER,
        textColor=colors.HexColor('#9ca3af')
    )
    story.append(Spacer(1, 15*mm))
    story.append(Paragraph("— 报告生成于 AI 智能文档助手 —", footer_style))
    
    # 生成 PDF
    doc.build(story)
    
    return output_path