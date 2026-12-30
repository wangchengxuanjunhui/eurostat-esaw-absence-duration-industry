# -*- coding: utf-8 -*-
"""Anchor, count and coverage verification for STROBE_checklist_v7.md against Manuscript_en_v7_InjuryEpidemiology.md.

Read-only with respect to the manuscript. Writes verify_strobe_v7.json next to this script.
Exit code 0 only if every check passes.
"""
import io
import json
import os
import re
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
MS = os.path.join(BASE, "Manuscript_en_v7_InjuryEpidemiology.md")
ST = os.path.join(BASE, "STROBE_checklist_v7.md")
OUT = os.path.join(BASE, "verify_strobe_v7.json")

fails = []
checks = 0


def check(cond, msg):
    global checks
    checks += 1
    if not cond:
        fails.append(msg)


ms_text = io.open(MS, encoding="utf-8").read()
ms = ms_text.splitlines()
st_text = io.open(ST, encoding="utf-8").read()

# ---------------------------------------------------------------- manuscript stats
check(len(ms) == 518, f"manuscript line count {len(ms)} != 518")
check(len(ms_text) == 98655, f"manuscript char count {len(ms_text)} != 98655")
check(len(ms_text.encode("utf-8")) == 99391, f"manuscript byte count {len(ms_text.encode('utf-8'))} != 99391")

anchors = {
    1: '# The long-term absence component',
    5: '**Author:** Chengxuan Wang',
    9: '**\\*Corresponding author:** Chengxuan Wang',
    11: '0009-0002-9609-2968',
    17: '## Abstract',
    19: '**Background:**',
    21: '**Methods:**',
    23: '**Results:**',
    25: '**Conclusions:**',
    27: '**Keywords:**',
    31: '## Background',
    43: 'The present study describes',
    45: 'A data check before analysis',
    49: '## Methods',
    51: '### Data source and indicators',
    53: 'The analysis used published aggregate statistics',
    57: 'the long-term absence share was',
    61: '$$',
    63: 'The coverage ratio was cov = sum7 / D_GE4',
    65: '### Sample construction and definitions',
    67: 'at least 0.90',
    69: 'In 2024 all 21 one-digit sections were reportable',
    71: 'For the sector-level 2014 to 2024 change',
    73: '### Analysis plan and outcomes',
    75: 'The primary outcomes were',
    77: 'Secondary and exploratory outcomes were',
    79: 'Supplementary Table S4',
    81: '### Statistical analysis',
    83: 'Python 3.14.7',
    85: '### Partial identification bounds for unspecified duration',
    89: '$$',
    90: 'lower bound',
    96: '### Estimation of days lost from duration bands',
    98: 'One month was taken as 30 days',
    100: '### External benchmark and independent validation',
    102: 'EU27_2020',
    104: 'NSO) of Malta',
    106: '### Sensitivity and robustness analyses',
    108: 'Nine groups of sensitivity analyses',
    110: '### Study size, bias and missing data',
    112: 'no a priori sample size',
    114: 'STROBE',
    118: '## Results',
    120: '### Sample coverage, reporting completeness and flags',
    122: '31 countries had data',
    124: '5,165',
    126: '0.6793',
    128: '### National long-term absence share in 2014 and 2024',
    130: 'Supplementary Table S1',
    132: 'Supplementary Table S3',
    134: '### Changes between 2014 and 2024',
    136: 'Supplementary Table S2',
    138: '### Sector-level composition in 2024 and 2014',
    140: '59.30%',
    142: 'rest-of-industry contrast',
    144: '0.9961',
    146: '51.80%',
    148: '336 pairs',
    150: '### Estimated days lost per 100 recorded accidents',
    152: '2,733.26',
    154: '5,225.96',
    156: '0.9932',
    158: '### Sensitivity and robustness analyses',
    160: '44.33%',
    162: '40.05%',
    164: '39.97%',
    166: '0.5762',
    168: '### External benchmark and independent validation',
    170: '8,136',
    172: '27.30%',
    174: '### Exploratory two-digit NACE results and sector-level changes',
    176: '65 of 90',
    178: '19 sections were reportable',
    182: '## Discussion',
    184: '### Principal findings',
    186: '47.61%',
    188: '### Comparison with the literature',
    190: 'sector gradient',
    192: '0.8361',
    194: '### Measurement and reporting implications',
    196: 'CZ',
    198: 'burden conversion',
    200: 'trend claim',
    202: '### Implications for injury surveillance and prevention',
    204: 'transferable',
    206: '### Limitations',
    208: 'ecological analysis',
    210: '## Conclusions',
    212: '47.61%',
    216: '## Declarations',
    218: '### Ethics approval and consent to participate',
    220: 'Not applicable',
    222: '### Consent for publication',
    224: 'Not applicable',
    226: '### Availability of data and materials',
    228: 'github.com',
    230: '### Competing interests',
    232: 'no competing interests',
    234: '### Funding',
    236: 'no specific grant',
    238: "### Authors' contributions",
    240: 'Chengxuan Wang',
    242: '### Acknowledgements',
    244: 'None.',
    246: "### Authors' information",
    248: 'Not applicable',
    250: '### Abbreviations',
    252: 'STROBE',
    254: '### Use of AI-assisted technologies',
    256: 'AI-based assistant',
    260: '## References',
    262: 'Takala',
    270: 'Purola',
    271: 'Lundstrom',
    272: 'Thern',
    282: 'Al-Hajj',
    283: 'von Elm',
    287: '## Tables',
    289: '### Table 1.',
    326: '### Table 2.',
    355: '### Table 3.',
    390: '### Table 4.',
    418: '### Table 5.',
    445: '### Table 6.',
    495: '### Supplementary tables',
    497: 'Supplementary Table S1',
    504: 'Supplementary Table S8',
    508: '## Figure legends',
    510: '**Figure 1.**',
    512: '**Figure 2.**',
    514: '**Figure 3.**',
    516: '**Figure 4.**',
    518: '**Figure 5.**',
}
for n, key in anchors.items():
    check(key in ms[n - 1], f"anchor missing at L{n}: {key}")

# ---------------------------------------------------------------- references and counts
refs = [ln for ln in ms[261:283] if re.match(r"^\d+\. ", ln)]
check(len(refs) == 22, f"reference lines {len(refs)} != 22")
check("von Elm" in refs[-1], "STROBE reference (von Elm) not last reference")
self_cites = sum(1 for r in refs if "Inj Epidemiol" in r)
check(self_cites == 4, f"Injury Epidemiology self-citations {self_cites} != 4")
check("Purola" in refs[8] and "Lundstrom" in refs[9] and "Thern" in refs[10] and "Al-Hajj" in refs[20],
      "four Injury Epidemiology references are not at expected positions 9, 10, 11 and 21")

abstract = ms_text.split("## Abstract")[1].split("**Keywords:**")[0]
abs_clean = re.sub(r"\*\*(Background|Methods|Results|Conclusions):\*\*", "", abstract)
aw = len(abs_clean.split())
check(aw == 345, f"abstract text words {aw} != 345")
abs_tokens = aw + sum(abstract.count(x) for x in ["**Background:**", "**Methods:**", "**Results:**", "**Conclusions:**"])
check(abs_tokens == 349, f"abstract tokens including labels {abs_tokens} != 349")
kw = ms_text.split("**Keywords:**")[1].split("\n")[0]
nk = len([k for k in kw.split(";") if k.strip()])
check(nk == 6, f"keywords {nk} != 6")
nt = len(re.findall(r"^### Table ", ms_text, flags=re.M))
check(nt == 6, f"main tables {nt} != 6")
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

status = {r[0]: r[3] for r in rows}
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

for r in rows:
    if r[0] == "6b":
        continue
    loc = r[2]
    check(("L" in loc or "§" in loc or "Declarations" in loc or "Title" in loc or "Abstract" in loc),
          f"row {r[0]} has no manuscript location: {loc}")

# every Lxxx anchor referenced in the checklist must exist and be non-empty
lrefs = sorted({int(m) for m in re.findall(r"\bL(\d{1,3})\b", st_text)})
check(len(lrefs) > 40, f"too few line anchors parsed: {len(lrefs)}")
for n in lrefs:
    check(1 <= n <= len(ms), f"line anchor L{n} outside manuscript (1..{len(ms)})")
    if 1 <= n <= len(ms):
        check(ms[n - 1].strip() != "", f"line anchor L{n} points to an empty line")

# ---------------------------------------------------------------- key numbers present in manuscript
tokens = ["40.36%", "47.61%", "+1.34", "p = 0.6496", "+0.50", "0.9961", "0.8361", "0.5762",
          "+11.18", "−7.14", "5,165", "1,903", "1,404", "9.33%", "7.02%", "0.6793", "0.9599",
          "44.08%", "41.92%", "59,872", "57,978", "59.30%", "38.53%", "78.72%", "0.77%",
          "23.80%", "76.01%", "42.64%", "41.86%", "2,733.26", "3,839.40", "2,919.52",
          "4,292.78", "85.05%", "86.65%", "27.30%", "27.55%", "8,136", "8,140",
          "2,733", "2,920", "4,293", "Supplementary Table S1", "Supplementary Table S3",
          "+0.50 percentage points (IQR −2.76 to 1.58", "+0.85 percentage points", "0.9820", "Supplementary Table S9",
          "Supplementary Table S4", "Supplementary Table S5", "Supplementary Table S7", "Supplementary Table S9",
          "extraterritorial organisations", "old-rule to unified-rule medians", "Among EU27 member states",
          "four countries (BE, EL, FR, NL) at thresholds 0.80 and 0.85", "2,669,432 + 111,536 = 2,780,968 against 2,780,969",
          "5, 10, 17, 26, 61, 137 and 183 days for the midpoint scheme",
          "on top of the 0.90 coverage rule", "S +1.96 and O +1.19", "docs/analysis_plan.md",
          "M1-3 and M3-6 take 32 and 92 days", "capping the unspecified-duration share at 10%, 20% or 25%",
          "available in the public repository (docs/analysis_plan.md)", "STROBE checklist (Additional file 1)"]
for tok in tokens:
    check(tok in ms_text, f"manuscript missing token cited in checklist: {tok}")

# ---------------------------------------------------------------- supplementary files present
for fn in ["STROBE_checklist_v7.md", "Manuscript_en_v7_InjuryEpidemiology.md",
           "upgrade_U1_partial_bounds.json", "upgrade_U2_burden_conversion.json",
           "upgrade_U3_external_benchmark.json", "upgrade_U4_robustness.json",
           "upgrade_U5_self_citations.json", "upgrade_U7_flag_rest_sensitivity.json",
           "STROBE_checklist_v7.md", "Manuscript_en_v7_InjuryEpidemiology.md"]:
    check(os.path.exists(os.path.join(BASE, fn)), f"stage3 file missing: {fn}")

# ---------------------------------------------------------------- verdict
payload = {
    "checks": checks,
    "failed": len(fails),
    "fails": fails[:60],
    "checklist_rows": len(rows),
    "reported": counts.get("Reported", 0),
    "partial": counts.get("Partial", 0),
    "pending": counts.get("Pending", 0),
    "na": counts.get("N/A", 0),
    "coverage_non_na_pct": round(cov, 1),
    "coverage_all_pct": round(counts.get("Reported", 0) / 34 * 100, 1),
    "manuscript_lines": len(ms),
    "manuscript_chars": len(ms_text),
    "abstract_words": aw,
    "abstract_tokens_with_labels": abs_tokens,
    "keywords": nk,
    "tables": nt,
    "figures": nf,
    "references": len(refs),
    "injepi_self_citations": self_cites,
    "line_anchors_checked": len(lrefs),
    "verdict": "PASS" if not fails else "FAIL",
}
with io.open(OUT, "w", encoding="utf-8") as fh:
    json.dump(payload, fh, ensure_ascii=False, indent=1)

print(f"checks: {checks}, fails: {len(fails)}")
if fails:
    for f in fails[:40]:
        print("FAIL:", f)
    sys.exit(1)
print(f"checklist rows: {len(rows)} | Reported {counts.get('Reported', 0)} | N/A {counts.get('N/A', 0)} | "
      f"Reported coverage {cov:.1f}% (non-N/A) / {counts.get('Reported', 0) / 34 * 100:.1f}% (all)")
print("VERDICT PASS")
