# -*- coding: utf-8 -*-
"""核验 Manuscript_zh_v4_安全与环境学报_投稿排版.docx / .pdf 与 Manuscript_zh_v4_安全与环境学报.md 的排版一致性。"""
import re, json, hashlib, sys, zipfile
from pathlib import Path
from docx import Document
from docx.oxml.ns import qn
import pymupdf

sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-Eurostat缺勤时长行业")
MD = ROOT / "Manuscript_zh_v4_安全与环境学报.md"
DOCX = ROOT / "Manuscript_zh_v4_安全与环境学报_投稿排版.docx"
PDF = ROOT / "Manuscript_zh_v4_安全与环境学报_投稿排版.pdf"
OUT_JSON = ROOT / "verify_zh_aqhj_layout_v4.json"
FIGZ = ROOT / "figures_zh_v1"

MD_SHA_EXPECT = "610a2bafa1ad21e39daecf6b04f3c6c125dde31a4c4cd23abbbee77892188802"
EN_TITLE = ("Composition and differences of long-term absence in occupational accidents "
            "across 21 industries in Europe")

md_bytes = MD.read_bytes()
md_sha = hashlib.sha256(md_bytes).hexdigest()
md_lines = md_bytes.decode("utf-8").splitlines()

d = Document(DOCX)
doc_text = "\n".join(p.text for p in d.paragraphs)
for t in d.tables:
    for row in t.rows:
        doc_text += "\n" + "\t".join(c.text for c in row.cells)
doc_norm = re.sub(r"\s+", "", doc_text)

pdf = pymupdf.open(PDF)
pdf_pages = pdf.page_count
pdf_text = "\n".join(pg.get_text() for pg in pdf)


def body_text_blocks(pg):
    """只取版心内文本块（剔除页脚页码与页眉），避免页码插入正文导致误判。"""
    out = []
    for b in pg.get_text("blocks"):
        if b[6] != 0:
            continue
        x0, y0, x1, y1 = b[:4]
        if y1 > 770 or y0 < 60:
            continue
        out.append(b[4])
    return out


pdf_body_text = "\n".join(t for pg in pdf for t in body_text_blocks(pg))
pdf_norm = re.sub(r"\s+", "", pdf_body_text)

checks = []
def chk(name, cond, detail=""):
    checks.append({"name": name, "ok": bool(cond), "detail": str(detail)})
    if not cond:
        print("FAIL:", name, detail)

# 1) manuscript unchanged
chk("md_sha_unchanged", md_sha == MD_SHA_EXPECT, md_sha)
chk("md_lines_237", len(md_lines) == 237, len(md_lines))

# 2) layout / page geometry
chk("pdf_pages_8_to_14", 8 <= pdf_pages <= 14, pdf_pages)
chk("sections_1", len(d.sections) == 1, len(d.sections))
cols = [s._sectPr.xpath("./w:cols/@w:num") or ["1"] for s in d.sections]
chk("section_single_column", cols == [["1"]], cols)
s0 = d.sections[0]
chk("a4_page", abs(s0.page_width.cm - 21.0) < 0.01 and abs(s0.page_height.cm - 29.7) < 0.01)
chk("margins_2.5cm", all(abs(x.cm - 2.5) < 0.01 for x in [s0.left_margin, s0.right_margin, s0.top_margin, s0.bottom_margin]),
    [round(x.cm, 2) for x in [s0.left_margin, s0.right_margin, s0.top_margin, s0.bottom_margin]])

# 3) title block
title = md_lines[2][2:].strip()
chk("title_18_cjk", len(re.findall(r"[\u4e00-\u9fff]", title)) == 18, len(re.findall(r"[\u4e00-\u9fff]", title)))
chk("title_le_25_chars", len(title) <= 25, len(title))
chk("title_in_docx", title in doc_text)
chk("english_title_in_docx", EN_TITLE in doc_text)
chk("english_title_in_pdf", re.sub(r"\s+", "", EN_TITLE) in pdf_norm)
chk("author_present", "王呈瑄" in doc_text and "WANG Chengxuan" in doc_text)
chk("affiliation_present", "中国矿业大学 安全工程学院，江苏 徐州 221116" in doc_text
    and "China University of Mining and Technology" in doc_text)
chk("corresponding_present", "通信作者" in doc_text and "16263597@cumt.edu.cn" in doc_text
    and "0009-0002-9609-2968" in doc_text and "15905213607" in doc_text)
chk("cn_classification", "中图分类号：X928" in doc_norm and "文献标志码：A" in doc_norm)

# 4) Chinese abstract / keywords
abs_zh = md_lines[16].strip()
chk("zh_abstract_present", abs_zh[:50] in doc_text and abs_zh[-50:] in doc_text)
chk("zh_abstract_4labels", all(x in doc_text for x in ["【目的】", "【方法】", "【结果】", "【结论】"]))
zh_wordlike = len(re.findall(r"[\u4e00-\u9fff]", abs_zh)) + len(re.findall(r"[A-Za-z0-9]+(?:[.%][0-9]+)?", abs_zh))
chk("zh_abstract_wordlike_le_300", zh_wordlike <= 300, zh_wordlike)
kw_zh = md_lines[18].replace("**关键词：**", "").strip()
kw_zh_list = [x for x in re.split(r"[，；]", kw_zh) if x.strip()]
chk("zh_keywords_6", len(kw_zh_list) == 6, kw_zh)
chk("zh_keywords_first_safety_engineering", kw_zh_list[0] == "安全工程", kw_zh_list[0])
chk("zh_keywords_in_docx", all(x.strip() in doc_text for x in kw_zh_list))

# 5) English abstract / keywords
en_abs = md_lines[22].strip().replace("**", "")
chk("en_abstract_4labels", all(x in doc_text for x in ["Purpose:", "Methods:", "Results:", "Conclusions:"]))
chk("en_abstract_present", en_abs[:60] in doc_text and en_abs[-60:] in doc_text)
en_words = len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'\-\.=%]*", en_abs))
chk("en_abstract_ge_300_words", en_words >= 300, en_words)
en_kw = md_lines[24].replace("**Keywords:**", "").strip()
en_kw_list = [x for x in en_kw.split(";") if x.strip()]
chk("en_keywords_6", len(en_kw_list) == 6, en_kw)
chk("en_keywords_first_safety_engineering", en_kw_list[0] == "Safety engineering", en_kw_list[0])
chk("en_keywords_in_docx", all(x.strip() in doc_text for x in en_kw_list))

# 6) body paragraphs complete (from ## 1 引言 to before ## 参考文献)
body_start = next(i for i, l in enumerate(md_lines) if l.startswith("## 1 "))
refs_start = next(i for i, l in enumerate(md_lines) if l.strip() == "## 参考文献")
refs_end = next(i for i, l in enumerate(md_lines) if l.strip() == "## 表")
body_lines = md_lines[body_start:refs_start]
missing = []
skipped = []
for s in body_lines:
    s = s.strip()
    if not s:
        continue
    if s.startswith("## ") or s.startswith("### "):
        skipped.append(s)
        continue
    if s == "$$" or s.startswith("\\"):
        continue
    t = s.replace("**", "")
    tn = re.sub(r"\s+", "", t)
    if tn and tn not in doc_norm:
        missing.append(t[:80])
chk("all_body_paragraphs_present", len(missing) == 0, missing[:5])

# 7) headings
headings = [s.strip()[3:].strip() for s in body_lines if s.strip().startswith("## ")] + \
           [s.strip()[4:].strip() for s in body_lines if s.strip().startswith("### ")]
for h in headings:
    chk("heading:" + h, re.sub(r"\s+", "", h) in doc_norm, h)
chk("headings_count_15", len(headings) == 15, len(headings))

# 8) OMML formula
xml = d.element.xml
chk("omml_formula_present", "<m:oMath" in xml or xml.count("oMath") >= 1, xml.count("oMath"))
chk("omml_contains_share", "Share" in xml and "<m:f>" in xml)
chk("no_linear_latex_residue", "\\frac" not in doc_text and "Share_{21}" not in doc_text)
chk("formula_label_eq1", "式(1)" in doc_text and "(1)" in doc_text)

# 9) superscript citations
sup_cites = 0
for p in d.paragraphs:
    for r in p.runs:
        if r.font.superscript and re.fullmatch(r"\[\d+(?:\s*[,\-–]\s*\d+)*\]", r.text or ""):
            sup_cites += 1
chk("superscript_citation_runs", sup_cites >= 20, sup_cites)

# 10) references
ref_lines = [l.strip() for l in md_lines[refs_start:refs_end] if l.strip().startswith("[")]
chk("refs_19", len(ref_lines) == 19, len(ref_lines))
refs_missing = [r[:40] for r in ref_lines if re.sub(r"\s+", "", r) not in doc_norm]
chk("all_refs_in_docx", len(refs_missing) == 0, refs_missing[:3])
chk("refs_numbering_1_to_19", [int(re.match(r"\[(\d+)\]", r).group(1)) for r in ref_lines] == list(range(1, 20)))
zh_ref_extra = [l.strip() for l in md_lines[refs_start:refs_end]
                if l.strip() and not l.strip().startswith("[") and l.strip()[:2].isupper()]
chk("zh_refs_english_lines_3", len(zh_ref_extra) == 3, len(zh_ref_extra))
chk("zh_refs_english_present", all(re.sub(r"\s+", "", x) in doc_norm for x in zh_ref_extra))
chk("zh_refs_selfcite_3", doc_norm.count("JournalofSafetyandEnvironment") == 3,
    doc_norm.count("JournalofSafetyandEnvironment"))
chk("cn_refs_present", all(x in doc_text for x in ["李显", "王云刚", "李鑫"]))

# 11) tables structure
chk("tables_3", len(d.tables) == 3, len(d.tables))
chk("table_rows_pattern", [len(t.rows) for t in d.tables] == [8, 7, 22],
    [len(t.rows) for t in d.tables])
chk("tables_have_content", all(len(t.rows) > 1 and all(any(c.text.strip() for c in r.cells) for r in t.rows) for t in d.tables))

t1a, t1b, t2 = d.tables
chk("t1a_rows_values", any("主样本" in r.cells[0].text and "18" == r.cells[1].text and "18" == r.cells[2].text for r in t1a.rows))
chk("t1a_threshold_row", any("0.80/0.85/0.95" in r.cells[0].text and "23/23/15" == r.cells[1].text and "23/20/16" == r.cells[2].text for r in t1a.rows), "")
rowchg = next(r for r in t1b.rows if "全部共同国家变化" in r.cells[0].text)
chg_txt = "|".join(c.text for c in rowchg.cells)
chk("t1b_change_row", all(x in chg_txt for x in ["15", "+1.34", "−2.43至3.33", "9/6", "0.6496"]), chg_txt)
rowB = next(r for r in t2.rows if r.cells[0].text.startswith("B"))
chk("t2_rowB_values", all(x in "|".join(c.text for c in rowB.cells) for x in ["17", "59.30", "+11.18", "0.0169"]))
rowI = next(r for r in t2.rows if r.cells[0].text.startswith("I"))
chk("t2_rowI_values", all(x in "|".join(c.text for c in rowI.cells) for x in ["18", "38.53", "−7.14", "0.0029"]))
rowU = next(r for r in t2.rows if r.cells[0].text.startswith("U"))
chk("t2_rowU_values", all(x in "|".join(c.text for c in rowU.cells) for x in ["11", "42.50", "−0.23", "1.0000"]))

def three_line_ok(t):
    tblPr = t._tbl.tblPr
    tb = tblPr.find(qn("w:tblBorders"))
    if tb is None:
        return False
    for edge, val in [("top", "single"), ("bottom", "single"), ("insideH", "none"), ("insideV", "none"),
                      ("left", "none"), ("right", "none")]:
        el = tb.find(qn("w:" + edge))
        if el is None or el.get(qn("w:val")) != val:
            return False
    for cell in t.rows[0].cells:
        tcPr = cell._tc.find(qn("w:tcPr"))
        tcb = tcPr.find(qn("w:tcBorders")) if tcPr is not None else None
        if tcb is None or tcb.find(qn("w:bottom")) is None or tcb.find(qn("w:bottom")).get(qn("w:val")) != "single":
            return False
    return True
chk("tables_three_line_all", all(three_line_ok(t) for t in d.tables))
cell_sizes = set()
for t in d.tables:
    for row in t.rows:
        for c in row.cells:
            for p in c.paragraphs:
                for r in p.runs:
                    if r.text.strip():
                        cell_sizes.add(round(r.font.size.pt, 2) if r.font.size else None)
chk("table_cell_font_8pt", cell_sizes == {8.0}, sorted(x for x in cell_sizes if x is not None))
hdr_ok = all(t.rows[0]._tr.trPr is not None and t.rows[0]._tr.trPr.find(qn("w:tblHeader")) is not None for t in d.tables)
chk("table_header_repeat", hdr_ok)
cant_ok = all(row._tr.trPr is not None and row._tr.trPr.find(qn("w:cantSplit")) is not None for t in d.tables for row in t.rows)
chk("table_rows_cant_split", cant_ok)
tbl_widths = []
for t in d.tables:
    grid = t._tbl.find(qn("w:tblGrid"))
    w_sum = sum(int(gc.get(qn("w:w"))) for gc in grid.findall(qn("w:gridCol"))) / 567.0
    tbl_widths.append(round(w_sum, 2))
chk("table_total_width_le_16cm", all(w <= 16.05 for w in tbl_widths), tbl_widths)

# 12) figures
chk("images_3", len(d.inline_shapes) == 3, len(d.inline_shapes))
img_widths = [round(sh.width.cm, 2) for sh in d.inline_shapes]
chk("images_width_15.0cm", all(abs(w - 15.0) < 0.05 for w in img_widths), img_widths)
img_heights = [round(sh.height.cm, 2) for sh in d.inline_shapes]
chk("image_heights_ratio", abs(img_heights[0] - 7.03) < 0.1 and abs(img_heights[1] - 14.38) < 0.1 and abs(img_heights[2] - 9.20) < 0.1, img_heights)
src_names = ["图1_国家份额与配对变化.png", "图2_2024行业份额.png", "图3_行业外对照.png"]
src_hashes = {hashlib.sha256((FIGZ / f).read_bytes()).hexdigest() for f in src_names}
with zipfile.ZipFile(DOCX) as z:
    media = [n for n in z.namelist() if n.startswith("word/media/")]
    media_hashes = {hashlib.sha256(z.read(n)).hexdigest() for n in media}
chk("media_3_files", len(media) == 3, media)
chk("media_match_source_png", media_hashes == src_hashes, len(media_hashes & src_hashes))

fig_caps = {}
supp_start = next(i for i, l in enumerate(md_lines) if l.strip() == "## 补充材料")
for s in md_lines[supp_start - 20:supp_start]:
    m = re.match(r"\*\*(图|Figure)\s*(\d+)\*\*\s*(.*)", s.strip())
    if m:
        fig_caps.setdefault(int(m.group(2)), {})["zh" if m.group(1) == "图" else "en"] = s.strip().replace("**", "")
for n in (1, 2, 3):
    chk(f"fig_caption_zh_{n}", re.sub(r"\s+", "", fig_caps[n]["zh"]) in doc_norm)
    chk(f"fig_caption_en_{n}", re.sub(r"\s+", "", fig_caps[n]["en"]) in doc_norm)
    chk(f"fig_caption_pair_{n}", f"图{n}" in doc_text and f"Figure {n}" in doc_text)
chk("fig_sources_mentioned", all(x in doc_norm for x in ["Figure2_source.csv", "Figure4_source.csv", "Figure5_source.csv"]))

# 13) declarations / supplementary / author info
decl_labels = ["伦理声明：", "数据与代码可用性：", "利益冲突声明与基金项目：", "作者贡献：", "AI使用声明：", "报告规范："]
for lab in decl_labels:
    chk("decl:" + lab, lab in doc_text)
chk("repo_url_in_docx", "https://github.com/wangchengxuanjunhui/eurostat-esaw-absence-duration-industry" in doc_text)
supp_lines = [s.strip()[2:].strip() for s in md_lines[supp_start:] if s.strip().startswith("- ")]
chk("supp_items_5", len(supp_lines) == 5, len(supp_lines))
chk("supp_items_present", all(re.sub(r"\s+", "", x) in doc_norm for x in supp_lines))
for txt in ["收稿日期：2026-12-26", "基金项目：无", "作者简介：王呈瑄", "通信作者：王呈瑄",
            "通信地址：江苏省徐州市大学路1号中国矿业大学安全工程学院（221116）", "电话：15905213607"]:
    chk("author_info:" + txt, txt in doc_text)

# 14) markdown artifacts
chk("no_md_artifacts", all(x not in doc_text for x in ["**", "## ", "$$", "|---", "`"]))
chk("no_todo_placeholders", all(x not in doc_text for x in ["TODO", "待补", "???", "TBD"]))

# 15) PDF text sanity
chk("pdf_title_page1", re.sub(r"\s+", "", title) in re.sub(r"\s+", "", pdf[0].get_text()))
chk("pdf_tables_present", "表1" in pdf_norm and "表2" in pdf_norm)
chk("pdf_figures_present", "图3" in pdf_norm and "Figure3" in pdf_norm)
chk("pdf_author_info_present", "作者简介" in pdf_norm and "收稿日期" in pdf_norm)
chk("pdf_no_todo", all(x not in pdf_text for x in ["TODO", "待补", "???", "TBD"]))
page_text_lens = [len(re.sub(r"\s+", "", pg.get_text())) for pg in pdf]
page_has_content = [(n > 150 or len(pg.get_images()) > 0) for n, pg in zip(page_text_lens, pdf)]
chk("pdf_all_pages_have_content", all(page_has_content), page_text_lens)
body_missing_pdf = []
for s in body_lines:
    s = s.strip()
    if not s or s.startswith("## ") or s.startswith("### ") or s == "$$" or s.startswith("\\"):
        continue
    tn = re.sub(r"\s+", "", s.replace("**", ""))
    if tn and tn not in pdf_norm:
        body_missing_pdf.append(tn[:80])
chk("all_body_paragraphs_in_pdf", len(body_missing_pdf) == 0, body_missing_pdf[:3])
chk("pdf_total_images_3", sum(len(pg.get_images()) for pg in pdf) == 3,
    sum(len(pg.get_images()) for pg in pdf))

n_fail = sum(1 for c in checks if not c["ok"])
summary = {
    "checks": len(checks),
    "failed": n_fail,
    "pass": n_fail == 0,
    "pdf_pages": pdf_pages,
    "docx_bytes": DOCX.stat().st_size,
    "pdf_bytes": PDF.stat().st_size,
    "md_sha256": md_sha,
    "docx_sha256": hashlib.sha256(DOCX.read_bytes()).hexdigest(),
    "pdf_sha256": hashlib.sha256(PDF.read_bytes()).hexdigest(),
    "checks_detail": checks,
}
OUT_JSON.write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps({k: v for k, v in summary.items() if k != "checks_detail"}, ensure_ascii=False))
for c in checks:
    if not c["ok"]:
        print("FAILED:", c["name"], "->", c["detail"])
sys.exit(0 if n_fail == 0 else 1)
