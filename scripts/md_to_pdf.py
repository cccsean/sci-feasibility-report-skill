#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Markdown -> 排版 PDF(reportlab)。
用法: python3 md_to_pdf.py <md路径> <输出pdf路径> [标题] [页眉] [副标题]
图片路径相对 MD 文件所在目录;支持中文(宋体/STSong-Light 回退)、表格、
标题、引用块、代码块。
"""

import re
import sys
from pathlib import Path

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, Frame, PageTemplate, Paragraph,
                                Spacer, Image, Table, TableStyle, KeepTogether,
                                HRFlowable)

PAGE_W, PAGE_H = A4
MARGIN = 18 * mm
MAX_W = PAGE_W - 2 * MARGIN

FONT = "Songti"
BOLD = "Songti-Bold"
EN_FONT = "TimesNR"
try:
    pdfmetrics.registerFont(TTFont(FONT, "/System/Library/Fonts/Supplemental/Songti.ttc",
                                   subfontIndex=6))
    pdfmetrics.registerFont(TTFont(BOLD, "/System/Library/Fonts/Supplemental/Songti.ttc",
                                   subfontIndex=1))
    pdfmetrics.registerFont(TTFont(EN_FONT,
                                   "/System/Library/Fonts/Supplemental/Times New Roman.ttf"))
except Exception:
    pdfmetrics.registerFont(UnicodeCIDFont("STSong-Light"))
    FONT = BOLD = EN_FONT = "STSong-Light"


S = {
    "title": ParagraphStyle("title", fontName=BOLD, fontSize=20, leading=28,
                            alignment=TA_CENTER, spaceAfter=12),
    "subtitle": ParagraphStyle("subtitle", fontName=FONT, fontSize=13,
                               leading=21, alignment=TA_CENTER,
                               textColor=colors.HexColor("#2c3e50"), spaceAfter=10),
    "h1": ParagraphStyle("h1", fontName=BOLD, fontSize=17, leading=24,
                         textColor=colors.HexColor("#1a5276"), spaceBefore=18, spaceAfter=8),
    "h2": ParagraphStyle("h2", fontName=BOLD, fontSize=14, leading=21,
                         textColor=colors.HexColor("#21618c"), spaceBefore=14, spaceAfter=6),
    "h3": ParagraphStyle("h3", fontName=BOLD, fontSize=12, leading=19,
                         textColor=colors.HexColor("#2e86c1"), spaceBefore=10, spaceAfter=4),
    "body": ParagraphStyle("body", fontName=FONT, fontSize=10.5, leading=19,
                           alignment=TA_LEFT, spaceAfter=8),
    "caption": ParagraphStyle("caption", fontName=FONT, fontSize=9, leading=15,
                              textColor=colors.HexColor("#555555"), spaceAfter=14,
                              leftIndent=8, rightIndent=8),
    "note": ParagraphStyle("note", fontName=FONT, fontSize=9.5, leading=16,
                           textColor=colors.HexColor("#555555"), leftIndent=10,
                           rightIndent=10, spaceAfter=12,
                           backColor=colors.HexColor("#f4f6f7"), borderPadding=6),
    "bullet": ParagraphStyle("bullet", fontName=FONT, fontSize=10.5, leading=19,
                             leftIndent=20, firstLineIndent=-8, spaceAfter=6),
    "code": ParagraphStyle("code", fontName=FONT, fontSize=9, leading=13,
                           backColor=colors.HexColor("#f8f9f9"),
                           borderColor=colors.HexColor("#cccccc"), borderWidth=0.5,
                           borderPadding=6, spaceAfter=8),
    "tcell": ParagraphStyle("tcell", fontName=FONT, fontSize=9, leading=14),
    "tcell_h": ParagraphStyle("tcell_h", fontName=FONT, fontSize=9, leading=14,
                              textColor=colors.white),
}


def inline(text):
    text = re.sub(r"\*\*(.+?)\*\*", r"\1", text)
    text = re.sub(r"(?<!\*)\*(?!\*)(.+?)(?<!\*)\*(?!\*)", r"\1", text)
    text = re.sub(r"`([^`]+)`", r"\1", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = text.replace("•", "·")
    text = text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    text = re.sub(
        r"[A-Za-z0-9][A-Za-z0-9.\-/+]*",
        lambda m: f'<font name="{EN_FONT}">{m.group(0)}</font>', text,
    )
    return text


def parse_table(block):
    rows = []
    for line in block:
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if all(re.fullmatch(r":?-{2,}:?", c) for c in cells):
            continue
        rows.append(cells)
    if not rows:
        return None
    ncol = max(len(r) for r in rows)
    rows = [r + [""] * (ncol - len(r)) for r in rows]
    data = [[Paragraph(inline(c), S["tcell_h"] if i == 0 else S["tcell"])
             for c in r] for i, r in enumerate(rows)]
    tbl = Table(data, colWidths=[MAX_W / ncol] * ncol, repeatRows=1)
    tbl.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1a5276")),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#999999")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1),
         [colors.white, colors.HexColor("#eef3f8")]),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]))
    return tbl


def add_image(md_dir, path, caption):
    img = Image(str(md_dir / path))
    iw, ih = img.imageWidth, img.imageHeight
    scale = min(MAX_W / iw, (PAGE_H - 120 * mm) / ih, 1.0)
    img.drawWidth = iw * scale
    img.drawHeight = ih * scale
    return KeepTogether([img, Paragraph(caption, S["caption"])])


def build(md_path, out_path, title, header_label, subtitle):
    MD = Path(md_path)
    md_dir = MD.resolve().parent
    lines = MD.read_text(encoding="utf-8").splitlines()
    story = []
    para = []
    table_block = []
    in_table = False
    in_code = False
    code_lines = []

    def flush_para():
        nonlocal para
        if not para:
            return
        story.append(Paragraph(inline(" ".join(x.strip() for x in para)), S["body"]))
        para = []

    for raw in lines:
        line = raw.rstrip()
        if line.startswith("```"):
            if in_code:
                story.append(Paragraph(inline("<br/>".join(code_lines)), S["code"]))
                in_code = False
                code_lines = []
            else:
                flush_para()
                in_code = True
            continue
        if in_code:
            code_lines.append(line)
            continue
        if line.startswith("|"):
            if not in_table:
                flush_para()
                in_table = True
                table_block = []
            table_block.append(line)
            continue
        if in_table:
            tbl = parse_table(table_block)
            if tbl:
                story.append(tbl)
                story.append(Spacer(1, 6))
            in_table, table_block = False, []
        if not line.strip():
            flush_para()
            continue
        if line.startswith("# "):
            flush_para(); story.append(Paragraph(inline(line[2:]), S["h1"]))
        elif line.startswith("## "):
            flush_para(); story.append(Paragraph(inline(line[3:]), S["h2"]))
        elif line.startswith("### "):
            flush_para(); story.append(Paragraph(inline(line[4:]), S["h3"]))
        elif line.startswith("---"):
            flush_para(); story.append(HRFlowable(width="100%", thickness=0.8,
                                                  color=colors.HexColor("#bdc3c7"),
                                                  spaceBefore=6, spaceAfter=6))
        elif line.startswith("> "):
            flush_para(); story.append(Paragraph(inline(line[2:]), S["note"]))
        elif re.match(r"^\s*!\[", line):
            flush_para()
            m = re.match(r"!\[([^\]]*)\]\(([^)]+)\)", line)
            if m:
                story.append(add_image(md_dir, m.group(2), f"*{m.group(1)}*"))
        elif re.match(r"^\s*\d+\.\s", line):
            flush_para()
            num = int(re.match(r"^\s*(\d+)\.\s", line).group(1))
            rest = re.sub(r"^\s*\d+\.\s", "", line)
            story.append(Paragraph(f"{num}. {inline(rest)}", S["bullet"]))
        elif re.match(r"^\s*[-*]\s", line):
            flush_para()
            story.append(Paragraph("• " + inline(re.sub(r"^\s*[-*]\s", "", line)),
                                   S["bullet"]))
        else:
            para.append(line)
    flush_para()
    if in_table and table_block:
        tbl = parse_table(table_block)
        if tbl:
            story.append(tbl)

    def on_page(canvas, doc):
        canvas.saveState()
        canvas.setFont(FONT, 8)
        canvas.setFillColor(colors.HexColor("#888888"))
        canvas.drawCentredString(PAGE_W / 2, 10 * mm, f"第 {doc.page} 页")
        canvas.drawString(MARGIN, PAGE_H - 12 * mm, header_label)
        canvas.setLineWidth(0.5)
        canvas.line(MARGIN, PAGE_H - 14 * mm, PAGE_W - MARGIN, PAGE_H - 14 * mm)
        canvas.restoreState()

    doc = BaseDocTemplate(str(out_path), pagesize=A4,
                          leftMargin=MARGIN, rightMargin=MARGIN,
                          topMargin=20 * mm, bottomMargin=16 * mm, title=title)
    frame = Frame(MARGIN, 16 * mm, PAGE_W - 2 * MARGIN, PAGE_H - 36 * mm, id="f")
    doc.addPageTemplates([PageTemplate(id="p", frames=[frame], onPage=on_page)])
    story.insert(0, Spacer(1, 20))
    if subtitle:
        story.insert(0, Paragraph(inline(subtitle.replace("\n", "<br/>")), S["subtitle"]))
    story.insert(0, Paragraph(title, S["title"]))
    doc.build(story)
    print("saved", out_path)


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit("用法: python3 md_to_pdf.py <md路径> <输出pdf路径> [标题] [页眉] [副标题]")
    md = sys.argv[1]
    out = sys.argv[2]
    title = sys.argv[3] if len(sys.argv) > 3 else Path(md).stem
    header = sys.argv[4] if len(sys.argv) > 4 else title
    subtitle = sys.argv[5] if len(sys.argv) > 5 else ""
    build(md, out, title, header, subtitle)
