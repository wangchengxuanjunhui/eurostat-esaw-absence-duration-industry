# -*- coding: utf-8 -*-
"""R-01 Injury Epidemiology authorship correction (2026-12-30 user order 四; 2026-12-31).

Creates the sole-author manuscript v7 from the frozen v6 manuscript. Scientific content,
numbers, tables, figures and claims are unchanged; only author identity, corresponding
author, competing-interests subject, contributions and AI-use responsibility wording change.

  L5   **Authors:** Chengxuan Wang¹, Weihua Yang¹*  -> **Author:** Chengxuan Wang¹*
  L9   *Corresponding author: Weihua Yang ...       -> *Corresponding author: Chengxuan Wang ...
  L114 verified by the authors, who take ...       -> verified by the author, who takes ...
  L232 The authors declare that they have no competing interests. -> The author declares that they have no competing interests.
  L240 remove Weihua Yang contribution and Both authors ... -> The author read and approved the final manuscript.
  L256 same singular AI responsibility wording as L114

Outputs (stage-3 directory):
  Manuscript_en_v7_InjuryEpidemiology.md
  STROBE_checklist_v7.md
  verify_strobe_v7.py
  check_numbers_en_v7.py
Writes build_en_v7_authorship_check.json next to this script.
"""
import hashlib
import io
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
S3 = os.path.join(ROOT, "论文流水线", "阶段3-Eurostat缺勤时长行业")

checks = []
fails = []


def check(cond, msg):
    checks.append({"check": msg, "pass": bool(cond)})
    if not cond:
        fails.append(msg)


def rd(p):
    return io.open(p, encoding="utf-8").read()


V6_RAW_SHA = "8457dd67509b243329986f09a8d7bfdfe2a8f1aac1aff8ccbf845b9def46fa1e"
ms6_path = os.path.join(S3, "Manuscript_en_v6_InjuryEpidemiology.md")
raw6 = open(ms6_path, "rb").read()
check(hashlib.sha256(raw6).hexdigest() == V6_RAW_SHA, "v6 manuscript raw sha256 unchanged")
text6 = raw6.decode("utf-8").replace("\r\n", "\n")
lines0 = text6.splitlines()
check(len(lines0) == 518, f"v6 lines {len(lines0)} == 518")
lines = list(lines0)


def edit(idx, old, new, label):
    cnt = lines[idx].count(old)
    check(cnt == 1, f"{label} at v7 line {idx + 1}: expected 1 occurrence, got {cnt}")
    if cnt == 1:
        lines[idx] = lines[idx].replace(old, new)


edit(4,
     "**Authors:** Chengxuan Wang¹, Weihua Yang¹*",
     "**Author:** Chengxuan Wang¹*",
     "L5 sole author block")
edit(8,
     "**\\*Corresponding author:** Weihua Yang, School of Safety Engineering",
     "**\\*Corresponding author:** Chengxuan Wang, School of Safety Engineering",
     "L9 corresponding author Chengxuan Wang")
edit(113,
     "All estimates were checked and verified by the authors, who take responsibility for the content.",
     "All estimates were checked and verified by the author, who takes responsibility for the content.",
     "L114 Methods AI responsibility singular")
edit(231,
     "The authors declare that they have no competing interests.",
     "The author declares that they have no competing interests.",
     "L232 competing interests singular")
edit(239,
     " Writing – review and editing. Weihua Yang: Supervision, Writing – review and editing. Both authors read and approved the final manuscript.",
     " Writing – review and editing. The author read and approved the final manuscript.",
     "L240 contributions single author")
edit(255,
     "All estimates were checked and verified by the authors, who take responsibility for the content.",
     "All estimates were checked and verified by the author, who takes responsibility for the content.",
     "L256 Declarations AI responsibility singular")

ms7_text = "\n".join(lines) + "\n"
n_lines = len(ms7_text.splitlines())
chars = len(ms7_text)
bytes_lf = len(ms7_text.encode("utf-8"))
check(n_lines == 518, f"v7 manuscript lines {n_lines} == 518")
check("Weihua" not in ms7_text, "Weihua removed from v7")
check("Yang" not in ms7_text, "Yang removed from v7")
check("Both authors" not in ms7_text, "Both authors removed")
check("the authors" not in ms7_text, "plural 'the authors' removed")
check("**Author:** Chengxuan Wang¹*" in ms7_text, "sole-author line present")
check("**\\*Corresponding author:** Chengxuan Wang, School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China. Email: 16263597@cumt.edu.cn" in ms7_text,
      "corresponding author block present")
check(ms7_text.count("Chengxuan Wang") == 4, f"Chengxuan Wang occurrences {ms7_text.count('Chengxuan Wang')} == 4")
check(ms7_text.count("the author,") == 2, "singular AI responsibility wording twice")
check("The author declares that they have no competing interests." in ms7_text, "single-author competing interests")
check("Chengxuan Wang: Conceptualization, Data curation, Formal analysis, Investigation, Methodology, Software, Validation, Visualization, Writing – original draft, Writing – review and editing. The author read and approved the final manuscript." in ms7_text,
      "single-author contributions paragraph")

# unchanged scientific structure
m_abs = re.search(r"## Abstract\n\n(.+?)\n\n\*\*Keywords:\*\*", ms7_text, re.S)
check(bool(m_abs), "v7 abstract block found")
abstract = m_abs.group(1) if m_abs else ""
abs_clean = re.sub(r"\*\*(Background|Methods|Results|Conclusions):\*\*", "", abstract)
aw = len(abs_clean.split())
abs_tokens = len(abstract.split())
check(aw == 345 and abs_tokens == 349, f"v7 abstract unchanged 345/349: got {aw}/{abs_tokens}")
check(len(re.findall(r"^### Table \d+\.", ms7_text, re.M)) == 6, "6 tables preserved")
check(len(re.findall(r"^\*\*Figure \d+\.", ms7_text, re.M)) == 5, "5 figure legends preserved")
check(ms7_text.count("doi:") >= 22, "22 references kept")

# diff report: only the 6 intended lines differ
changed = [i + 1 for i, (a, b) in enumerate(zip(lines0, lines)) if a != b]
check(changed == [5, 9, 114, 232, 240, 256], f"changed lines {changed} == [5, 9, 114, 232, 240, 256]")

ms7_path = os.path.join(S3, "Manuscript_en_v7_InjuryEpidemiology.md")
io.open(ms7_path, "w", encoding="utf-8", newline="\n").write(ms7_text)
check(io.open(ms7_path, encoding="utf-8").read() == ms7_text, "v7 manuscript roundtrip")
sha7 = hashlib.sha256(ms7_text.encode("utf-8")).hexdigest()
check(hashlib.sha256(open(ms6_path, "rb").read()).hexdigest() == V6_RAW_SHA, "v6 manuscript untouched")

# ================================================================== STROBE checklist v7
st6_path = os.path.join(S3, "STROBE_checklist_v6.md")
st6 = rd(st6_path)
check(len(st6.splitlines()) == 53, f"STROBE v6 lines {len(st6.splitlines())} == 53")
st7 = st6
repls = [
    ("# STROBE checklist · English v6 manuscript for Injury Epidemiology",
     "# STROBE checklist · English v7 manuscript for Injury Epidemiology", 1),
    ("Date 2026-12-28 | Corresponds to `Manuscript_en_v6_InjuryEpidemiology.md` (518 lines, 98725 characters / 99464 bytes,",
     f"Date 2026-12-31 | Corresponds to `Manuscript_en_v7_InjuryEpidemiology.md` ({n_lines} lines, {chars} characters / {bytes_lf} bytes,", 1),
    ("reference [22] of the v6 manuscript", "reference [22] of the v7 manuscript", 1),
    ("Anchors refer to `Manuscript_en_v6_InjuryEpidemiology.md` (518 lines, 98725 characters / 99464 bytes).",
     f"Anchors refer to `Manuscript_en_v7_InjuryEpidemiology.md` ({n_lines} lines, {chars} characters / {bytes_lf} bytes).", 1),
    ("checked by `verify_strobe_v6.py`", "checked by `verify_strobe_v7.py`", 1),
]
for old, new, cnt in repls:
    got = st7.count(old)
    check(got == cnt, f"STROBE replacement expected {cnt} got {got}: {old[:60]}")
    if got == cnt:
        st7 = st7.replace(old, new)
check("v6" not in st7, "STROBE v7 has no v6 refs")
check("v7" in st7, "STROBE v7 has v7 refs")
check("98725" not in st7 and "99464" not in st7, "STROBE v7 no old v6 counts")
st7_path = os.path.join(S3, "STROBE_checklist_v7.md")
io.open(st7_path, "w", encoding="utf-8", newline="\n").write(st7)
check(rd(st7_path) == st7, "STROBE v7 roundtrip")

# ================================================================== verify_strobe_v7.py
vs6 = rd(os.path.join(S3, "verify_strobe_v6.py"))
vs7 = vs6
vs7 = vs7.replace("Manuscript_en_v6_InjuryEpidemiology.md", "Manuscript_en_v7_InjuryEpidemiology.md")
vs7 = vs7.replace("STROBE_checklist_v6.md", "STROBE_checklist_v7.md")
vs7 = vs7.replace("verify_strobe_v6.json", "verify_strobe_v7.json")
vs7 = vs7.replace("verify_strobe_v6.py", "verify_strobe_v7.py")
vs7 = vs7.replace('check(len(ms_text) == 98725, f"manuscript char count {len(ms_text)} != 98725")',
                  f'check(len(ms_text) == {chars}, f"manuscript char count {{len(ms_text)}} != {chars}")')
vs7 = vs7.replace('check(len(ms_text.encode("utf-8")) == 99464, f"manuscript byte count {len(ms_text.encode(\'utf-8\'))} != 99464")',
                  f'check(len(ms_text.encode("utf-8")) == {bytes_lf}, f"manuscript byte count {{len(ms_text.encode(\'utf-8\'))}} != {bytes_lf}")')
vs7 = vs7.replace("    5: '**Authors:** Chengxuan Wang',", "    5: '**Author:** Chengxuan Wang',")
vs7 = vs7.replace("    9: 'Weihua Yang',",
                  "    9: '**\\\\*Corresponding author:** Chengxuan Wang',")
check("98699" not in vs7 and "99464" not in vs7 and "98725" not in vs7, "verify_strobe_v7 no stale counts")
check("Weihua" not in vs7, "verify_strobe_v7 no Weihua anchor")
vs7_path = os.path.join(S3, "verify_strobe_v7.py")
io.open(vs7_path, "w", encoding="utf-8", newline="\n").write(vs7)

# ================================================================== check_numbers_en_v7.py
cn6_path = os.path.join(S3, "check_numbers_en_v6.py")
cn6 = rd(cn6_path)
cn7 = cn6.replace("Manuscript_en_v6_InjuryEpidemiology.md", "Manuscript_en_v7_InjuryEpidemiology.md")
cn7 = cn7.replace("check_numbers_en_v6_result.json", "check_numbers_en_v7_result.json")
new_lines = []
for ln in cn7.splitlines():
    if 'need("**Authors:** Chengxuan Wang¹, Weihua Yang¹*" in T, "author block")' in ln:
        ln = 'need("**Author:** Chengxuan Wang¹*" in T, "author block")'
    elif 'Corresponding author:** Weihua Yang' in ln and 'need(' in ln:
        ln = 'need("**\\\\*Corresponding author:** Chengxuan Wang" in T, "corresponding author Chengxuan Wang")'
    new_lines.append(ln)
cn7 = "\n".join(new_lines) + ("\n" if cn6.endswith("\n") else "")
check("Weihua" not in cn7, "check_numbers_en_v7 no Weihua")
check('"**Author:** Chengxuan Wang¹*"' in cn7, "check_numbers_en_v7 author block assertion updated")
check('"**\\\\*Corresponding author:** Chengxuan Wang"' in cn7, "check_numbers_en_v7 corresponding assertion updated")
cn7_path = os.path.join(S3, "check_numbers_en_v7.py")
io.open(cn7_path, "w", encoding="utf-8", newline="\n").write(cn7)

# ================================================================== summary
payload = {
    "outputs": {
        "manuscript_v7": os.path.basename(ms7_path),
        "strobe_v7": os.path.basename(st7_path),
        "verify_strobe_v7": os.path.basename(vs7_path),
        "check_numbers_en_v7": os.path.basename(cn7_path),
    },
    "manuscript_v7": {
        "lines": n_lines,
        "characters_lf": chars,
        "bytes_lf": bytes_lf,
        "sha256": sha7,
        "abstract_words": aw,
        "abstract_tokens": abs_tokens,
        "changed_lines": changed,
    },
    "checks": len(checks),
    "failed": len(fails),
    "fails": fails,
    "verdict": "PASS" if not fails else "FAIL",
}
out_json = os.path.join(HERE, "build_en_v7_authorship_check.json")
json.dump(payload, io.open(out_json, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"checks: {len(checks)}, failed: {len(fails)}")
for f in fails[:60]:
    print("FAIL:", f)
print(f"manuscript v7: {n_lines} lines, {chars} chars, {bytes_lf} bytes (LF), sha256={sha7}")
print(f"abstract: {aw} words, {abs_tokens} tokens; changed lines: {changed}")
sys.exit(0 if not fails else 1)
