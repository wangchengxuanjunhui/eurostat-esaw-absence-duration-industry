# -*- coding: utf-8 -*-
"""Anchor and count verification for STROBE_checklist_v0.3.md against Manuscript_draft_v0.3.md.

Read-only. Exit code 0 only if every check passes.
"""
import os
import re
import csv
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
MS = os.path.join(BASE, "Manuscript_draft_v0.3.md")
ST = os.path.join(BASE, "STROBE_checklist_v0.3.md")
FIG = os.path.join(BASE, "figures")
S2 = os.path.join(os.path.dirname(BASE), "阶段2-Eurostat缺勤时长行业")

fails = []
checks = 0


def check(cond, msg):
    global checks
    checks += 1
    if not cond:
        fails.append(msg)


ms_text = open(MS, encoding="utf-8").read()
ms = ms_text.splitlines()
st_text = open(ST, encoding="utf-8").read()

# ---------------------------------------------------------------- manuscript anchors
check(len(ms) == 505, f"manuscript line count {len(ms)} != 505")
check(len(ms_text) == 75389, f"manuscript char count {len(ms_text)} != 75389")
check(len(ms_text.encode("utf-8")) == 75902, f"manuscript byte count {len(ms_text.encode('utf-8'))} != 75902")

anchors = {
    1: "DRAFT v0.3",
    3: "# Long-term absence duration composition",
    13: "## Abstract",
    15: "**Purpose:**",
    17: "**Keywords:**",
    21: "## 1. Introduction",
    39: "## 2. Data and methods",
    41: "### 2.1 Data source and indicators",
    55: "### 2.2 Sample construction and definitions",
    63: "### 2.3 Analysis plan and outcomes",
    71: "### 2.4 Statistical analysis",
    75: "### 2.5 Study size, bias and missing data",
    81: "## 3. Results",
    83: "### 3.1 Sample coverage, reporting completeness and flags",
    89: "### 3.2 National long-term absence share",
    93: "### 3.3 Changes between 2014 and 2024",
    97: "### 3.4 Sector-level composition",
    107: "### 3.5 Sector-level changes",
    113: "### 3.6 Sensitivity analyses",
    125: "## 4. Discussion",
    141: "## 5. Conclusions",
    147: "## Declarations",
    175: "## References",
    203: "## Tables",
    491: "## Figure legends",
    505: "Internal working draft v0.3",
}
for n, key in anchors.items():
    check(key in ms[n - 1], f"anchor missing at L{n}: {key}")

tables = {
    205: "### Table 1.",
    242: "### Table 2.",
    254: "### Table 2B.",
    282: "### Table 3.",
    292: "### Table 3B.",
    314: "### Table 4.",
    342: "### Table 5.",
    369: "### Table 6.",
    397: "### Table 7.",
    408: "### Table 8.",
}
for n, key in tables.items():
    check(ms[n - 1].startswith(key), f"table heading missing at L{n}: {key}")

figs = {493: "**Figure 1.**", 495: "**Figure 2.**", 497: "**Figure 3.**",
        499: "**Figure 4.**", 501: "**Figure 5.**"}
for n, k in figs.items():
    check(ms[n - 1].startswith(k), f"figure legend missing at L{n}: {k}")

# declaration / data / code availability anchors
for n, k in {149: "**Ethics statement:**", 151: "**Consent for publication:**",
             153: "**Data availability:**", 155: "**Code availability:**",
             157: "**Declaration of competing interest:**", 159: "**Funding:**",
             161: "**CRediT authorship contribution statement:**",
             163: "**Acknowledgements:**", 165: "**Declaration of generative AI",
             167: "**Reporting guideline:**", 169: "**Chinese journal note"} .items():
    check(k in ms[n - 1], f"declaration anchor missing at L{n}: {k}")

REPO = "https://github.com/wangchengxuanjunhui/eurostat-esaw-absence-duration-industry"
check(REPO in ms[152], "Data availability line missing repository URL")
check(REPO in ms[154], "Code availability line missing repository URL")
check(ms_text.count(REPO) == 2, f"repository URL occurrences {ms_text.count(REPO)} != 2")
check("will be inserted in the submission version" not in ms_text, "placeholder availability phrase remains")
check(REPO in st_text, "checklist does not mention repository URL")

# references: 21 numbered entries at L177-L197, last is STROBE
refs = [ln for ln in ms[176:197] if re.match(r"^\[\d+\] ", ln)]
check(len(refs) == 21, f"reference lines {len(refs)} != 21")
check("von Elm" in refs[-1], "STROBE reference (von Elm) not last reference")
check(ms_text.count("中国安全科学学报, 20") == 3, "journal self-citations != 3")

# abstract / keywords / tables / figures
abstract = ms_text.split("## Abstract")[1].split("**Keywords:**")[0]
abs_clean = re.sub(r"\*\*(Purpose|Methods|Results|Conclusions):\*\*", "", abstract)
aw = len(abs_clean.split())
check(aw == 381, f"abstract words {aw} != 381")
kw = ms_text.split("**Keywords:**")[1].split("\n")[0]
nk = len([k for k in kw.split(";") if k.strip()])
check(nk == 6, f"keywords {nk} != 6")
nt = len(re.findall(r"^### Table ", ms_text, flags=re.M))
check(nt == 10, f"tables {nt} != 10")
nf = len(re.findall(r"^\*\*Figure \d+\.", ms_text, flags=re.M))
check(nf == 5, f"figure legends {nf} != 5")

# ---------------------------------------------------------------- checklist table parse
rows = []
for ln in st_text.splitlines():
    if not ln.startswith("|"):
        continue
    cells = [c.strip() for c in ln.strip().strip("|").split("|")]
    if len(cells) != 5:
        continue
    if re.fullmatch(r"\d{1,2}[a-e]?", cells[0]):
        rows.append(cells)

expected_ids = ["1a", "1b", "2", "3", "4", "5", "6a", "6b", "7", "8", "9", "10", "11",
                "12a", "12b", "12c", "12d", "12e", "13a", "13b", "13c", "14a", "14b", "14c",
                "15", "16a", "16b", "16c", "17", "18", "19", "20", "21", "22"]
check(len(rows) == 34, f"checklist rows {len(rows)} != 34")
check([r[0] for r in rows] == expected_ids, "checklist item ids or order mismatch")

status = {}
for r in rows:
    status[r[0]] = r[3]
counts = {}
for s in status.values():
    counts[s] = counts.get(s, 0) + 1
check(counts.get("Reported", 0) == 33, f"Reported count {counts.get('Reported', 0)} != 33")
check(counts.get("Partial", 0) == 0, f"Partial count {counts.get('Partial', 0)} != 0")
check(counts.get("Pending", 0) == 0, f"Pending count {counts.get('Pending', 0)} != 0")
check(counts.get("N/A", 0) == 1, f"N/A count {counts.get('N/A', 0)} != 1")
check(status.get("6b") == "N/A", "item 6b must be N/A")
non_na = 34 - counts.get("N/A", 0)
cov = counts.get("Reported", 0) / non_na * 100
check(cov >= 95.0, f"Reported coverage {cov:.1f}% < 95%")
check(counts.get("Reported", 0) / 34 * 100 >= 95.0, "Reported share of all sub-items < 95%")

# every non-N/A row must point to a manuscript line number or section anchor
for r in rows:
    if r[0] == "6b":
        continue
    loc = r[2]
    check(("L" in loc or "§" in loc or "Declarations" in loc or "Title" in loc or "Abstract" in loc),
          f"row {r[0]} has no manuscript location: {loc}")

# ---------------------------------------------------------------- key numbers present in manuscript
tokens = ["40.36%", "47.61%", "+1.34", "p = 0.6496", "+0.50", "0.9961",
          "0.9850", "0.8361", "0.5762", "+11.18", "-7.14", "5,165", "1,903", "1,404",
          "9.33%", "7.02%", "0.6793", "0.9599", "44.08%", "41.92%", "59,872", "57,978",
          "59.30%", "38.53%", "78.72%", "0.77%"]
for tok in tokens:
    check(tok in ms_text, f"manuscript missing token cited in checklist: {tok}")

# ---------------------------------------------------------------- supporting files and counts
for fn in ["Figure1_sample_and_completeness.png", "Figure1_sample_and_completeness.tif",
           "Figure2_national_share21.png", "Figure2_national_share21.tif",
           "Figure3_national_change.png", "Figure3_national_change.tif",
           "Figure4_sector_share21_2024.png", "Figure4_sector_share21_2024.tif",
           "Figure5_sector_contrast.png", "Figure5_sector_contrast.tif",
           "Figure1_source.csv", "Figure2_source.csv", "Figure3_source.csv",
           "Figure4_source.csv", "Figure5_source.csv",
           "figure_captions.md", "figure_sources.json", "verify_figures_v02.json"]:
    check(os.path.exists(os.path.join(FIG, fn)), f"figure file missing: {fn}")

for fn in ["Table_S1_country_year_sector_v0.2.csv", "Supplementary_tables_v0.2.md",
           "check_numbers_v02_result.json", "check_numbers_v03_result.json",
           "STROBE_checklist_v0.3.md", "创新性评估.md", "目标刊推荐.md",
           "门禁核验_v0.2.md", "对抗自审_v01.md", "Revision_notes_v0.2.md"]:
    check(os.path.exists(os.path.join(BASE, fn)), f"stage3 file missing: {fn}")

for fn in ["results_stage2.json", "results_v02_addendum.json", "absence_industry_panel.csv"]:
    check(os.path.exists(os.path.join(S2, fn)), f"stage2 file missing: {fn}")

with open(os.path.join(BASE, "Table_S1_country_year_sector_v0.2.csv"), encoding="utf-8-sig") as fh:
    s1 = list(csv.DictReader(fh))
check(len(s1) == 696, f"Table S1 rows {len(s1)} != 696")
check(sum(1 for r in s1 if r["year"] == "2014") == 344, "Table S1 2014 rows != 344")
check(sum(1 for r in s1 if r["year"] == "2024") == 352, "Table S1 2024 rows != 352")

with open(os.path.join(S2, "absence_industry_panel.csv"), encoding="utf-8-sig") as fh:
    panel = list(csv.DictReader(fh))
check(len(panel) == 1342, f"panel rows {len(panel)} != 1342")

# ---------------------------------------------------------------- verdict
print(f"checks: {checks}, fails: {len(fails)}")
if fails:
    for f in fails[:40]:
        print("FAIL:", f)
    sys.exit(1)
print(f"checklist rows: {len(rows)} | Reported {counts.get('Reported', 0)} | N/A {counts.get('N/A', 0)} | "
      f"Reported coverage {cov:.1f}% (non-N/A) / {counts.get('Reported', 0) / 34 * 100:.1f}% (all)")
print("VERDICT PASS")
