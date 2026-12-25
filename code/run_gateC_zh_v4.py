# -*- coding: utf-8 -*-
"""门 C 机械检查（round-013 缺勤时长行业 · 改投《安全与环境学报》中文投稿稿 v4 单栏 Word 排版成品）：
Manuscript_zh_v4_安全与环境学报.md / Manuscript_zh_v4_安全与环境学报_投稿排版.docx /
Manuscript_zh_v4_安全与环境学报_投稿排版.pdf + STROBE_checklist_zh_v4.md，
含来源哈希、gate_text、PDF 文本层、DOCX 结构、数字对账、残留与作者字段、口径锚点核查。
只读，不修改任何稿件文件。"""
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

import pymupdf
from docx import Document

sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-Eurostat缺勤时长行业")
S2 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段2-Eurostat缺勤时长行业")
SRC = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\_src\round013_absence_industry\stage3")
GATE = Path(r"C:\Users\ThinkBook\.dsh\skills\submission-gate\scripts\gate_text.py")

MD = ROOT / "Manuscript_zh_v4_安全与环境学报.md"
DOCX = ROOT / "Manuscript_zh_v4_安全与环境学报_投稿排版.docx"
PDF = ROOT / "Manuscript_zh_v4_安全与环境学报_投稿排版.pdf"
STROBE = ROOT / "STROBE_checklist_zh_v4.md"

EXPECTED_SHA = {
    "md": "610a2bafa1ad21e39daecf6b04f3c6c125dde31a4c4cd23abbbee77892188802",
    "docx": "fcea5e5daf5658edbae1b74934f5f87d0766eeb238798d0ae940cf7e4d59fc04",
    "pdf": "d867eeaa17ab6272a52e2713aa1f6d1668294139256902e90eb89364e4b40059",
}


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


# ---------- 0) 来源哈希 ----------
hashes = {"md": sha(MD), "docx": sha(DOCX), "pdf": sha(PDF), "strobe": sha(STROBE)}
hash_ok = {k: hashes[k] == EXPECTED_SHA[k] for k in EXPECTED_SHA}

# ---------- 1) gate_text ----------
gate_logs = {}
targets = {"md": MD, "docx": DOCX, "strobe": STROBE}
for key, target in targets.items():
    r = subprocess.run([sys.executable, str(GATE), str(target)],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    out = (r.stdout or "") + ("\n" + r.stderr if r.stderr else "")
    logname = "gate_text_gateC_zh_v4_%s.txt" % key
    (SRC / logname).write_text(out, encoding="utf-8", newline="\n")
    tail = [ln for ln in out.splitlines() if ln.startswith("结论")]
    fails = [ln for ln in out.splitlines() if ln.startswith("[FAIL]")]
    warns = [ln for ln in out.splitlines() if ln.startswith("[WARN]")]
    gate_logs[key] = {"rc": r.returncode, "log": logname,
                      "verdict": tail[-1] if tail else "(no verdict line)",
                      "fails": fails, "warns": warns}

# ---------- 2) PDF 文本层 ----------
pdfdoc = pymupdf.open(PDF)
pages = [pg.get_text() for pg in pdfdoc]
pdf_raw = "\n".join(pages)
(SRC / "gateC_zh_v4_pdftext.txt").write_text(pdf_raw, encoding="utf-8", newline="\n")
per = [len(x) for x in pages]
pdf_info = {
    "pages": pdfdoc.page_count,
    "chars": len(pdf_raw),
    "per_page": per,
    "per_page_min": min(per),
    "per_page_max": max(per),
    "short_pages": [i + 1 for i, n in enumerate(per) if n < 300],
    "blank_pages": [i + 1 for i, s in enumerate(pages) if not s.strip()],
    "page_starts": [re.sub(r"\s+", " ", p[:16]).strip() for p in pages],
    "page_numbers_1_to_9": all(p.strip().startswith(str(i + 1)) for i, p in enumerate(pages)),
}


def norm(s: str) -> str:
    return (s.replace("\u2212", "-").replace("\u2013", "-").replace("\u2014", "-")
            .replace("\u00a0", " ").replace("\u2011", "-"))


pdf_n = norm(pdf_raw)
pdf_flat = re.sub(r"\s+", "", pdf_n)

# 残留扫描（v4 正文无源稿版本号类词，期望全部为 0）
residue_tokens = ["**", "##", "|", "---", "$", "\\frac", "\\times", "TODO", "FIXME",
                  "待补", "待确认", "待定", "XXX", "???", "占位", "v0.", "v1.", "draft",
                  "Manuscript_draft", "# "]
residues = {}
for tok in residue_tokens:
    c = pdf_n.count(tok)
    if c:
        residues[tok] = c
pdf_info["residues"] = residues
pdf_info["residue_ok"] = (len(residues) == 0)

author_expected = ["王呈瑄", "中国矿业大学", "安全工程学院", "16263597@cumt.edu.cn",
                   "15905213607", "ORCID", "0009-0002-9609-2968"]
pdf_info["author_fields"] = {t: pdf_n.count(t) for t in author_expected}

pdf_info["refs_present"] = all(("[%d]" % i) in pdf_n for i in range(1, 20))
pdf_info["ref_missing_markers"] = [i for i in range(1, 20) if ("[%d]" % i) not in pdf_n]
pdf_info["self_cites"] = {t: pdf_n.count(t) for t in ["李显", "王云刚", "李鑫"]}
pdf_info["self_cites_flat"] = {t: pdf_flat.count(t) for t in ["李显", "王云刚", "李鑫"]}
pdf_info["journal_name_cn"] = pdf_n.count("安全与环境学报")
pdf_info["journal_name_en"] = pdf_flat.count("JournalofSafetyandEnvironment")
pdf_info["table_titles"] = {("表%d" % i): pdf_n.count("表%d" % i) for i in range(1, 3)}
pdf_info["figure_captions"] = {("图%d" % i): pdf_n.count("图%d" % i) for i in range(1, 4)}

# ---------- 3) DOCX 文本与表 ----------
d = Document(DOCX)
doc_paras = [p.text for p in d.paragraphs]
doc_cells = []
for t in d.tables:
    for row in t.rows:
        for c in row.cells:
            if c.text.strip():
                doc_cells.append(c.text)
docx_text = "\n".join(doc_paras) + "\n" + "\n".join(doc_cells)
sect_cols = []
for sec in d.sections:
    num = sec._sectPr.xpath("./w:cols/@w:num")
    sect_cols.append(num[0] if num else "1")
docx_info = {
    "tables": len(d.tables),
    "table_rows": [len(t.rows) for t in d.tables],
    "paragraphs_nonempty": sum(1 for p in doc_paras if p.strip()),
    "chars_paras": len("\n".join(doc_paras)),
    "chars_all": len(docx_text),
    "images": len(d.inline_shapes),
    "image_sizes_emu": [[int(s.width), int(s.height)] for s in d.inline_shapes],
    "sections": len(d.sections),
    "section_cols": sect_cols,
}

# ---------- 4) 数字对账 ----------
NUM = re.compile(r"[+\-]?\d+(?:\.\d+)?%?")


def heal(s: str) -> str:
    s = norm(s)
    s = re.sub(r"-\s*\n\s*", "-", s)
    s = re.sub(r"(\d)-\s+(\d)", r"\1-\2", s)
    return s


md_text = MD.read_text(encoding="utf-8")
md_lines = md_text.splitlines()
h1 = next(i for i, l in enumerate(md_lines) if l.startswith("# "))
md_body = "\n".join(md_lines[h1:]).replace("**", "")

md_tokens = set(NUM.findall(heal(md_body)))
pdf_tokens = set(NUM.findall(heal(pdf_raw)))
docx_tokens = set(NUM.findall(heal(docx_text)))

missing_pdf = sorted(md_tokens - pdf_tokens)
extra_pdf = sorted(pdf_tokens - md_tokens)
missing_docx = sorted(md_tokens - docx_tokens)
extra_docx = sorted(docx_tokens - md_tokens)

# 排版新增（源稿正文无）：-2014 为表1 Panel B 缺失值占位破折号「—」与次年列「2014 年」在 PDF 文本层
# 提取后合并成的伪 token（norm 把破折号归一为连字符后正则读作负号+年份），不是新增数值
ALLOWED_EXTRA = {"-2014"}
num_recon = {
    "md_tokens": len(md_tokens),
    "pdf_tokens": len(pdf_tokens),
    "docx_tokens": len(docx_tokens),
    "missing_in_pdf": missing_pdf,
    "extra_in_pdf": extra_pdf,
    "missing_in_docx": missing_docx,
    "extra_in_docx": extra_docx,
    "missing_pdf_empty": not missing_pdf,
    "extra_pdf_allowed": set(extra_pdf) <= ALLOWED_EXTRA,
    "missing_docx_empty": not missing_docx,
    "extra_docx_allowed": set(extra_docx) <= ALLOWED_EXTRA,
    "extra_pdf_not_allowed": sorted(set(extra_pdf) - ALLOWED_EXTRA),
    "extra_docx_not_allowed": sorted(set(extra_docx) - ALLOWED_EXTRA),
}

# ---------- 5) 关键数值锚点（由结果 JSON 重算后到 PDF 文本层命中） ----------
R = json.loads((S2 / "results_stage2.json").read_text(encoding="utf-8"))
A = json.loads((S2 / "results_v02_addendum.json").read_text(encoding="utf-8"))


def fmt_pct(x):
    return "%.2f%%" % (x * 100)


def fmt_pp(x):
    return "%+.2f" % x if x >= 0 else "%.2f" % x


def fmt4(x):
    return "%.4f" % x


def spearman(xs, ys):
    def rank(v):
        s = sorted(range(len(v)), key=lambda i: v[i])
        r = [0.0] * len(v)
        i = 0
        while i < len(s):
            j = i
            while j + 1 < len(s) and v[s[j + 1]] == v[s[i]]:
                j += 1
            avg = (i + j) / 2 + 1
            for k in range(i, j + 1):
                r[s[k]] = avg
            i = j + 1
        return r
    rx, ry = rank(xs), rank(ys)
    n = len(xs)
    mx, my = sum(rx) / n, sum(ry) / n
    num = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    den = (sum((a - mx) ** 2 for a in rx) * sum((b - my) ** 2 for b in ry)) ** 0.5
    return num / den


anchors = []


def add_anchor(label, s):
    anchors.append({"label": label, "probe": s, "in_pdf": s in pdf_n})


n14, n24 = R["national"]["2014"], R["national"]["2024"]
add_anchor("2014 国家中位 share21", fmt_pct(n14["share21"]["median"]))
add_anchor("2014 国家 IQR 下", fmt_pct(n14["share21"]["q1"]))
add_anchor("2014 国家 IQR 上", fmt_pct(n14["share21"]["q3"]))
add_anchor("2014 国家 CI 下", fmt_pct(n14["share21"]["ci95"][0]))
add_anchor("2014 国家 CI 上", fmt_pct(n14["share21"]["ci95"][1]))
add_anchor("2014 剔除旗标国家中位", fmt_pct(n14["share21_unflagged"]["median"]))
add_anchor("2014 TOTAL 分母中位", fmt_pct(n14["share21_total_denom"]["median"]))
add_anchor("2024 国家中位 share21", fmt_pct(n24["share21"]["median"]))
add_anchor("2024 国家 IQR 下", fmt_pct(n24["share21"]["q1"]))
add_anchor("2024 国家 IQR 上", fmt_pct(n24["share21"]["q3"]))
add_anchor("2024 国家 CI 下", fmt_pct(n24["share21"]["ci95"][0]))
add_anchor("2024 国家 CI 上", fmt_pct(n24["share21"]["ci95"][1]))
add_anchor("2024 TOTAL 分母中位", fmt_pct(n24["share21_total_denom"]["median"]))

nc_all, nc_unf, nc_tot = R["national_change"]["all"], R["national_change"]["unflagged"], R["national_change"]["total_denom"]
add_anchor("共同国家配对变化中位", fmt_pp(nc_all["median"]))
add_anchor("共同国家配对变化 CI 下", "%.2f" % nc_all["ci95"][0])
add_anchor("共同国家配对变化 CI 上", "%.2f" % nc_all["ci95"][1])
add_anchor("共同国家配对 Wilcoxon p", fmt4(nc_all["wilcoxon"]["p_two_sided"]))
add_anchor("剔除旗标后配对变化中位", fmt_pp(nc_unf["median"]))
add_anchor("剔除旗标后配对变化 CI 下", "%.2f" % nc_unf["ci95"][0])
add_anchor("剔除旗标后配对变化 CI 上", "%.2f" % nc_unf["ci95"][1])
add_anchor("剔除旗标后配对 Wilcoxon p", fmt4(nc_unf["wilcoxon"]["p_two_sided"]))
add_anchor("TOTAL 分母配对变化中位", fmt_pp(nc_tot["median"]))
add_anchor("TOTAL 分母配对变化 CI 下", "%.2f" % nc_tot["ci95"][0])
add_anchor("TOTAL 分母配对变化 CI 上", "%.2f" % nc_tot["ci95"][1])
add_anchor("TOTAL 分母配对 Wilcoxon p", fmt4(nc_tot["wilcoxon"]["p_two_sided"]))

# 2024 年表中列为 share21中位数（IQR）/% ，正文列出 B/A/L/I/Q/U 六类带 %，
# 其余表中类别（R/F/G/C）单元格按 8.2 位小数不带 %（% 在列头），故探针分两种写法。
for sec, lab in [("B", "2024 B 中位"), ("A", "2024 A 中位"), ("L", "2024 L 中位"),
                 ("I", "2024 I 中位"), ("Q", "2024 Q 中位"), ("U", "2024 U 中位")]:
    yr = lab.split()[0]
    add_anchor(lab, fmt_pct(R["sections"][sec][yr]["share21"]["median"]))
for sec, lab in [("R", "2024 R 中位（表2 无 % 单元格）"), ("F", "2024 F 中位（表2 无 % 单元格）"),
                 ("G", "2024 G 中位（表2 无 % 单元格）"), ("C", "2024 C 中位（表2 无 % 单元格）")]:
    yr = lab.split()[0]
    add_anchor(lab, "%.2f" % (R["sections"][sec][yr]["share21"]["median"] * 100))
# 2014 年完整行业结果已移入补充表 S4，正文仅列 B/A/U 最高与 I/D/G 最低六类
for sec, lab in [("B", "2014 B 中位"), ("A", "2014 A 中位"), ("U", "2014 U 中位"),
                 ("I", "2014 I 中位"), ("D", "2014 D 中位"), ("G", "2014 G 中位")]:
    yr = lab.split()[0]
    add_anchor(lab, fmt_pct(R["sections"][sec][yr]["share21"]["median"]))

rc24, rc14 = A["rest_contrast"]["2024"], A["rest_contrast"]["2014"]
for sec, lab in [("B", "2024 行业外对照 B"), ("T", "2024 行业外对照 T"), ("A", "2024 行业外对照 A"),
                 ("L", "2024 行业外对照 L"), ("F", "2024 行业外对照 F"), ("I", "2024 行业外对照 I"),
                 ("G", "2024 行业外对照 G"), ("Q", "2024 行业外对照 Q")]:
    add_anchor(lab, fmt_pp(rc24[sec]["rest"]["median"]))
for sec, lab in [("B", "2024 行业外对照 B"), ("A", "2024 行业外对照 A"), ("L", "2024 行业外对照 L"),
                 ("F", "2024 行业外对照 F"), ("I", "2024 行业外对照 I"), ("G", "2024 行业外对照 G"),
                 ("Q", "2024 行业外对照 Q")]:
    add_anchor(lab + " CI 下", "%.2f" % rc24[sec]["rest"]["ci95"][0])
    add_anchor(lab + " CI 上", "%.2f" % rc24[sec]["rest"]["ci95"][1])
for sec, lab in [("A", "2014 行业外对照 A"), ("B", "2014 行业外对照 B"), ("F", "2014 行业外对照 F"),
                 ("I", "2014 行业外对照 I"), ("C", "2014 行业外对照 C"), ("G", "2014 行业外对照 G"),
                 ("H", "2014 行业外对照 H")]:
    add_anchor(lab, fmt_pp(rc14[sec]["rest"]["median"]))
add_anchor("2014 行业外对照 H CI 下", "%.2f" % rc14["H"]["rest"]["ci95"][0])
add_anchor("2014 行业外对照 H CI 上", "%.2f" % rc14["H"]["rest"]["ci95"][1])

uc = A["unified_change"]
for sec, lab in [("K", "统一规则 K 中位变化"), ("N", "统一规则 N 中位变化"), ("D", "统一规则 D 中位变化"),
                 ("S", "统一规则 S 中位变化"), ("J", "统一规则 J 中位变化"), ("L", "统一规则 L 中位变化"),
                 ("E", "统一规则 E 中位变化"), ("P", "统一规则 P 中位变化"), ("B", "统一规则 B 中位变化")]:
    add_anchor(lab, fmt_pp(uc[sec]["all"]["median"]))
add_anchor("统一规则 K CI 下", "%.2f" % uc["K"]["all"]["ci95"][0])
add_anchor("统一规则 K CI 上", "%.2f" % uc["K"]["all"]["ci95"][1])
add_anchor("统一规则 N CI 下", "%.2f" % uc["N"]["all"]["ci95"][0])
add_anchor("统一规则 N CI 上", "%.2f" % uc["N"]["all"]["ci95"][1])
add_anchor("统一规则 N Wilcoxon p", fmt4(uc["N"]["all"]["wilcoxon"]["p_two_sided"]))
add_anchor("统一规则 N BH q", fmt4(uc["N"]["all"]["q_wilcoxon_bh"]))

add_anchor("行业外对照 vs 常规对照 Spearman 2024", fmt4(rc24["_summary"]["spearman_old_vs_rest_median"]))
add_anchor("行业外对照 vs 常规对照 Spearman 2014", fmt4(rc14["_summary"]["spearman_old_vs_rest_median"]))
ks = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O", "P", "Q", "R", "S", "U"]
rho2 = spearman([rc14[s]["rest"]["median"] for s in ks], [rc24[s]["rest"]["median"] for s in ks])
add_anchor("行业外对照 2014 vs 2024 Spearman（复算 %.6f）" % rho2, fmt4(rho2))
add_anchor("share21 中位 2014 vs 2024 Spearman", fmt4(R["patterns"]["spearman_share21_2014_vs_2024"]))

# v4 §3.5 只列阈值范围两端：2014 年 40.36% 至 44.33%、2024 年 47.61% 至 48.25%
add_anchor("阈值 0.90 2014 国家中位（下限）",
           fmt_pct(R["threshold_sensitivity"]["090"]["2014"]["national"]["share21"]["median"]))
add_anchor("阈值 0.80 2014 国家中位（上限）",
           fmt_pct(R["threshold_sensitivity"]["080"]["2014"]["national"]["share21"]["median"]))
add_anchor("阈值 0.90 2024 国家中位（下限）",
           fmt_pct(R["threshold_sensitivity"]["090"]["2024"]["national"]["share21"]["median"]))
add_anchor("阈值 0.95 2024 国家中位（上限）",
           fmt_pct(R["threshold_sensitivity"]["095"]["2024"]["national"]["share21"]["median"]))

scU = R["small_counts"]["sections_2024"]["U"]
add_anchor("U 小计数 D_GE4 中位", "%.1f" % scU["dge4_median"])

anchor_fail = [a for a in anchors if not a["in_pdf"]]

# ---------- 6) STROBE v4 校验结果 ----------
strobe_verify = json.loads((SRC / "verify_strobe_zh_v4.json").read_text(encoding="utf-8"))

# ---------- 7) 检查项与结论 ----------
checks = {
    "sha_md_unchanged": hash_ok["md"],
    "sha_docx_unchanged": hash_ok["docx"],
    "sha_pdf_unchanged": hash_ok["pdf"],
    "gate_text_all_ok": all(v["rc"] == 0 and not v["fails"] and not v["warns"] for v in gate_logs.values()),
    "pdf_pages_9": pdf_info["pages"] == 9,
    "pdf_no_blank_or_short": not pdf_info["blank_pages"] and not pdf_info["short_pages"],
    "pdf_no_residues": pdf_info["residue_ok"],
    "pdf_refs_1_to_19": pdf_info["refs_present"],
    "pdf_self_cites_ge_2_each": all(v >= 2 for v in pdf_info["self_cites_flat"].values()),
    "pdf_journal_name_cn_ge_3": pdf_info["journal_name_cn"] >= 3,
    "pdf_journal_name_en_ge_3": pdf_info["journal_name_en"] >= 3,
    "pdf_page_numbers": pdf_info["page_numbers_1_to_9"],
    "docx_tables_3": docx_info["tables"] == 3,
    "docx_table_rows": docx_info["table_rows"] == [8, 7, 22],
    "docx_images_3": docx_info["images"] == 3,
    "docx_sections_1_col_1": docx_info["sections"] == 1 and docx_info["section_cols"] == ["1"],
    "num_pdf_missing_none": num_recon["missing_pdf_empty"],
    "num_pdf_extra_allowed": num_recon["extra_pdf_allowed"],
    "num_docx_missing_none": num_recon["missing_docx_empty"],
    "num_docx_extra_allowed": num_recon["extra_docx_allowed"],
    "anchors_all_in_pdf": not anchor_fail,
    "strobe_verify_pass": strobe_verify["failed"] == 0,
}
verdict = "PASS" if all(checks.values()) else "FAIL"

result = {
    "hashes": hashes,
    "hash_ok": hash_ok,
    "gate_text": gate_logs,
    "pdf": pdf_info,
    "docx": docx_info,
    "number_reconciliation": num_recon,
    "anchors": anchors,
    "anchor_fail": anchor_fail,
    "strobe_verify": {"total": strobe_verify["total"], "failed": strobe_verify["failed"]},
    "checks": checks,
    "verdict": verdict,
}
(SRC / "gateC_zh_v4_result.json").write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")

lines = []
lines.append("=== HASHES ===")
lines.append(json.dumps(hash_ok, ensure_ascii=False))
lines.append("=== GATE_TEXT ===")
for k, v in gate_logs.items():
    lines.append("%s rc=%s | %s | fails %d warns %d" % (k, v["rc"], v["verdict"], len(v["fails"]), len(v["warns"])))
lines.append("=== PDF ===")
lines.append("pages %s chars %s per_page %s" % (pdf_info["pages"], pdf_info["chars"], per))
lines.append("min/max %s/%s short %s blank %s" % (pdf_info["per_page_min"], pdf_info["per_page_max"], pdf_info["short_pages"], pdf_info["blank_pages"]))
lines.append("residues %s residue_ok %s" % (pdf_info["residues"], pdf_info["residue_ok"]))
lines.append("author_fields %s" % json.dumps(pdf_info["author_fields"], ensure_ascii=False))
lines.append("refs_missing %s self_cites %s self_cites_flat %s journal_cn %s journal_en %s" % (pdf_info["ref_missing_markers"], pdf_info["self_cites"], pdf_info["self_cites_flat"], pdf_info["journal_name_cn"], pdf_info["journal_name_en"]))
lines.append("tables %s figs %s" % (pdf_info["table_titles"], pdf_info["figure_captions"]))
lines.append("=== DOCX ===")
lines.append(json.dumps(docx_info, ensure_ascii=False))
lines.append("=== NUMBERS ===")
lines.append(json.dumps(num_recon, ensure_ascii=False, indent=1))
lines.append("=== ANCHORS === %d fail %d" % (len(anchors), len(anchor_fail)))
for a in anchor_fail:
    lines.append("  MISSING ANCHOR: " + json.dumps(a, ensure_ascii=False))
lines.append("=== STROBE VERIFY === total %s failed %s" % (strobe_verify["total"], strobe_verify["failed"]))
lines.append("=== CHECKS ===")
for k, v in checks.items():
    lines.append(("OK   " if v else "FAIL ") + k)
lines.append("VERDICT: " + verdict)
out_txt = "\n".join(lines) + "\n"
(SRC / "gateC_zh_v4_stdout.txt").write_text(out_txt, encoding="utf-8", newline="\n")
print(out_txt)
