# -*- coding: utf-8 -*-
"""Build Manuscript_draft_v0.3.md from v0.2: fill the public repository link into the
Data availability and Code availability statements (L153, L155), refresh the version
header (L1) and correct the footer note (L505). All other lines byte-identical."""
import hashlib
import json
import os

BASE = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线"
S3 = os.path.join(BASE, "阶段3-Eurostat缺勤时长行业")
SRC = r"C:\Users\ThinkBook\Desktop\MyAIWork\_src\round013_absence_industry\stage3"
OLD = os.path.join(S3, "Manuscript_draft_v0.2.md")
NEW = os.path.join(S3, "Manuscript_draft_v0.3.md")
REPO = "https://github.com/wangchengxuanjunhui/eurostat-esaw-absence-duration-industry"

with open(OLD, encoding="utf-8") as fh:
    old_text = fh.read()
old_sha = hashlib.sha256(old_text.encode("utf-8")).hexdigest()
assert old_sha == "d774917f4be88bc0f8e170b89f13a2fbb43b751242392d918b6d07d12e5aa059", old_sha
assert old_text.endswith("\n")
lines = old_text.split("\n")
assert len(lines) == 506 and lines[-1] == "", len(lines)  # 505 content lines + trailing empty

exp1 = lines[0]
assert exp1.startswith("> **DRAFT v0.2 "), exp1[:60]
exp153 = lines[152]
assert exp153.startswith("**Data availability:**"), exp153[:40]
exp155 = lines[154]
assert exp155.startswith("**Code availability:**"), exp155[:40]
exp505 = lines[504]
assert exp505.startswith("*Internal working draft v0.2"), exp505[:40]

new1 = ("> **DRAFT v0.3 — English working draft for internal review; target journal 中国安全科学学报 "
        "(Chinese submission version to follow).** Prepared 2026-12-26 for round-013 candidate 1. "
        "v0.3 fills the public repository link into the Data availability and Code availability statements "
        "(L153 and L155) and corrects the footer note on Figures 4 and 5; no data, table, figure, result "
        "or reference changed relative to v0.2. Descriptive ecological analysis; no causal claims.")

new153 = ("**Data availability:** Eurostat ESAW table hsw_n2_04 (DOI 10.2908/HSW_N2_04) is publicly "
          "available from Eurostat (https://ec.europa.eu/eurostat/databrowser/). Derived data, analysis "
          "scripts, result files and supplementary tables are available in the public repository "
          f"{REPO} (manuscript, docs, supplementary and results folders); the repository contains "
          "aggregate statistics only and no individual-level data.")

new155 = ("**Code availability:** The stage-1 verification, stage-2 main analysis, v0.2 addendum, "
          "number-verification, STROBE verification and figure-generation scripts are available in the "
          "code folder of the same public repository: "
          f"{REPO}")

new505 = ("*Internal working draft v0.3 (2026-12-26). Figures 4 and 5 and their source CSVs follow the "
          "v0.2 rest-of-industry contrast definition. Numbers traceable to "
          "`阶段2-Eurostat缺勤时长行业/results_stage2.json`, `results_v02_addendum.json` and "
          "`absence_industry_panel.csv`; see Numbers_traceability.md and check_numbers_v03.py. The EU27 "
          "aggregate benchmark is recomputed from the stage-1 cache JSON.*")

new_lines = list(lines)
new_lines[0] = new1
new_lines[152] = new153
new_lines[154] = new155
new_lines[504] = new505

# assert only those four lines differ
changed = [i for i, (a, b) in enumerate(zip(lines, new_lines)) if a != b]
assert changed == [0, 152, 154, 504], changed

new_text = "\n".join(new_lines)
assert REPO not in old_text, "repo link already in v0.2"
assert new_text.count(REPO) == 2, new_text.count(REPO)
assert "will be inserted in the submission version" not in new_text

with open(NEW, "w", encoding="utf-8", newline="\n") as fh:
    fh.write(new_text)

sha = hashlib.sha256(new_text.encode("utf-8")).hexdigest()
info = {
    "source": "Manuscript_draft_v0.2.md",
    "source_sha256": old_sha,
    "output": "Manuscript_draft_v0.3.md",
    "sha256": sha,
    "lines": len(new_text.splitlines()),
    "chars": len(new_text),
    "bytes": len(new_text.encode("utf-8")),
    "changed_lines_1based": [i + 1 for i in changed],
    "repo_url": REPO,
    "repo_url_occurrences": new_text.count(REPO),
}
with open(os.path.join(SRC, "build_manuscript_v03_check.json"), "w", encoding="utf-8", newline="\n") as fh:
    json.dump(info, fh, ensure_ascii=False, indent=1)
print(json.dumps(info, ensure_ascii=False, indent=1))
