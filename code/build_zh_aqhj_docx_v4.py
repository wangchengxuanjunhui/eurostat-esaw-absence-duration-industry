# -*- coding: utf-8 -*-
"""按《安全与环境学报》投稿须知（2023-11-29，存档 journal_forms/aqhj_投稿须知.txt）
把 Manuscript_zh_v4_安全与环境学报.md 排成单栏 Word 投稿稿（A4）。

要点（投稿须知 3.1-3.5、4、5）：
- 论文单栏排版，Word 格式，给出第一作者、通信作者简介、电话、E-mail；
- 题名 ≤25 字；中文摘要 ≤300 字；英文摘要 ≥300 实词；关键词 3-8 个且首词为二级学科名；
- 图表精简，三线表，图件 600 dpi 源 PNG 嵌入；量符号斜体由正文写法承担，排版不改正文文字与数字；
- 顺序编码制，GB/T 7714—2025，中文文献同时给出中英文著录。

排版不改 Manuscript_zh_v4_安全与环境学报.md 的正文文字与数字；英文题名、作者与单位
沿用 Manuscript_zh_v2_期刊排版.docx 的同义英文题名（WANG Chengxuan）与单位英文译名。
"""
import re, sys, copy, json, tempfile, zipfile, subprocess, hashlib
from pathlib import Path
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from PIL import Image as _PILImage

sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-Eurostat缺勤时长行业")
SRC_MD = ROOT / "Manuscript_zh_v4_安全与环境学报.md"
FIG_DIR = ROOT / "figures_zh_v1"
OUT_DOCX = ROOT / "Manuscript_zh_v4_安全与环境学报_投稿排版.docx"
OUT_CHECK = ROOT / "build_zh_aqhj_docx_v4_check.json"
PANDOC = r"C:\Users\ThinkBook\Tools\pandoc\pandoc.exe"

FONT_CN = "宋体"
FONT_HEI = "黑体"
FONT_EN = "Times New Roman"
BODY = 10.5        # 五号
SMALL = 9.0        # 小五
TINY = 8.0         # 表格内文字
REF = 9.0
BODY_LEADING = Pt(15.5)
REF_LEADING = Pt(13.0)
MARGIN_CM = 2.5
TEXT_WIDTH_CM = 21.0 - 2 * MARGIN_CM   # 16.0 cm
FIG_WIDTH_CM = 15.0   # 15.5 cm 时图1+图2 合计 706 pt 超过 700 pt 版心，图2 被推到次页留下整页空白，缩至 15.0 cm（图内字号约 7.1 pt）使图1、图2 同页

EN_TITLE = ("Composition and differences of long-term absence in occupational accidents "
            "across 21 industries in Europe")
EN_AUTHOR = "WANG Chengxuan"
EN_AFF = ("(School of Safety Engineering, China University of Mining and Technology, "
          "Xuzhou 221116, Jiangsu, China)")


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def set_run(run, size=BODY, bold=False, cn=FONT_CN, en=FONT_EN, superscript=None, italic=False):
    run.font.name = en
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    rPr = run._element.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts"); rPr.insert(0, rFonts)
    rFonts.set(qn("w:ascii"), en); rFonts.set(qn("w:hAnsi"), en); rFonts.set(qn("w:eastAsia"), cn)
    if superscript is not None:
        run.font.superscript = superscript
    return run


def para(doc_or_cell, text="", size=BODY, bold=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY,
         first_indent=None, before=0, after=0, line=1.0, keep_next=False,
         left_indent=None, hanging=None, cn=FONT_CN):
    p = doc_or_cell.add_paragraph()
    p.alignment = align
    pf = p.paragraph_format
    if first_indent is not None:
        pf.first_line_indent = Pt(first_indent)
    if left_indent is not None:
        pf.left_indent = Pt(left_indent)
    if hanging is not None:
        pf.first_line_indent = Pt(-hanging)
    pf.space_before = Pt(before); pf.space_after = Pt(after)
    pf.line_spacing = line
    if keep_next:
        pf.keep_with_next = True
    if text:
        r = p.add_run(text); set_run(r, size, bold, cn=cn)
    return p


CITE_RE = re.compile(r"(\[\d+(?:\s*[,\-–]\s*\d+)*\])")


def add_runs_with_citations(p, text, size=BODY, bold=False):
    for seg in CITE_RE.split(text):
        if not seg:
            continue
        r = p.add_run(seg)
        if CITE_RE.fullmatch(seg):
            set_run(r, size, bold, superscript=True)
        else:
            set_run(r, size, bold)


def heading(doc, text, level=1):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    pf = p.paragraph_format
    pf.space_before = Pt(8 if level == 1 else 5)
    pf.space_after = Pt(3 if level == 1 else 2)
    pf.line_spacing = Pt(17 if level == 1 else 15.5)
    pf.keep_with_next = True
    if level == 1:
        set_run(p.add_run(text), 12.0, False, cn=FONT_HEI)
    else:
        set_run(p.add_run(text), 10.5, False, cn=FONT_HEI)
    return p


def extract_omml(latex):
    tmp = Path(tempfile.mkdtemp(prefix="zh_math_"))
    mdf = tmp / "m.md"; dx = tmp / "m.docx"
    mdf.write_text("$" + latex + "$\n", encoding="utf-8")
    r = subprocess.run([PANDOC, str(mdf), "-o", str(dx)], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    with zipfile.ZipFile(dx) as z:
        xml = z.read("word/document.xml")
    from lxml import etree
    M_NS = "http://schemas.openxmlformats.org/officeDocument/2006/math"
    root = etree.fromstring(xml)
    omaths = root.findall(f".//{{{M_NS}}}oMath")
    assert omaths, "no oMath produced"
    return copy.deepcopy(omaths[0])


lines = SRC_MD.read_text(encoding="utf-8").splitlines()
assert lines[0].startswith(">")
title = lines[2][2:].strip()
author_zh = lines[4].replace("**作者：**", "").strip()
aff_zh = lines[6].replace("**单位：**", "").strip()
corr_zh = lines[8].replace("**通信作者：**", "").strip()
bio_zh = lines[10].replace("**作者简介：**", "").strip()
clc_raw = lines[12]
clc = (clc_raw.replace("**中图分类号：**", "中图分类号：")
       .replace("**文献标志码：**", "文献标志码：").strip())
abs_zh = lines[16].strip()
kw_zh = lines[18].replace("**关键词：**", "").strip().replace("，", "；")
en_abs = lines[22].strip().replace("**", "")
en_kw = lines[24].replace("**Keywords:**", "").strip()

# ---------- Document ----------
doc = Document()
sec = doc.sections[0]
sec.page_width = Cm(21.0); sec.page_height = Cm(29.7)
sec.left_margin = Cm(MARGIN_CM); sec.right_margin = Cm(MARGIN_CM)
sec.top_margin = Cm(MARGIN_CM); sec.bottom_margin = Cm(MARGIN_CM)
sec.header_distance = Cm(1.5); sec.footer_distance = Cm(1.5)

st = doc.styles["Normal"]
st.font.name = FONT_EN; st.font.size = Pt(BODY)
st.element.rPr.rFonts.set(qn("w:eastAsia"), FONT_CN)
st.paragraph_format.space_before = Pt(0); st.paragraph_format.space_after = Pt(0)
st.paragraph_format.line_spacing = BODY_LEADING

# ===== Header block (single column) =====
p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(0); p.paragraph_format.space_after = Pt(6)
p.paragraph_format.line_spacing = Pt(26)
set_run(p.add_run(title), 18.0, True, cn=FONT_HEI)

p = para(doc, "", 12.0, False, WD_ALIGN_PARAGRAPH.CENTER, before=0, after=2, line=1.0)
set_run(p.add_run(author_zh), 12.0, False)

p = para(doc, "", 9.0, False, WD_ALIGN_PARAGRAPH.CENTER, before=0, after=4, line=1.0)
set_run(p.add_run("（" + aff_zh + "）"), 9.0, False)

# 中文摘要
p = para(doc, "", SMALL, False, WD_ALIGN_PARAGRAPH.JUSTIFY, before=2, after=3, line=Pt(13.5))
set_run(p.add_run("摘要："), SMALL, True)
set_run(p.add_run(abs_zh), SMALL, False)

p = para(doc, "", SMALL, False, WD_ALIGN_PARAGRAPH.LEFT, before=0, after=1, line=1.0)
set_run(p.add_run("关键词："), SMALL, True)
set_run(p.add_run(kw_zh), SMALL, False)

p = para(doc, "", SMALL, False, WD_ALIGN_PARAGRAPH.LEFT, before=0, after=6, line=1.0)
set_run(p.add_run(clc), SMALL, False)

# 英文题名与摘要
p = para(doc, "", 14.0, True, WD_ALIGN_PARAGRAPH.CENTER, before=4, after=2, line=1.05)
set_run(p.add_run(EN_TITLE), 14.0, True)
p = para(doc, "", 10.5, False, WD_ALIGN_PARAGRAPH.CENTER, before=0, after=0, line=1.0)
set_run(p.add_run(EN_AUTHOR), 10.5, False)
p = para(doc, "", 9.0, False, WD_ALIGN_PARAGRAPH.CENTER, before=0, after=3, line=1.0)
set_run(p.add_run(EN_AFF), 9.0, False)

p = para(doc, "", SMALL, False, WD_ALIGN_PARAGRAPH.JUSTIFY, before=0, after=2, line=Pt(13.5))
set_run(p.add_run("Abstract: "), SMALL, True)
for seg in re.split(r"(Purpose:|Methods:|Results:|Conclusions:)", en_abs):
    if not seg:
        continue
    r = p.add_run(seg)
    set_run(r, SMALL, seg in ("Purpose:", "Methods:", "Results:", "Conclusions:"))

p = para(doc, "", SMALL, False, WD_ALIGN_PARAGRAPH.LEFT, before=0, after=4, line=1.0)
set_run(p.add_run("Keywords: "), SMALL, True)
set_run(p.add_run(en_kw), SMALL, False)

# ===== Body: 1 引言 .. 参考文献 =====
start_body = next(i for i, l in enumerate(lines) if l.startswith("## 1 "))
end_body = next(i for i, l in enumerate(lines) if l.strip() == "## 表")

formula_done = False
in_refs = False
i = start_body
while i < end_body:
    s = lines[i].strip()
    if not s:
        i += 1; continue
    if s == "$$":
        j = i + 1
        parts = []
        while j < len(lines) and lines[j].strip() != "$$":
            parts.append(lines[j].strip()); j += 1
        latex = " ".join(parts)
        p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        pf = p.paragraph_format
        pf.space_before = Pt(3); pf.space_after = Pt(3); pf.line_spacing = Pt(20)
        p._p.append(extract_omml(latex))
        r = p.add_run("　　(1)")
        set_run(r, BODY, False)
        formula_done = True
        i = j + 1; continue
    if s.startswith("### "):
        heading(doc, s[4:].strip(), 2); i += 1; continue
    if s.startswith("## "):
        htext = s[3:].strip()
        heading(doc, htext, 1)
        in_refs = (htext == "参考文献")
        i += 1; continue
    if in_refs:
        if s.startswith("["):
            p = para(doc, "", REF, False, WD_ALIGN_PARAGRAPH.JUSTIFY,
                     left_indent=18, hanging=18, line=REF_LEADING, after=1)
            set_run(p.add_run(s), REF, False)
        else:
            p = para(doc, "", REF, False, WD_ALIGN_PARAGRAPH.JUSTIFY,
                     left_indent=18, line=REF_LEADING, before=0, after=3)
            set_run(p.add_run(s), REF, False)
        i += 1; continue
    m = re.match(r"^\*\*(.+?)\*\*(.*)$", s)
    if m:
        p = para(doc, "", BODY, False, WD_ALIGN_PARAGRAPH.JUSTIFY, first_indent=21, line=BODY_LEADING)
        set_run(p.add_run(m.group(1)), BODY, True)
        add_runs_with_citations(p, m.group(2), BODY)
        i += 1; continue
    p = para(doc, "", BODY, False, WD_ALIGN_PARAGRAPH.JUSTIFY, first_indent=21, line=BODY_LEADING)
    add_runs_with_citations(p, s.replace("**", ""), BODY)
    i += 1

# ===== Tables =====
tbl_start = next(i for i, l in enumerate(lines) if l.strip() == "## 表")
fig_marker = next(i for i, l in enumerate(lines) if l.strip() == "## 图注")


def set_cell_text(cell, text, bold=False, align=WD_ALIGN_PARAGRAPH.CENTER, size=TINY):
    cell.text = ""
    p = cell.paragraphs[0]; p.alignment = align
    pf = p.paragraph_format
    pf.space_before = Pt(0); pf.space_after = Pt(0); pf.line_spacing = Pt(9.6)
    set_run(p.add_run(text), size, bold)
    tcPr = cell._tc.get_or_add_tcPr()
    vAlign = OxmlElement("w:vAlign"); vAlign.set(qn("w:val"), "center"); tcPr.append(vAlign)


def set_table_borders_three_line(table):
    tbl = table._tbl; tblPr = tbl.tblPr
    for el in tblPr.findall(qn("w:tblBorders")):
        tblPr.remove(el)
    borders = OxmlElement("w:tblBorders")
    for edge in ("top", "bottom"):
        el = OxmlElement("w:" + edge)
        el.set(qn("w:val"), "single"); el.set(qn("w:sz"), "12"); el.set(qn("w:space"), "0"); el.set(qn("w:color"), "000000")
        borders.append(el)
    for edge in ("left", "right", "insideH", "insideV"):
        el = OxmlElement("w:" + edge)
        el.set(qn("w:val"), "none"); el.set(qn("w:sz"), "0"); el.set(qn("w:space"), "0"); el.set(qn("w:color"), "auto")
        borders.append(el)
    look = tblPr.find(qn("w:tblLook"))
    if look is not None:
        look.addprevious(borders)
    else:
        tblPr.append(borders)
    for cell in table.rows[0].cells:
        tcPr = cell._tc.get_or_add_tcPr()
        for old in tcPr.findall(qn("w:tcBorders")):
            tcPr.remove(old)
        tcB = OxmlElement("w:tcBorders")
        bottom = OxmlElement("w:bottom")
        bottom.set(qn("w:val"), "single"); bottom.set(qn("w:sz"), "8"); bottom.set(qn("w:space"), "0"); bottom.set(qn("w:color"), "000000")
        tcB.append(bottom); tcPr.append(tcB)
    tblW = tblPr.find(qn("w:tblW"))
    if tblW is None:
        tblW = OxmlElement("w:tblW"); tblPr.append(tblW)
    tblW.set(qn("w:type"), "pct"); tblW.set(qn("w:w"), "5000")
    for old in tblPr.findall(qn("w:tblCellMar")):
        tblPr.remove(old)
    mar = OxmlElement("w:tblCellMar")
    for side in ("top", "bottom", "left", "right"):
        el = OxmlElement("w:" + side)
        el.set(qn("w:w"), "20" if side in ("left", "right") else "4"); el.set(qn("w:type"), "dxa")
        mar.append(el)
    look = tblPr.find(qn("w:tblLook"))
    if look is not None:
        look.addprevious(mar)
    else:
        tblPr.append(mar)


def pick_col_widths(headers):
    """按表型给显式列宽（cm），总宽不超过 16.0 cm（A4 减 2.5 cm 边距）。"""
    n = len(headers)
    if headers[0] == "项目" and n == 3:
        return [6.0, 5.0, 5.0]                                        # 表1 Panel A
    if headers[0] == "组别" and n == 7:
        return [4.2, 1.1, 2.5, 2.5, 2.7, 1.2, 1.6]                   # 表1 Panel B
    if headers[0].startswith("行业") and n == 6:
        return [4.8, 1.1, 3.5, 3.9, 1.3, 1.4]                        # 表2
    return None


def add_md_table(md_rows, col_widths_cm=None):
    headers = md_rows[0]; rows = md_rows[1:]
    t = doc.add_table(rows=len(rows) + 1, cols=len(headers))
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    if col_widths_cm is None:
        col_widths_cm = pick_col_widths(headers)
    assert col_widths_cm is not None and len(col_widths_cm) == len(headers), headers
    assert sum(col_widths_cm) <= TEXT_WIDTH_CM + 0.01, (headers, sum(col_widths_cm))
    t.autofit = False
    for j, h in enumerate(headers):
        set_cell_text(t.rows[0].cells[j], h, bold=True)
    for ri, row in enumerate(rows, start=1):
        for j, val in enumerate(row):
            al = WD_ALIGN_PARAGRAPH.CENTER
            if j == 0 and (len(val) > 6 or (any(c > '\u4e00' for c in val) and len(val) > 4)):
                al = WD_ALIGN_PARAGRAPH.LEFT
            set_cell_text(t.rows[ri].cells[j], val, bold=False, align=al)
    for row in t.rows:
        for j, w in enumerate(col_widths_cm):
            row.cells[j].width = Cm(w)
    tblPr = t._tbl.tblPr
    for old in tblPr.findall(qn("w:tblLayout")):
        tblPr.remove(old)
    layout = OxmlElement("w:tblLayout"); layout.set(qn("w:type"), "fixed")
    look = tblPr.find(qn("w:tblLook"))
    if look is not None:
        look.addprevious(layout)
    else:
        tblPr.append(layout)
    grid = t._tbl.find(qn("w:tblGrid"))
    if grid is not None:
        for gc, w in zip(grid.findall(qn("w:gridCol")), col_widths_cm):
            gc.set(qn("w:w"), str(int(w * 567)))
    trPr = t.rows[0]._tr.get_or_add_trPr()
    th = OxmlElement("w:tblHeader"); th.set(qn("w:val"), "true"); trPr.append(th)
    for row in t.rows:
        trPr = row._tr.get_or_add_trPr()
        cs = OxmlElement("w:cantSplit"); cs.set(qn("w:val"), "true"); trPr.append(cs)
    set_table_borders_three_line(t)
    return t


def parse_md_table_block(start):
    rows = []; j = start
    while j < len(lines) and lines[j].strip().startswith("|"):
        raw = lines[j].strip()
        cells = [c.strip() for c in raw.strip("|").split("|")]
        if not all(re.fullmatch(r":?-{2,}:?", c.replace(" ", "")) for c in cells):
            rows.append(cells)
        j += 1
    return rows, j


table_count = 0
i = tbl_start + 1
while i < fig_marker:
    s = lines[i].strip()
    if not s:
        i += 1; continue
    if s.startswith("### 表"):
        cap = s[4:].strip()
        p = para(doc, "", 9.5, True, WD_ALIGN_PARAGRAPH.CENTER, before=8, after=2, keep_next=True, line=1.0, cn=FONT_HEI)
        set_run(p.add_run(cap), 9.5, False, cn=FONT_HEI)
        i += 1; continue
    if s.startswith("Panel "):
        p = para(doc, "", 8.5, True, WD_ALIGN_PARAGRAPH.LEFT, before=3, after=1, keep_next=True, line=1.0)
        set_run(p.add_run(s), 8.5, True)
        i += 1; continue
    if s.startswith("|"):
        rows, j = parse_md_table_block(i)
        add_md_table(rows)
        table_count += 1
        i = j; continue
    if s.startswith("注："):
        p = para(doc, "", 7.5, False, WD_ALIGN_PARAGRAPH.JUSTIFY, before=2, after=4, line=Pt(10.0))
        set_run(p.add_run(s), 7.5, False)
        i += 1; continue
    i += 1

# ===== Figures 1–3 =====
supp_marker = next(i for i, l in enumerate(lines) if l.strip() == "## 补充材料")
fig_caps = {}
for kk in range(fig_marker, supp_marker):
    s = lines[kk].strip()
    m = re.match(r"\*\*(图|Figure)\s*(\d+)\*\*\s*(.*)", s)
    if m:
        fig_caps.setdefault(int(m.group(2)), {})["zh" if m.group(1) == "图" else "en"] = s.replace("**", "")

fig_files = {
    1: FIG_DIR / "图1_国家份额与配对变化.png",
    2: FIG_DIR / "图2_2024行业份额.png",
    3: FIG_DIR / "图3_行业外对照.png",
}
fig_meta = {}
for n in (1, 2, 3):
    img = _PILImage.open(fig_files[n])
    w_px, h_px = img.size
    w_cm = FIG_WIDTH_CM
    h_cm = round(FIG_WIDTH_CM * h_px / w_px, 2)
    dpi = img.info.get("dpi", (600, 600))[0]
    native_w_cm = w_px / float(dpi) * 2.54
    fig_meta[n] = {"w_cm": w_cm, "h_cm": h_cm, "px": [w_px, h_px], "dpi": round(float(dpi), 1),
                   "native_w_cm": round(native_w_cm, 2),
                   "inner_font_pt": round(7.5 * w_cm / native_w_cm, 2)}
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(6); p.paragraph_format.space_after = Pt(1)
    p.paragraph_format.keep_with_next = True; p.paragraph_format.line_spacing = 1.0
    p.add_run().add_picture(str(fig_files[n]), width=Cm(w_cm))
    c = fig_caps[n]
    p = para(doc, "", SMALL, False, WD_ALIGN_PARAGRAPH.JUSTIFY, before=0, after=1, line=Pt(13.0))
    m = re.match(r"(图\s*\d+)\s*(.*)", c["zh"])
    set_run(p.add_run(m.group(1)), SMALL, True)
    set_run(p.add_run("　" + m.group(2)), SMALL, False)
    p.paragraph_format.keep_with_next = True
    p = para(doc, "", 8.0, False, WD_ALIGN_PARAGRAPH.JUSTIFY, before=0, after=6, line=Pt(11.5))
    m = re.match(r"(Figure\s*\d+)\s*(.*)", c["en"])
    set_run(p.add_run(m.group(1)), 8.0, True)
    set_run(p.add_run(" " + m.group(2)), 8.0, False)

# ===== Supplementary list =====
heading(doc, "补充材料", 1)
for k in range(supp_marker + 1, len(lines)):
    s = lines[k].strip()
    if s.startswith("- "):
        p = para(doc, "", SMALL, False, WD_ALIGN_PARAGRAPH.JUSTIFY, before=0, after=0, line=Pt(13.0), left_indent=10)
        set_run(p.add_run("· " + s[2:].strip()), SMALL, False)

# ===== Author info at end =====
for idx, txt in enumerate([
    "收稿日期：2026-12-26",
    "基金项目：无",
    "作者简介：" + bio_zh,
    "通信作者：" + corr_zh,
    "通信地址：江苏省徐州市大学路1号中国矿业大学安全工程学院（221116）",
]):
    p = para(doc, "", SMALL, False, WD_ALIGN_PARAGRAPH.LEFT,
             before=(8 if idx == 0 else 0), after=0, line=Pt(13.0))
    set_run(p.add_run(txt), SMALL, False)

# ===== Footer page numbers =====
footer_p = doc.sections[0].footer.paragraphs[0]
footer_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = footer_p.add_run()
fld1 = OxmlElement("w:fldChar"); fld1.set(qn("w:fldCharType"), "begin")
instr = OxmlElement("w:instrText"); instr.set(qn("xml:space"), "preserve"); instr.text = " PAGE "
fld2 = OxmlElement("w:fldChar"); fld2.set(qn("w:fldCharType"), "end")
run._r.append(fld1); run._r.append(instr); run._r.append(fld2)
run.font.size = Pt(8); run.font.name = FONT_EN

doc.save(OUT_DOCX)

d2 = Document(OUT_DOCX)
info = {
    "docx": str(OUT_DOCX),
    "docx_bytes": OUT_DOCX.stat().st_size,
    "docx_sha256": sha256(OUT_DOCX),
    "src_md": str(SRC_MD),
    "src_md_sha256": sha256(SRC_MD),
    "sections": len(d2.sections),
    "section_cols": [s._sectPr.xpath("./w:cols/@w:num") or ["1"] for s in d2.sections],
    "tables": len(d2.tables),
    "table_rows": [len(t.rows) for t in d2.tables],
    "inline_shapes": len(d2.inline_shapes),
    "paragraphs": len(d2.paragraphs),
    "formula_omml": formula_done,
    "omml_count": d2.element.xml.count("oMath"),
    "title": title,
    "title_cjk_count": len(re.findall(r"[\u4e00-\u9fff]", title)),
    "english_title": EN_TITLE,
    "margins_cm": [round(getattr(doc.sections[0], k).cm, 2) for k in ("left_margin", "right_margin", "top_margin", "bottom_margin")],
    "body_font_pt": BODY,
    "body_leading_pt": 15.5,
    "table_font_pt": TINY,
    "fig_width_cm": FIG_WIDTH_CM,
    "fig_meta": fig_meta,
    "zh_abstract_nonws_chars": len(re.sub(r"\s+", "", abs_zh)),
    "en_abstract_words": len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'\-\.=%]*", en_abs)),
    "zh_keywords_count": len([x for x in kw_zh.split("；") if x.strip()]),
    "en_keywords_count": len([x for x in en_kw.split(";") if x.strip()]),
    "table_count": table_count,
}
OUT_CHECK.write_text(json.dumps(info, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps(info, ensure_ascii=False, indent=2))
print("SAVED", OUT_DOCX)
