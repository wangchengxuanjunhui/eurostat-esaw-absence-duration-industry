# -*- coding: utf-8 -*-
"""Independent number and structure verification for
Manuscript_en_v6_InjuryEpidemiology.md (R-01, Injury Epidemiology submission
manuscript v6, 2026-12-28). Exit 0 only if no failures.

Sources of truth:
  - 阶段2-Eurostat缺勤时长行业/results_stage2.json
  - 阶段2-Eurostat缺勤时长行业/results_v02_addendum.json
  - upgrade_U1_partial_bounds.json, upgrade_U2_burden_conversion.json,
    upgrade_U3_external_benchmark.json, upgrade_U4_robustness.json
  - 阶段1-Eurostat缺勤时长行业/_cache/hsw_n2_04_NR_all_2014.json / _2024.json
    (raw residual-row counts, flag cells, D_GE4 identity, midpoint day-share change)
"""
import json
import os
import re
import statistics as st
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

BASE = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线"
S1 = os.path.join(BASE, "阶段1-Eurostat缺勤时长行业", "_cache")
S2 = os.path.join(BASE, "阶段2-Eurostat缺勤时长行业")
S3 = os.path.join(BASE, "阶段3-Eurostat缺勤时长行业")
MS = os.path.join(S3, "Manuscript_en_v6_InjuryEpidemiology.md")

T = open(MS, encoding="utf-8").read()
R = json.load(open(os.path.join(S2, "results_stage2.json"), encoding="utf-8"))
A = json.load(open(os.path.join(S2, "results_v02_addendum.json"), encoding="utf-8"))
U1 = json.load(open(os.path.join(S3, "upgrade_U1_partial_bounds.json"), encoding="utf-8"))
U2 = json.load(open(os.path.join(S3, "upgrade_U2_burden_conversion.json"), encoding="utf-8"))
U3 = json.load(open(os.path.join(S3, "upgrade_U3_external_benchmark.json"), encoding="utf-8"))
U4 = json.load(open(os.path.join(S3, "upgrade_U4_robustness.json"), encoding="utf-8"))
U5 = json.load(open(os.path.join(S3, "upgrade_U5_self_citations.json"), encoding="utf-8"))
U7 = json.load(open(os.path.join(S3, "upgrade_U7_flag_rest_sensitivity.json"), encoding="utf-8"))

FAILS = []
NCHECK = [0]


def need(cond, msg):
    NCHECK[0] += 1
    if not cond:
        FAILS.append(msg)


MINUS = "\u2212"
EN = "\u2013"


def n2(x):
    return f"{x:.2f}".replace("-", MINUS)


def sp(x):
    return f"{x:+.2f}".replace("-", MINUS)


def pct(x):
    return f"{x * 100:.2f}".replace("-", MINUS)


def pctp(x):
    return f"{x * 100:.2f}%".replace("-", MINUS)


def th(x, d=2):
    return f"{x:,.{d}f}".replace("-", MINUS)


def fw(x):
    return "0" if x == 0 else f"{x * 100:.2f}".replace("-", MINUS)


def ci_pp(a, dash=True):
    lo, hi = a[0], a[1]
    if lo < 0 or hi < 0:
        return f"{n2(lo)} to {n2(hi)}"
    return f"{n2(lo)}{EN}{n2(hi)}"


def ci_pct(a):
    return f"{pct(a[0])}{EN}{pct(a[1])}"


def q4(q):
    return "—" if q is None else f"{q:.4f}"


SEC = list("ABCDEFGHIJKLMNOPQRSTU")
SN = {
    "A": "A Agriculture, forestry and fishing",
    "B": "B Mining and quarrying",
    "C": "C Manufacturing",
    "D": "D Electricity, gas, steam and air conditioning",
    "E": "E Water supply, sewerage, waste management",
    "F": "F Construction",
    "G": "G Wholesale and retail trade",
    "H": "H Transportation and storage",
    "I": "I Accommodation and food service",
    "J": "J Information and communication",
    "K": "K Financial and insurance activities",
    "L": "L Real estate activities",
    "M": "M Professional, scientific and technical",
    "N": "N Administrative and support services",
    "O": "O Public administration and defence",
    "P": "P Education",
    "Q": "Q Human health and social work",
    "R": "R Arts, entertainment and recreation",
    "S": "S Other service activities",
    "T": "T Households as employers",
    "U": "U Extraterritorial organisations",
}

# ------------------------------------------------------------------ raw JSON helpers
BANDS7 = ["D4-6", "D7-13", "D14-20", "D21-M1", "M1-3", "M3-6", "D_GE183_PI"]
MID_DAYS = [5, 10, 17, 26, 61, 137, 183]


def unpack(d):
    ids = d["id"]
    sizes = d["size"]
    strides = {}
    s = 1
    for dim in reversed(ids):
        strides[dim] = s
        s *= sizes[ids.index(dim)]
    cats = {}
    for dim in ids:
        c = d["dimension"][dim]["category"]
        idx = c.get("index", {})
        if isinstance(idx, list):
            idx = {k: i for i, k in enumerate(idx)}
        cats[dim] = idx
    rev = {dim: {i: n for n, i in cats[dim].items()} for dim in ids}
    V = {}
    for k, v in d.get("value", {}).items():
        pos = int(k)
        rec = tuple(rev[dim][(pos // strides[dim]) % sizes[ids.index(dim)]] for dim in ids)
        V[rec] = float(v)
    return V


RAW = {}
STATUS = {}
for y in (2014, 2024):
    d = json.load(open(os.path.join(S1, f"hsw_n2_04_NR_all_{y}.json"), encoding="utf-8"))
    RAW[y] = unpack(d)
    STATUS[y] = d.get("status", {})

# ================================================================== STRUCTURE
# title / authors / declarations
need(T.splitlines()[0].startswith("# The long-term absence component"), "title line")
need("**Authors:** Chengxuan Wang¹, Weihua Yang¹*" in T, "author block")
need("**\\*Corresponding author:** Weihua Yang" in T, "corresponding author Weihua Yang")
need("Email: 16263597@cumt.edu.cn" in T, "corresponding email")
need("ORCID:** Chengxuan Wang: 0009-0002-9609-2968" in T, "ORCID")
for h in ["### Ethics approval and consent to participate", "### Consent for publication",
          "### Availability of data and materials", "### Competing interests",
          "### Funding", "### Authors' contributions", "### Acknowledgements",
          "### Authors' information", "### Abbreviations", "### Use of AI-assisted technologies"]:
    need(h in T, "declaration heading missing: " + h)

# abstract
m = re.search(r"## Abstract\n\n(.+?)\n\n\*\*Keywords:\*\*", T, re.S)
need(bool(m), "abstract block missing")
abstract = m.group(1) if m else ""
abs_clean = re.sub(r"\*\*(Background|Methods|Results|Conclusions):\*\*", "", abstract)
abs_words = len(abs_clean.split())
abs_tokens = len(abstract.split())
for lab in ["**Background:**", "**Methods:**", "**Results:**", "**Conclusions:**"]:
    need(lab in abstract, "abstract label missing: " + lab)
need("**Purpose:**" not in T, "old Purpose label present")
need(abs_words <= 350, f"abstract words {abs_words} > 350")
pos_order = [abstract.find(x) for x in ["**Background:**", "**Methods:**", "**Results:**", "**Conclusions:**"]]
need(pos_order == sorted(pos_order), "abstract label order")

# keywords
mk = re.search(r"\*\*Keywords:\*\* (.+)", T)
kw = [k.strip() for k in mk.group(1).split(";")] if mk else []
need(kw == ["Occupational accidents", "Days lost", "Long-term absence", "Industry", "Eurostat", "Europe"],
     "keywords mismatch: " + str(kw))

# tables, figures, supplementary
need(len(re.findall(r"^### Table \d+\.", T, re.M)) == 6, "6 main tables")
need(len(re.findall(r"^\*\*Figure \d+\.", T, re.M)) == 5, "5 figure legends")
for i in range(1, 7):
    need(f"### Table {i}." in T, f"Table {i} heading")
for i in range(1, 6):
    need(f"**Figure {i}.**" in T, f"Figure {i} legend")

body_end = T.find("## Tables")
body = T[:body_end]
refs_start = T.find("## References")
refs_end = T.find("## Tables")
refs_block = T[refs_start:refs_end]
main_body = T[:refs_start]

for i in range(1, 7):
    need(f"Table {i}" in main_body, f"Table {i} not cited in body")
for i in range(1, 6):
    need(f"Figure {i}" in main_body, f"Figure {i} not cited in body")
for i in range(1, 10):
    need(f"Supplementary Table S{i}" in T, f"Supplementary Table S{i} not cited in manuscript")

# references
ref_lines = [ln.strip() for ln in refs_block.splitlines() if re.match(r"^\d+\. ", ln.strip())]
need(len(ref_lines) == 22, f"reference count {len(ref_lines)} != 22")
need([int(ln.split(".")[0]) for ln in ref_lines] == list(range(1, 23)), "reference numbering 1-22")
for ln in ref_lines:
    need("doi:" in ln, "reference missing doi: " + ln[:60])
need(sum(1 for ln in ref_lines if "Inj Epidemiol." in ln) == 4, "4 Injury Epidemiology self-citations")
need("STROBE" in refs_block and "von Elm" in refs_block, "STROBE reference 22")
need("STROBE" in main_body and "[22]" in main_body, "STROBE cited in body")
need("STROBE statement for observational cross-sectional studies [22]" in T, "STROBE sentence")

# ================================================================== V2 REVISION (Gate B v1 P1/P2)
need(len(T.splitlines()) == 518, "v2 manuscript line count")
need("# The long-term absence component of non-fatal occupational injury burden across 21 economic sectors in 31 European countries in 2014 and 30 in 2024: a descriptive ecological analysis" in T, "P1-1 title 31/30 countries")
need("**Version:**" not in T and "Internal working version" not in T, "P1-3 internal notes removed")
need("lie between" not in T, "P1-2 lie-between wording removed")
need("the two schemes provide a deterministic sensitivity range rather than strict bounds on unobserved individual durations" in T, "P1-2 methods sensitivity range")
need("the midpoint scheme is a prespecified approximation to the arithmetic midpoints of 25.5, 60.5 and 135.5 days (sensitivity reported in Results and Table 3)" in T, "P1-2 methods midpoint label")
need("the two schemes define a sensitivity range rather than strict bounds on the true total" in T, "P1-2 Table 3 note")
need("Table 3 translates the band counts into estimated days lost in calendar days." in T, "P2-4 calendar days")
need("The rest-of-industry sector gradient was broadly similar (Spearman 0.84) without a statistically supported national change." in T, "P2-6 abstract gradient basis")
need("Long-term absence shares showed a broadly similar sector gradient without a statistically supported national change." not in T, "old abstract gradient wording removed")
need("and that the sector ordering of the rest-of-industry contrast was broadly similar between the two years (Spearman 0.8361)." in T, "P2-6 discussion gradient basis")
need("and that the broad sector pattern was broadly similar between the two years." not in T, "old discussion gradient wording removed")
need("Rest-of-industry contrasts within a country-year share the same remaining 20 sections and are therefore not independent across sections; the BH q values are an approximate multiplicity control under this dependence and are interpreted as exploratory." in T, "P2-1 BH dependence")
need("The years 2014 and 2024 were analysed because 2024 was the latest year available at retrieval and 2014 provided a ten-year-earlier comparison." in T, "P2-2 year rationale")
need("In the 2014 EU27_2020 row, the seven-band sum plus the NSP residual exceeds D_GE4 by 1 count (2,059,348 + 972,301 = 3,031,649 against 3,031,648), a rounding-order difference; in the 2024 EU27_2020 row, the seven-band sum plus the UNK residual is 1 count below D_GE4 (2,669,432 + 111,536 = 2,780,968 against 2,780,969), also a rounding-order difference." in T, "P2-3/P2-a rounding notes")
need("The ESAW methodology [2] documents that this residual category cannot be split into long and short duration bands; the 0.90 threshold itself is an analysis-plan choice rather than a value prescribed by that source." in T, "P2-C ESAW attribution wording")
need("as reflected in the ESAW methodology" not in T, "P2-C old ESAW attribution removed")
need("Supplementary Table S8. STROBE checklist (Additional file 1); Supplementary Table S9. 2014 rest-of-industry contrast excluding the 2014 break-flagged countries (BE, FR, NL), with bootstrap 95% CIs and BH q." in T, "v6 S8/S9 label")


# ================================================================== V3 REVISION (Gate B v2 P1/P2)
need("three to four countries" not in T, "P2-5 old threshold count removed")
need("removes two to three countries" in T, "P2-5 threshold count two to three")
need("The earlier sample rule, shown only as a comparison in Supplementary Table S5, required section coverage of at least 0.90 in both years but did not require country TOTAL coverage of at least 0.90." in T, "P2-5 earlier sample rule defined")
need("The primary change specification, as designated in the dated analysis plan, excluded the 2014 break-flagged countries within the unified sample; because the plan's outcome section also described the common-country comparison before the flag-excluded repeat, the labels are stated explicitly here: the flag-excluded estimate is the main specification and the 15-country estimate including the flagged countries is a sensitivity analysis." in T, "P1-B methods labels")
need("P3, the 2014 to 2024 within-country paired change in share21, with the main specification excluding the three 2014 break-flagged countries (n = 12) and the 15-country estimate including them reported as a sensitivity analysis;" in T, "P1-B P3")
need("The primary paired change excluding three 2014 break-flagged countries (n = 12) was +0.50 points (95% CI −2.80 to 1.58) and the sensitivity 15-country change was +1.34 points (95% CI −2.43 to 3.33)." in T, "P1-B abstract paired change")
need("Under the main specification, which excluded the three 2014 break-flagged countries (BE, FR, NL; n = 12), the median change in share21 was +0.50 percentage points (IQR −2.76 to 1.58; bootstrap 95% CI −2.80 to 1.58); 6 countries increased and 6 decreased (Wilcoxon p = 0.4802), with a range from −7.45 points in PL to +6.24 points in ES. In the sensitivity analysis retaining all 15 common countries, the median change was +1.34 points (IQR −2.57 to 2.81; CI −2.43 to 3.33); 9 countries increased and 6 decreased (Wilcoxon p = 0.6496), with a range from −7.45 points in PL to +7.46 points in BE." in T, "P1-B results paired change")
need("Under the main specification excluding the three 2014 break-flagged countries, the paired national change was +0.50 percentage points (6 up, 6 down) and was not statistically supported (p = 0.4802); the sensitivity estimate retaining all 15 common countries was +1.34 points (p = 0.6496)." in T, "P1-B discussion principal findings")
need("Under the main specification excluding BE, FR and NL, which carried 2014 break-in-series flags and are three of the 15 common countries, the median change was +0.50 percentage points with 6 increases and 6 decreases and a bootstrap CI from −2.80 to 1.58; all tests were non-significant. The sensitivity estimate retaining all 15 common countries was +1.34 points (CI −2.43 to 3.33; 9 increases, 6 decreases)." in T, "P1-B discussion temporal")
need("the paired change sample includes 15 common countries (12 in the main specification after excluding flagged countries), with 13 to 15 countries per section under the unified rule." in T, "P1-B limitations labels")
need("Between 2014 and 2024 there was no statistically supported national change under the main specification excluding the 2014 break-flagged countries, and under a unified sample rule no sector change passed multiplicity adjustment." in T, "P1-B conclusions labels")
need("In Panel C the main specification excludes the three 2014 break-flagged countries (n = 12), as designated in the dated analysis plan; the 15-country estimate including them is a sensitivity analysis." in T, "P1-B Table 2 note")
need("| Excluding 2014 break-flagged (BE, FR, NL) — main specification | 12 | +0.50 | −2.76 | 1.58 | −2.80 to 1.58 | 6/6/0 | 0.4802 | −7.45 (PL) | +6.24 (ES) |" in T, "P1-B Table 2 main row")
need("| All common countries — sensitivity | 15 | +1.34 | −2.57 | 2.81 | −2.43 to 3.33 | 9/6/0 | 0.6496 | −7.45 (PL) | +7.46 (BE) |" in T, "P1-B Table 2 sensitivity row")
need("| All-common change (sensitivity) n; median (pp) | Unflagged change (main) n; median (pp) |" in T, "P1-B Table 6 header")
need("The all-common (sensitivity) median national change was +1.21, +1.38, +1.34 and +1.28 points under the four thresholds, and the unflagged (main specification) median change was −1.66, +0.50, +0.50 and −0.22 points." in T, "P1-B thresholds text")
need("In the days-lost conversion for the 15 common countries (sensitivity sample), the median change in the long-term share of estimated days was" in T, "P1-B days-lost sample label")
# P1-A U7 anchors
need(U7["assertions"]["failed"] == 0, "U7 assertions failed")
need(len(U7["assertions"]["fails"]) == 0 if "fails" in U7["assertions"] else True, "U7 fails list empty")
s7 = U7["summary"]
need(s7["n_reportable_primary"] == 20 and s7["n_reportable_sensitivity"] == 20, "U7 reportable 20/20")
need(round(s7["median_of_section_medians_primary"], 2) == 0.94, "U7 median primary 0.94")
need(round(s7["median_of_section_medians_sensitivity"], 2) == 0.85, "U7 median sensitivity 0.85")
need(s7["spearman_section_medians"] == 0.982, "U7 Spearman 0.9820")
need(s7["bh_lt_05_sensitivity"] == ["A", "B", "F", "G", "I", "N", "R"], "U7 BH < 0.05 list")
need(s7["sign_flip_sections"] == ["J", "P"], "U7 sign flips J P")
u7sentence = "For the 2014 rest-of-industry contrast, excluding the same three countries left all 20 reportable sections reportable (n = 10 to 15); the median of the 20 section medians changed from +0.94 to +0.85 percentage points with a rank correlation of 0.9820, the bootstrap 95% CI excluded zero for A, B, F, H and R (positive) and C, G, I and N (negative), and the BH q was below 0.05 for seven sections: A (0.0098), B (0.0149), F (0.0098), G (0.0356), I (0.0098), N (0.0209) and R (0.0306). Section H rose from 0.0329 to 0.0549 and section R fell from 0.0542 to 0.0306, the median sign changed only in J (+0.35 to −0.06) and P (−0.11 to +1.33), and the largest absolute median shift was in U (+2.96 points, n = 10) (Supplementary Table S9)."
need(u7sentence in T, "P1-A results sentence")
need("Supplementary Table S9. 2014 rest-of-industry contrast excluding the 2014 break-flagged countries (BE, FR, NL), with bootstrap 95% CIs and BH q." in T, "P1-A S9 list title")
# P2 fixes
need("The NSO Malta release tabulates non-fatal accidents in bands that also include a ≤3-day band; in this comparison the denominator is the sum of the bands of 4 days or more (4–6, 7–13, 14–20 and ≥21 days), excluding the ≤3-day band to match the ESAW D_GE4 concept; the release covers a half-year window for 2024, and no formal equivalence test was performed." in T, "P2-3 NSO Malta denominator wording")
need("3. Eurostat. Accidents at work by days lost and NACE Rev. 2 activity (hsw_n2_04). Dataset. 2022. doi:10.2908/HSW_N2_04. Updated 25 September 2026; accessed 25 December 2026." in T, "P2-4 reference 3 update and access date")
need("Excluding the extreme countries LV and BG in 2014 (n = 16) and BG in 2024 (n = 17; LV was not in the 2024 main sample) gave medians of 40.36% in 2014 and 46.99% in 2024, so the national medians did not depend on these values;" in T, "P2-6 results 1 extreme wording")
need("Excluding the extreme countries LV and BG in 2014 (n = 16) and BG in 2024 (n = 17; LV was not in the 2024 main sample) changed the national medians to 40.36% in 2014 and 46.99% in 2024" in T, "P2-6 results 2 extreme wording")
need("The broad sector gradient wording therefore refers to the rest-of-industry contrast ranking (Spearman 0.8361), not to the share21 median ranking (Spearman 0.6180)." in T, "P2-6 discussion clarification")
need("| Extreme countries (exclude LV and BG in 2014; BG in 2024) |" in T, "P2-6 Table 6 extreme label")


# ================================================================== V4 REVISION (Gate B v3 P1/P2)
# P1-C: distinguish flag-exclusion comparison from old-rule-to-unified-rule comparison
need("Under the earlier sample rule that did not require country TOTAL coverage, excluding the 2014 flags flipped the median sign in five sections (A, D, E, J and P); these old-rule estimates are shown in Supplementary Table S5. A separate comparison, replacing the earlier sample rule with the unified rule, flipped the median sign in E, J and P (old-rule to unified-rule medians +0.08 to −0.53, +0.39 to −2.87 and +0.33 to −0.48 percentage points); the two comparisons therefore refer to different reference samples." in T, "P1-C results comparison wording")
need("Relative to the earlier sample rule, this change of sample rule flipped the median sign in three sections (E, J and P; old-rule to unified-rule medians +0.08 to −0.53, +0.39 to −2.87 and +0.33 to −0.48 percentage points); this old-rule-to-unified-rule comparison is separate from the flag-exclusion comparison within the unified sample, in which the median sign flipped only in A and H." in T, "P1-C discussion comparison wording")
need("sign flips occurred in five sections" not in T, "P1-C old ambiguous wording removed")
need("the median change changed sign in three sections near zero" not in T, "P1-C old near-zero wording removed")
# P1-D: unify sum7 = 0 enumeration and EU27 context notes
need("Germany, Croatia and Norway in 2014 and Norway in 2024 (sum7 = 0, fully unspecified residual)." in T, "P1-D methods enumeration")
need("maximum 100.00% in DE, HR and NO" in T, "P1-D results max 100% 2014")
need("and 100.00% in DE, HR and NO in 2014 and in NO in 2024." in T, "P1-D results 100% examples")
need("Among EU27 member states, in 2014 the TOTAL rows for DE and HR had zero counts in all seven duration bands" in T, "P1-D results EU27 context")
need("Among EU27 member states, in 2014 DE and HR had zero counts in all seven bands and D_GE4 entirely in NSP, and BE, EL, FR and NL carried break-in-series flags." in T, "P1-D EU27 context")
need(T.count("Among EU27 member states, in 2014 DE and HR had zero counts in all seven bands") == 2, "P1-D EU27 context appears in L170 and L493 twice")
need("and DE, HR and NO in 2014 and NO in 2024 had sum7 = 0 (fully unspecified residual) with bounds of 0 to 1." in T, "P1-D results sum7 zero enumeration")
need("DE, HR and NO in 2014 and NO in 2024 would enter as zero shares." in T, "P1-D discussion sum7 zero enumeration")
need("DE in 2014 and NO in both years had sum7 = 0" not in T, "P1-D old sum7 wording removed")
need("Germany in 2014 and Norway in 2024" not in T, "P1-D old methods enumeration removed")
# P2 DeepSeek P2-1: flagged countries in unified change sample
need("BE, FR, NL within the 2014 main sample, including the 2014 rest-of-industry contrast; BE, FR, NL within the unified change sample" in T, "P2-1 unified change flagged list")
need("BE, EL, FR, NL, NO within the unified change sample" not in T, "P2-1 old unified change list removed")
u4sc = U4["threshold_sensitivity"]["090"]["change_national"]["countries"]
need(set(["BE", "FR", "NL"]).issubset(set(u4sc)) and "EL" not in u4sc and "NO" not in u4sc, "P2-1 U4 unified change flagged verification")
# P2 DeepSeek P2-2: preset scheme values stated explicitly
need("The preset values were fixed in advance: 4, 7, 14, 21, 32, 92 and 183 days for the lower-bound scheme and 5, 10, 17, 26, 61, 137 and 183 days for the midpoint scheme, for D4-6, D7-13, D14-20, D21-M1, M1-3, M3-6 and D_GE183_PI." in T, "P2-2 preset scheme values")
need("One month was taken as 30 days for the band labels" in T, "P2-2 30-day label wording")
# P2 Kimi P2-a: symmetric 2024 EU27 rounding note
E24 = U3["eu27_aggregate"]["2024"]
need(E24["sum7"] + E24["residual_n"] == E24["dge4"] - 1, "P2-a 2024 EU27 identity diff -1")
need("in the 2024 EU27_2020 row, the seven-band sum plus the UNK residual is 1 count below D_GE4 (2,669,432 + 111,536 = 2,780,968 against 2,780,969), also a rounding-order difference." in T, "P2-a 2024 rounding note")
# P2 Kimi P2-b: sample country set difference
main14 = set(U4["primary_anchors"]["national_main"]["2014"]["countries"])
main24 = set(U4["primary_anchors"]["national_main"]["2024"]["countries"])
need(sorted(main24 - main14) == ["DE", "HR", "RO"], "P2-b 2024-only main countries")
need(sorted(main14 - main24) == ["HU", "LV", "UK"], "P2-b 2014-only main countries")
need("The country sets differed between years: DE, HR and RO were in the 2024 main sample but below 0.90 in 2014, whereas HU, LV and the United Kingdom were in the 2014 main sample but not in 2024 (the United Kingdom had no 2024 data)." in T, "P2-b country set sentence")
# P2 Qwen P2-1: Panel A unflagged change note
for thr, flagged in [("080", ["BE", "EL", "FR", "NL"]), ("085", ["BE", "EL", "FR", "NL"]),
                     ("090", ["BE", "FR", "NL"]), ("095", ["BE", "FR", "NL"])]:
    chg = U4["threshold_sensitivity"][thr]["change_national"]
    need(chg["n"] - chg["unflagged_n"] == len(flagged), f"P2-1 threshold {thr} unflagged difference")
    need(set(flagged).issubset(set(chg["countries"])), f"P2-1 threshold {thr} flagged in common sample")
need("In Panel A, the Unflagged change (main) column excludes the 2014 break-flagged countries present in each threshold sample: four countries (BE, EL, FR, NL) at thresholds 0.80 and 0.85, and three countries (BE, FR, NL) at thresholds 0.90 and 0.95." in T, "P2-1 Panel A note")
# P2 Qwen P2-5: unify NACE label
need("international organisations" not in T, "P2-5 international organisations removed")
need("extraterritorial organisations 42.50%" in T, "P2-5 abstract label")
need("extraterritorial organisations (42.50%)" in T, "P2-5 conclusions label")
need("Supplementary Table S8. STROBE checklist (Additional file 1)" in T, "v6 STROBE label")


# ================================================================== V5 REVISION (Gate B v4 P1/P2)
# P1-A: unspecified-duration caps applied within the main sample on top of the 0.90 coverage rule
need("an additional check capping the unspecified-duration share at 10%, 20% or 25% within the main sample (on top of the 0.90 coverage rule);" in T, "P1-A methods cap wording")
need("in place of the coverage rule" not in T, "P1-A old in-place wording removed")
need("Capping the unspecified-duration share at 10%, 20% or 25% within the main sample (on top of the 0.90 coverage rule) did not change the sample (18 countries each year; 21 sections in 2024; Spearman 1.0000) because the main-sample unspecified share was at most 9.33% in 2014 and 7.02% in 2024." in T, "P1-A results cap wording")
need("The unspecified-duration thresholds of 10%, 20% and 25% did not change the sample" not in T, "P1-A old results wording removed")
need("| Unspecified-duration share cap 10%, 20%, 25% within the main sample (on top of the 0.90 coverage rule) | Sample unchanged (18 countries each year; 21 sections in 2024); median share21 40.36%/47.61%; Spearman 1.0000 |" in T, "P1-A Table 6 Panel B row")
need("| Unspecified-duration thresholds 10%, 20%, 25% |" not in T, "P1-A old Table 6 row removed")
need("In Panel B, the unspecified-duration share caps of 10%, 20% and 25% were applied within the main sample in addition to the 0.90 coverage rule, not in place of it; because the largest main-sample unspecified share was 9.33% in 2014 (LV) and 7.02% in 2024 (DK), no main-sample country-year was removed." in T, "P1-A Table 6 note")
# P2-A: Table 3 Panel C unit days
need("| Median change in days per 100 accidents, 15 common countries, days |" in T, "P2-A Table 3 Panel C days unit")
need("| Median change in days per 100 accidents, 15 common countries, pp |" not in T, "P2-A old pp unit removed")
# P2-B: lower-bound scheme is a prespecified mapping
need(T.count("The lower-bound scheme is a prespecified mapping rather than the lower endpoint of each band: for M1-3 and M3-6 it takes 32 and 92 days, above the 31-day and 91-day band lower edges.") == 1, "P2-B methods mapping sentence")
need(T.count("The lower-bound scheme is a prespecified mapping, not the lower endpoint of each band: M1-3 and M3-6 take 32 and 92 days rather than the 31-day and 91-day band lower edges.") == 1, "P2-B Table 3 note mapping sentence")
# P2-C: ESAW methodology attribution
need("The 0.90 threshold was a prespecified choice recorded in the analysis plan before analysis:" in T, "P2-C methods threshold wording")
need("The ESAW methodology [2] documents that this residual category cannot be split into long and short duration bands; the 0.90 threshold itself is an analysis-plan choice rather than a value prescribed by that source." in T, "P2-C ESAW sentence")
need("as reflected in the ESAW methodology" not in T, "P2-C old attribution removed")
# P2-D: Results positive and negative contrast lists
need("J +3.39 (CI 1.13 to 6.19; 14/3), E +2.40, S +1.96 and O +1.19." in T, "P2-D positive tail S/O")
need("and P −0.20 (9/9)." in T, "P2-D negative sentence ends at P")
need("P −0.20 (9/9) and O +1.19" not in T, "P2-D old misclassified O removed")
# verify positive/negative counts against addendum rest contrast
rc24 = A["rest_contrast"]["2024"]
pos24 = sorted(k for k, v in rc24.items() if k != "_summary" and v["rest"]["median"] > 0)
neg24 = sorted(k for k, v in rc24.items() if k != "_summary" and v["rest"]["median"] < 0)
need(pos24 == ["A", "B", "E", "F", "H", "J", "K", "L", "O", "R", "S", "T"], "P2-D 12 positive sections: " + ",".join(pos24))
need(neg24 == ["C", "D", "G", "I", "M", "N", "P", "Q", "U"], "P2-D 9 negative sections: " + ",".join(neg24))
need("S +1.96" in T and "O +1.19" in T, "P2-D S/O values in text")
# P2-E: Data availability analysis plan path
need("Derived data, analysis scripts, result files, supplementary tables and the dated analysis plan (docs/analysis_plan.md) are available in the public repository" in T, "P2-E analysis plan path")
# STROBE label v6
need("Supplementary Table S8. STROBE checklist (Additional file 1)" in T, "v6 STROBE label")
need("STROBE checklist for the v4 manuscript" not in T, "v4 STROBE label removed")
need("STROBE checklist for the v5 manuscript" not in T, "v5 STROBE label removed")
# ================================================================== V6 REVISION (hygiene review, wording only)
need("available in the public repository (docs/analysis_plan.md)" in T, "v6 analysis plan pointer")
need("provided as supplementary material" not in T, "v6 old plan wording removed")

# citations parse and first-appearance order
cited = set()
order_ok = True
seen = []
for mm in re.finditer(r"\[([0-9,\s\-]+)\]", main_body):
    content = mm.group(1)
    for part in content.split(","):
        part = part.strip()
        if not part:
            continue
        if "-" in part:
            ab = part.split("-")
            nums = range(int(ab[0]), int(ab[1]) + 1)
        else:
            nums = [int(part)]
        for n in nums:
            if n not in cited:
                seen.append(n)
            cited.add(n)
need(cited == set(range(1, 23)), "all 22 refs cited: missing " + str(sorted(set(range(1, 23)) - cited)))
need(seen == list(range(1, 23)), "first-appearance order: " + str(seen))

# writing hygiene
for bad in ["TODO", "FIXME", "TBD", "XXX", "待补", "占位"]:
    need(bad not in T, "placeholder marker: " + bad)

# ================================================================== TABLE 1
s2014 = R["national"]["2014"]
s2024 = R["national"]["2024"]
t1 = [
    f"| Countries with data | {s2014['n_countries']} | {s2024['n_countries']} |",
    f"| Main sample (coverage ≥ 0.90) | {s2014['n_eligible']} | {s2024['n_eligible']} |",
    f"| Below 0.90 | {len(s2014['low_lt_090'])} | {len(s2024['low_lt_090'])} |",
    f"| Eligible at 0.80 | {R['threshold_sensitivity']['080']['2014']['national']['n_eligible']} | {R['threshold_sensitivity']['080']['2024']['national']['n_eligible']} |",
    f"| Eligible at 0.85 | {R['threshold_sensitivity']['085']['2014']['national']['n_eligible']} | {R['threshold_sensitivity']['085']['2024']['national']['n_eligible']} |",
    f"| Eligible at 0.95 | {R['threshold_sensitivity']['095']['2014']['national']['n_eligible']} | {R['threshold_sensitivity']['095']['2024']['national']['n_eligible']} |",
    "| Reportable NACE one-digit sections (n ≥ 10) | 20 | 21 |",
    "| 2014 break-in-series flag (b) cells | 5,165 cells in BE, EL, FR, NL and NO | 0 |",
]
for row in t1:
    need(row in T, "Table 1 Panel A row missing: " + row)

need("| 2014 main sample (n = 18) | " + ", ".join(s2014["eligible"]) + " |" in T, "Table 1 Panel B 2014 main")
need("| 2014 below 0.90 (n = 13) | " + ", ".join(s2014["low_lt_090"]) + " |" in T, "Table 1 Panel B 2014 below")
need("| 2024 main sample (n = 18) | " + ", ".join(s2024["eligible"]) + " |" in T, "Table 1 Panel B 2024 main")
need("| 2024 below 0.90 (n = 12) | " + ", ".join(s2024["low_lt_090"]) + " |" in T, "Table 1 Panel B 2024 below")
common15 = [g for g in s2014["eligible"] if g in s2024["eligible"]]
need("| Common main sample in both years (n = 15) | " + ", ".join(common15) + " |" in T, "Table 1 Panel B common")
need("| 2014 break-flagged countries in the 2014 main sample | BE, FR, NL |" in T, "Table 1 Panel B flagged")

for yr, label in [("2014", "2014 main sample"), ("2014", "2014 all country-years"),
                  ("2024", "2024 main sample"), ("2024", "2024 all country-years")]:
    u = R["national"][yr]["unspecified"]
    if "main" in label:
        x = u["among_eligible"]
        row = (f"| {label} | {x['n']} | {pctp(x['median'])} | {pctp(x['q1'])} | {pctp(x['q3'])} | "
               f"{pctp(x['max'])} | {x['max_country'][0]} | {x['gt_10']} |")
        need(abs(x["max"] - x["max_country"][1]) < 1e-4, "unspecified max country val " + yr)
    else:
        x = u["among_all_countries"]
        row = (f"| {label} | {x['n']} | {pctp(x['median'])} | {pctp(x['q1'])} | {pctp(x['q3'])} | "
               f"{pctp(x['max'])} | {x['max_country'][0]} | — |")
    need(row in T, "Table 1 Panel C row missing: " + row)
need("| 2014 main sample | 18 | 0.00% | 0.00% | 1.30% | 9.33% | LV | 0 |" in T, "T1C 2014 main")
need("| 2024 main sample | 18 | 0.00% | 0.00% | 0.52% | 7.02% | DK | 0 |" in T, "T1C 2024 main")

# raw derived counts: residual rows, flag cells, identity
rescat = {2014: "NSP", 2024: "UNK"}
for y in (2014, 2024):
    nres = sum(1 for k, v in RAW[y].items() if k[2] == rescat[y] and v > 0)
    exp = 1903 if y == 2014 else 1404
    need(nres == exp, f"raw residual>0 rows {y}: {nres} != {exp}")
    # D_GE4 identity
    max_tot = 0.0
    max_sec = 0.0
    arg_sec = None
    geos = sorted({k[4] for k in RAW[y] if k[1] == "TOTAL" and k[2] == "D_GE4"})
    for g in geos:
        for n in ["TOTAL"] + SEC:
            dge4 = RAW[y].get(("A", n, "D_GE4", "NR", g, str(y)))
            if dge4 is None:
                continue
            s7 = sum(RAW[y].get(("A", n, b, "NR", g, str(y))) or 0.0 for b in BANDS7)
            rn = RAW[y].get(("A", n, rescat[y], "NR", g, str(y))) or 0.0
            diff = abs(dge4 - (s7 + rn))
            if n == "TOTAL":
                max_tot = max(max_tot, diff)
            else:
                if diff > max_sec:
                    max_sec = diff
                    arg_sec = (y, g, n)
    if y == 2014:
        need(max_tot == 2.0, f"max TOTAL identity diff {y}: {max_tot}")
        need(max_sec == 3.0 and arg_sec == (2014, "SE", "H"), f"sector identity max diff {arg_sec}")
    else:
        need(max_tot == 1.0, f"max TOTAL identity diff {y}: {max_tot}")
        need(max_sec == 2.0, f"sector identity max diff {y}: {max_sec}")
need("maximum absolute difference of 2 counts for country TOTAL rows and 3 counts for one sector row (Sweden 2014, section H)" in T,
     "identity text anchor")

# flag cells 2014
nb2014 = sum(1 for s in STATUS[2014].values() if "b" in str(s))
need(nb2014 == 5165, f"flag b cells 2014 {nb2014}")
need(len(STATUS[2024]) == 0, "no status 2024")
geos_b = set()
for k, s in STATUS[2014].items():
    if "b" in str(s):
        # geo is dimension index 4 in {'freq','nace_r2','severity','unit','geo','time'}
        pass
# recompute geos with b from unpacking status keys
d14 = json.load(open(os.path.join(S1, "hsw_n2_04_NR_all_2014.json"), encoding="utf-8"))
ids = d14["id"]
sizes = d14["size"]
strides = {}
s_ = 1
for dim in reversed(ids):
    strides[dim] = s_
    s_ *= sizes[ids.index(dim)]
cats = {}
for dim in ids:
    c = d14["dimension"][dim]["category"]
    ix = c.get("index", {})
    if isinstance(ix, list):
        ix = {k: i for i, k in enumerate(ix)}
    cats[dim] = ix
rev = {dim: {i: n for n, i in cats[dim].items()} for dim in ids}
for k, sv in d14.get("status", {}).items():
    if "b" in str(sv):
        pos = int(k)
        rec = tuple(rev[dim][(pos // strides[dim]) % sizes[ids.index(dim)]] for dim in ids)
        geos_b.add(rec[4])
need(sorted(geos_b) == ["BE", "EL", "FR", "NL", "NO"], f"flag geos {sorted(geos_b)}")
# DE and HR 2014 zero seven bands
for g in ("DE", "HR"):
    vals = [RAW[2014].get(("A", "TOTAL", b, "NR", g, "2014")) or 0.0 for b in BANDS7]
    need(sum(vals) == 0.0, f"{g} 2014 seven bands zero")
    need(RAW[2014][("A", "TOTAL", "D_GE4", "NR", g, "2014")] == RAW[2014][("A", "TOTAL", "NSP", "NR", g, "2014")],
         f"{g} 2014 D_GE4 entirely NSP")
# LV 2014 12 long among 1564
need(RAW[2014][("A", "TOTAL", "D4-6", "NR", "LV", "2014")] is not None, "LV 2014 present")
lv7 = sum(RAW[2014].get(("A", "TOTAL", b, "NR", "LV", "2014")) or 0.0 for b in BANDS7)
lvl = sum(RAW[2014].get(("A", "TOTAL", b, "NR", "LV", "2014")) or 0.0 for b in BANDS7[3:])
need((lv7, lvl) == (1564.0, 12.0), f"LV 2014 sum7/long4 {(lv7, lvl)}")
need(s2014["dge4_median"] == 59872.0 and s2024["dge4_median"] == 57978.0, "dge4 medians")

# ================================================================== TABLE 2
for yr in ("2014", "2024"):
    x = R["national"][yr]["share21"]
    row = (f"| {yr} main sample | {x['n']} | {pct(x['median'])} | {pct(x['q1'])} | {pct(x['q3'])} | "
           f"{pct(x['mean'])} | {ci_pct(x['ci95'])} | {pct(x['min'][1])} ({x['min'][0]}) | "
           f"{pct(x['max'][1])} ({x['max'][0]}) |")
    need(row in T, "Table 2 Panel A main row: " + row)
x = s2014["share21_unflagged"]
row = (f"| 2014 excluding 2014 break-flagged (BE, FR, NL) | {x['n']} | {pct(x['median'])} | {pct(x['q1'])} | "
       f"{pct(x['q3'])} | {pct(x['mean'])} | {ci_pct(x['ci95'])} | {pct(x['min'][1])} ({x['min'][0]}) | "
       f"{pct(x['max'][1])} ({x['max'][0]}) |")
need(row in T, "Table 2 Panel A unflagged row: " + row)
for yr in ("2014", "2024"):
    x = R["national"][yr]["share21_total_denom"]
    row = (f"| {yr} TOTAL denominator (sensitivity) | {x['n']} | {pct(x['median'])} | {pct(x['q1'])} | "
           f"{pct(x['q3'])} | {pct(x['mean'])} | {ci_pct(x['ci95'])} | — | — |")
    need(row in T, "Table 2 Panel A TOTAL row: " + row)

# Panel B
for yr in ("2014", "2024"):
    nm = U1["national_main"][yr]
    pl = U4["partial_bounds_integration"]["pooled"][yr]
    row = (f"| {yr} | {nm['n_countries']} | {nm['n_width_positive']} | "
           f"{fw(nm['width_median'])} ({fw(nm['width_q1'])}{EN}{fw(nm['width_q3'])}) | "
           f"{fw(nm['width_max'])} ({nm['width_max_geo']}) | {pct(nm['share21_median'])} | "
           f"{pct(nm['lb_median'])} | {pct(nm['ub_median'])} | {pct(pl['point'])} | "
           f"{pct(pl['lb'])}{EN}{pct(pl['ub'])} | {pl['sum_residual_n']:,.0f} |")
    need(row in T, "Table 2 Panel B row: " + row)
need("| 2014 | 18 | 6 | 0 (0–1.30) | 9.33 (LV) | 40.36 | 40.09 | 40.75 | 42.64 | 42.43–42.94 | 11,622 |" in T, "T2B 2014")
need("| 2024 | 18 | 6 | 0 (0–0.52) | 7.02 (DK) | 47.61 | 47.48 | 47.77 | 41.86 | 41.02–43.03 | 53,660 |" in T, "T2B 2024")

# Panel C
NC = R["national_change"]
for key, lab in [("unflagged", "Excluding 2014 break-flagged (BE, FR, NL) — main specification"), ("all", "All common countries — sensitivity"),
                 ("total_denom", "TOTAL denominator (sensitivity)")]:
    x = NC[key]
    row = (f"| {lab} | {x['n']} | {sp(x['median'])} | {n2(x['q1'])} | {n2(x['q3'])} | "
           f"{ci_pp(x['ci95'][:2])} | {x['n_above']}/{x['n_below']}/{x['n_equal']} | "
           f"{x['wilcoxon']['p_two_sided']:.4f} | {sp(x['min'][1])} ({x['min'][0]}) | "
           f"{sp(x['max'][1])} ({x['max'][0]}) |")
    need(row in T, "Table 2 Panel C row: " + row)

# text anchors Table 2 / national
need("In 2014 (n = 18), the median share21 was 40.36% (IQR 33.11% to 46.85%; bootstrap 95% CI 33.32% to 46.80%; mean 41.20%)" in T, "text national 2014")
need("In 2024 (n = 18), the median share21 was 47.61% (IQR 36.95% to 53.11%; CI 37.89% to 51.98%; mean 45.54%)" in T, "text national 2024")
need("Excluding the three 2014 break-flagged countries (n = 15), the median was 39.97% (IQR 31.92% to 46.80%; CI 30.93% to 46.90%)" in T, "text unflagged 2014")
need("Excluding the extreme countries LV and BG in 2014 (n = 16) and BG in 2024 (n = 17; LV was not in the 2024 main sample) gave medians of 40.36% in 2014 and 46.99% in 2024" in T, "text exclude extremes")
need("the 2014 LV value of 0.77% rests on 12 long-absence accidents among 1,564 recorded accidents with known duration" in T, "text LV")
need("the lowest country value was 0.77% in LV and the highest 78.72% in BG" in T, "text min/max 2014")
need("the lowest value was 23.80% in IE and the highest 76.01% in BG" in T, "text min/max 2024")
need("Under the TOTAL denominator, the median was 40.05% in 2014 and 47.42% in 2024" in T, "text TOTAL denom")
need("in 2024 the values were 23.80% in IE, 27.12% in DE and 27.55% in MT at the lower end and 63.02% in RO and 76.01% in BG at the upper end" in T, "text country values 2024")
# verify those country values from U1 per_country
u1_24 = {c["geo"]: c for c in U1["national_main"]["2024"]["per_country"]}
for g, v in [("IE", 23.80), ("DE", 27.12), ("MT", 27.55), ("BG", 76.01)]:
    need(round(u1_24[g]["share21"] * 100, 2) == v, f"U1 per_country {g} {u1_24[g]['share21']}")
u1_24_out = {c["geo"]: c for c in U1["out_of_main_countries"]["2024"]}
need(round(u1_24["RO"]["share21"] * 100, 2) == 63.02, f"RO share21 {u1_24.get('RO', {}).get('share21')}")
# bounds text
need("the six countries with width greater than zero had a median width of 0" not in T,
     "erroneous width wording present")
need("median of the lower bounds was 40.09% in 2014 and 47.48% in 2024, and the median of the upper bounds was 40.75% and 47.77%" in T, "text bound medians")
need("pooled share21 was 42.64% in 2014 with bounds of 42.43% to 42.94% (residual total 11,622), and 41.86% in 2024 with bounds of 41.02% to 43.03% (residual total 53,660)" in T, "text pooled")
need("CZ had a point estimate of 53.45% and bounds of 23.95% to 79.15% in 2014 and 48.09% with bounds of 21.90% to 76.36% in 2024" in T, "text CZ")
need("SE had 53.99% (25.35% to 78.40%) in 2014, LV in 2024 had 0.72% (0.35% to 51.86%)" in T, "text SE/LV")
o14 = {c["geo"]: c for c in U1["out_of_main_countries"]["2014"]}
need(round(o14["SE"]["share21"] * 100, 2) == 53.99 and round(o14["SE"]["lb"] * 100, 2) == 25.35
     and round(o14["SE"]["ub"] * 100, 2) == 78.40, "SE out of main values")
need(round(u1_24_out["CZ"]["share21"] * 100, 2) == 48.09 and round(u1_24_out["CZ"]["lb"] * 100, 2) == 21.90
     and round(u1_24_out["CZ"]["ub"] * 100, 2) == 76.36, "CZ 2024 out of main values")
need(round(u1_24_out["LV"]["share21"] * 100, 2) == 0.72 and round(u1_24_out["LV"]["lb"] * 100, 2) == 0.35
     and round(u1_24_out["LV"]["ub"] * 100, 2) == 51.86, "LV 2024 out of main values")
# changes text
need("In the sensitivity analysis retaining all 15 common countries, the median change was +1.34 points (IQR −2.57 to 2.81; CI −2.43 to 3.33); 9 countries increased and 6 decreased (Wilcoxon p = 0.6496)" in T, "text change all sensitivity")
need("Under the main specification, which excluded the three 2014 break-flagged countries (BE, FR, NL; n = 12), the median change in share21 was +0.50 percentage points (IQR −2.76 to 1.58; bootstrap 95% CI −2.80 to 1.58); 6 countries increased and 6 decreased (Wilcoxon p = 0.4802)" in T, "text change unflagged main")
need("Under the TOTAL denominator (n = 15), the median change was +1.35 points (IQR −2.06 to 2.66; CI −1.67 to 3.47; 9 increased and 6 decreased; p = 0.5701)" in T, "text change TOTAL")
need("Leave-one-country-out deletion gave median changes from +1.28 (excluding BE) to +1.45 (excluding BG) points, with the full-sample value of +1.34" in T, "text LOO change")
LOO = U4["leave_one_country_out"]
need(LOO["paired_change"]["min"] == ["BE", 1.28] and LOO["paired_change"]["max"] == ["BG", 1.45], "U4 LOO")

# ================================================================== TABLE 3
for yr in ("2014", "2024"):
    nat = U2["national"][yr]
    for scheme, label in [("lower", "Lower bound"), ("midpoint", "Midpoint")]:
        x = nat["summary"][scheme]
        dp = x["days_per_100_sum7"]
        ls = x["long_share_days"]
        dg = x["days_per_100_dge4"]
        row = (f"| {yr} | {nat['summary']['n']} | {label} | {th(dp[0])} ({th(dp[1])}{EN}{th(dp[2])}) | "
               f"{pct(ls[0])} ({pct(ls[1])}{EN}{pct(ls[2])}) | {th(dg[0])} ({th(dg[1])}{EN}{th(dg[2])}) | "
               f"{th(nat['pooled'][scheme]['days_per_100_sum7'])} | {pct(nat['pooled'][scheme]['long_share_days'])} |")
        need(row in T, "Table 3 Panel A row: " + row)

top = U2["industry"]["2024"]["top5_midpoint_days_per_100"]
bot = U2["industry"]["2024"]["bottom5_midpoint_days_per_100"]
topls = U2["industry"]["2024"]["top5_midpoint_long_share_days"]
botls = U2["industry"]["2024"]["bottom5_midpoint_long_share_days"]
for i in range(5):
    row = (f"| {i + 1} | {top[i][0]} {th(top[i][1])} ({top[i][2]}) | {bot[i][0]} {th(bot[i][1])} ({bot[i][2]}) | "
           f"{topls[i][0]} {pct(topls[i][1])} ({topls[i][2]}) | {botls[i][0]} {pct(botls[i][1])} ({botls[i][2]}) |")
    need(row in T, "Table 3 Panel B row: " + row)

SS = U2["scheme_sensitivity"]
r14 = SS["national"]["2014"]["mid_over_lower_days_per_100"]
r24 = SS["national"]["2024"]["mid_over_lower_days_per_100"]
need(f"| Median ratio, midpoint/lower-bound days per 100 accidents (min–max) | {r14['median']:.3f} ({r14['min']:.3f}–{r14['max']:.3f}) | {r24['median']:.3f} ({r24['min']:.3f}–{r24['max']:.3f}) |" in T, "T3C ratio")
need(f"| Spearman correlation between schemes, days per 100 accidents, national | {SS['national']['2014']['spearman_days_per_100']:.4f} | {SS['national']['2024']['spearman_days_per_100']:.4f} |" in T, "T3C spearman days")
need(f"| Spearman correlation between schemes, long-term day share, national | {SS['national']['2014']['spearman_long_share_days']:.4f} | {SS['national']['2024']['spearman_long_share_days']:.4f} |" in T, "T3C spearman long share")
need(f"| Spearman correlation between schemes, sector median days per 100 accidents | {SS['industry']['2014']['spearman_section_medians_days_per_100']:.4f} | {SS['industry']['2024']['spearman_section_medians_days_per_100']:.4f} |" in T, "T3C spearman sector")
NCC = U2["national_change_common_countries"]["change_2014_to_2024"]
dl = NCC["lower"]["days_per_100_sum7"]
dm = NCC["midpoint"]["days_per_100_sum7"]
row_days = (f"| Median change in days per 100 accidents, 15 common countries, days | {sp(dl[0])} (Q1 {n2(dl[1])}, Q3 {n2(dl[2])}) lower; "
            f"{sp(dm[0])} ({n2(dm[1])}, {n2(dm[2])}) midpoint | — |")
need(row_days in T, "T3C days change row")

# full-precision midpoint long share change from raw JSON
shares = {}
for y in (2014, 2024):
    ys = str(y)
    for g in common15:
        vals = [RAW[y].get(("A", "TOTAL", b, "NR", g, ys)) or 0.0 for b in BANDS7]
        tot = sum(v * m for v, m in zip(vals, MID_DAYS))
        lng = sum(vals[i] * MID_DAYS[i] for i in range(3, 7))
        shares[(y, g)] = lng / tot
dl_long = [(shares[(2024, g)] - shares[(2014, g)]) * 100 for g in common15]
# lower-bound scheme for comparison (from table 3 lower: not full precision here; check U4/U2 anchors)
need(round(st.median(dl_long), 2) == 1.10, f"midpoint long share change median {st.median(dl_long):.4f}")
need(sum(1 for x in dl_long if x > 0) == 9 and sum(1 for x in dl_long if x < 0) == 6, "midpoint long share up/down")
need("| Median change in long-term day share, 15 common countries, pp | +1.12 lower; +1.10 midpoint (9 up, 6 down for both) | — |" in T, "T3C long share change row")
ALT = U2["alternative_arithmetic_midpoint"]
a14 = ALT["2014"]["national"]
a24 = ALT["2024"]["national"]
need(f"| Arithmetic midpoint sensitivity: ratio to preset midpoint; median change in long-term day share | {a14['alt_over_preset_days_ratio']['median']:.4f}; {n2(a14['alt_minus_preset_long_share_pp'][0])} pp | {a24['alt_over_preset_days_ratio']['median']:.4f}; {n2(a24['alt_minus_preset_long_share_pp'][0])} pp |" in T, "T3C alt midpoint row")
need("| Arithmetic midpoint sensitivity: ratio to preset midpoint; median change in long-term day share | 0.9932; −0.11 pp | 0.9933; −0.11 pp |" in T, "T3C alt midpoint literal")

# text anchors days lost
need("highest median estimated days per 100 recorded accidents under the midpoint scheme were in B mining and quarrying 5,225.96 (n = 17), T households as employers 5,117.94 (n = 12), D electricity, gas, steam and air conditioning 4,858.76 (n = 17), F construction 4,781.19 (n = 18) and R arts, entertainment and recreation 4,780.61 (n = 17), and the lowest in I accommodation and food service 3,472.12 (n = 18), U extraterritorial organisations 3,825.00 (n = 11), G wholesale and retail trade 3,957.18 (n = 18), Q human health and social work 3,982.76 (n = 18) and C manufacturing 4,092.70 (n = 18)" in T, "text sector days 2024")
need("The long-term share of estimated days was highest in B 93.15%, T 90.58%, A 89.74%, J 89.74% and R 89.33%, and lowest in I 81.44%, G 85.03%, Q 85.39%, C 85.63% and M 85.93%" in T, "text sector long share 2024")
need("In 2014 the highest midpoint days per 100 accidents were in U 4,654.32 (n = 12), B 4,592.38 (n = 15), A 4,379.34 (n = 17), H 4,379.29 (n = 17) and F 4,203.65 (n = 16), and the lowest in I 3,071.92 (n = 18), G 3,298.26 (n = 18), P 3,446.67 (n = 17), Q 3,461.03 (n = 18) and M 3,527.00 (n = 18)" in T, "text sector days 2014")
need("Compared with the count-based median share21 (40.36% in 2014 and 47.61% in 2024), the midpoint long-term share of estimated days was 43.84 and 39.03 percentage points higher" in T, "text count vs day share")
need(round(U2["count_vs_day_share"]["2014"]["median_difference_midpoint_minus_count_pp"], 2) == 43.84, "count_vs_day 2014")
need(round(U2["count_vs_day_share"]["2024"]["median_difference_midpoint_minus_count_pp"], 2) == 39.06 or round(U2["count_vs_day_share"]["2024"]["median_difference_midpoint_minus_count_pp"], 2) == 39.03, "count_vs_day 2024")
need(round(U2["count_vs_day_share"]["2024"]["median_difference_midpoint_minus_count_pp"], 2) == 39.03, "count_vs_day 2024 exact 39.03")
need("the median ratio of midpoint to lower-bound days per 100 accidents was 1.419 (range 1.154 to 1.560) in 2014 and 1.427 (1.174 to 1.538) in 2024" in T, "text ratio")
need("the Spearman correlation was 0.9690 and 0.9856 at national level and 0.9008 and 0.9532 across sector medians, and the correlation for the long-term day share was 0.9835 and 0.9959" in T, "text spearman schemes")
need("Using arithmetic midpoints changed days per 100 accidents by a median ratio of 0.9932 in 2014 and 0.9933 in 2024, and changed the median long-term day share by −0.11 percentage points in both years" in T, "text alt midpoint")
need("for the 15 common countries (sensitivity sample), the median change in the long-term share of estimated days was +1.12 percentage points under the lower-bound scheme and +1.10 points under the midpoint scheme (9 up, 6 down for both), and the median change in estimated days per 100 recorded accidents was +85.60 days (Q1 −137.81, Q3 448.11) and +146.96 days (Q1 −245.29, Q3 554.88), respectively" in T, "text days change")

# ================================================================== TABLES 4 & 5
def table_row(yr, code):
    x = R["sections"][code][yr]
    sh = x["share21"]
    rc = A["rest_contrast"][yr][code]
    rest = rc["rest"]
    old = rc["old"]
    u2row = [r for r in U2["section_table_rows"] if r["year"] == int(yr) and r["nace"] == code][0]
    days = u2row["midpoint"]["days_per_100_sum7_median"]
    return (f"| {SN[code]} | {x['n_eligible']} | {pct(sh['median'])} ({pct(sh['q1'])}{EN}{pct(sh['q3'])}) | "
            f"{sp(rest['median'])} ({ci_pp(rest['ci95'][:2])}) | {sp(old['median'])} ({ci_pp(old['ci95'][:2])}) | "
            f"{rest['n_above']}/{rest['n_below']} | {q4(rest.get('q_wilcoxon_bh'))} | {th(days)} |")


for code in SEC:
    need(table_row("2024", code) in T, "Table 4 row: " + table_row("2024", code))
for code in SEC:
    if code == "T":
        continue
    need(table_row("2014", code) in T, "Table 5 row: " + table_row("2014", code))

# Table 5 note T
t14 = R["sections"]["T"]["2014"]["share21"]
trc = A["rest_contrast"]["2014"]["T"]
trow = (f"T (households as employers) had n = 8 in 2014 and is not reportable (below the n ≥ 10 rule) and was outside the BH family: "
        f"share21 median {pct(t14['median'])}% (IQR {pct(t14['q1'])}{EN}{pct(t14['q3'])}%), rest-of-industry contrast "
        f"{sp(trc['rest']['median'])} pp (95% CI {ci_pp(trc['rest']['ci95'][:2])}; {trc['rest']['n_above']}/{trc['rest']['n_below']}), "
        f"conventional contrast {sp(trc['old']['median'])} pp (95% CI {ci_pp(trc['old']['ci95'][:2])}; {trc['old']['n_above']}/{trc['old']['n_below']}).")
need(trow in T, "Table 5 T footnote: " + trow)
need("Section n = 12 to 18 for the 20 reportable sections (U 12, O 14, B 15, F 16, remaining 17 to 18)" in T, "Table 5 note n range")
need("n = 16 to 18 for most sections (T n = 12; U n = 11)" in T, "Table 4 note n range")
need("The rest-of-industry contrast compares a section with the pooled composition of all other sections in its own country" in T, "rest definition")

# Table 4 / 5 text anchors
need("The highest median share21 values were in B mining and quarrying 59.30% (n = 17; IQR 46.28% to 75.68%), A agriculture, forestry and fishing 54.73% (n = 18), L real estate activities 54.16% (n = 16), R arts, entertainment and recreation 52.91% (n = 17) and F construction 50.51% (n = 18)" in T, "text top share21 2024")
need("The lowest median values were in I accommodation and food service activities 38.53% (n = 18), Q human health and social work activities 42.43% (n = 18), U extraterritorial organisations 42.50% (n = 11), G wholesale and retail trade 43.66% (n = 18) and C manufacturing 44.65% (n = 18)" in T, "text bottom share21 2024")
need("the largest positive medians were A +8.21 (n = 17; 15 positive, 2 negative), B +7.96 (n = 15; 14/1), U +7.01 (n = 12; 7/5), F +5.52 (n = 16; 16/0) and R +4.73 (n = 17; 12/5)" in T, "text top rest 2014")
need("the largest negative medians were I −7.06 (n = 18; 1/17), C −3.91 (17; 4/13), G −3.75 (18; 3/15), D −3.10 (17; 6/11) and O −2.95 (14; 5/9)" in T, "text bottom rest 2014")
need("The highest median share21 values were B 51.80% (n = 15), A 51.73% (n = 17), U 48.81% (n = 12), H 48.02% (n = 17) and R 45.90% (n = 17); the lowest were I 33.86% (n = 18), D 35.53% (n = 17), G 37.35% (n = 18), Q 39.04% (n = 18) and E 40.00% (n = 18)" in T, "text share21 2014")
# verify these top/bottom values against JSON order
sh24 = {c: R["sections"][c]["2024"]["share21"]["median"] for c in SEC}
order24 = sorted(SEC, key=lambda c: sh24[c], reverse=True)
need(order24[:5] == ["B", "A", "L", "R", "F"], f"order24 top {order24[:5]}")
need(order24[-5:][::-1] == ["I", "Q", "U", "G", "C"], f"order24 bottom {order24[-5:]}")
sh14 = {c: R["sections"][c]["2014"]["share21"]["median"] for c in SEC if c != "T"}
order14 = sorted(sh14, key=lambda c: sh14[c], reverse=True)
need(order14[:5] == ["B", "A", "U", "H", "R"], f"order14 top {order14[:5]}")
need(order14[-5:][::-1] == ["I", "D", "G", "Q", "E"], f"order14 bottom {order14[-5:][::-1]}")

# rest contrast ranking text checks
rc24 = A["rest_contrast"]["2024"]
need("B +11.18 percentage points (95% CI 5.93 to 27.15; 14 positive, 3 negative)" in T, "text B rest")
need("T +7.32 (n = 12; CI −5.88 to 17.63; 7 positive, 5 negative)" in T, "text T rest")
need("A +6.85 (CI 3.03 to 10.92; 14 positive, 4 negative)" in T, "text A rest")
need("L +6.21 (CI 3.12 to 8.07; 15 positive, 1 negative)" in T, "text L rest")
need("F +6.13 (CI 3.96 to 8.20; 18 positive, 0 negative)" in T, "text F rest")
need("H +5.21 (CI 2.58 to 6.84; 16/1)" in T, "text H rest")
need("R +4.78 (CI 1.92 to 10.57; 14/3)" in T, "text R rest")
need("K +4.44 (CI −3.56 to 10.83)" in T, "text K rest")
need("J +3.39 (CI 1.13 to 6.19; 14/3)" in T, "text J rest")
need("E +2.40" in T, "text E rest")
need("I −7.14 (CI −11.01 to −4.30; 1 positive, 17 negative)" in T, "text I rest")
need("G −4.40 (CI −5.34 to −1.81; 2/16)" in T, "text G rest")
need("Q −2.93 (CI −6.47 to −1.06; 4/14)" in T, "text Q rest")
need("C −2.14 (CI −4.35 to 1.88; 6/12)" in T, "text C rest")
need("N −1.63 (CI −3.95 to 0.87; 5/12)" in T, "text N rest")
need("M −1.10 (CI −2.95 to 3.54; 8/9)" in T, "text M rest")
need("D −0.24 (CI −5.00 to 8.06; 8/9)" in T, "text D rest")
need("U −0.23 (n = 11; CI −27.57 to 28.01; 5/6)" in T, "text U rest")
need("J +3.39 (CI 1.13 to 6.19; 14/3), E +2.40, S +1.96 and O +1.19." in T, "P2-D positive tail S/O")
need("U −0.23 (n = 11; CI −27.57 to 28.01; 5/6) and P −0.20 (9/9)." in T, "P2-D negative sentence ends at P")
need("P −0.20 (9/9) and O +1.19" not in T, "P2-D old misclassified O removed")
need("the Wilcoxon q was below 0.05 for 8 sections: B (0.0169), F (0.0029), G (0.0078), H (0.0073), I (0.0029), L (0.0073), Q (0.0221) and R (0.0169)" in T, "text q 2024")
need("For A, J and S the bootstrap interval excluded zero while the BH q did not (A 0.0581; J 0.1950; S 0.2153)" in T, "text AJS")
need("the Spearman correlation between the two contrast medians was 0.9961, the median absolute difference was 0.16 percentage points (maximum 1.07), and only section D changed sign (conventional +0.21, rest-of-industry −0.24, both close to zero)" in T, "text rest vs conv 2024")
need(A["rest_contrast"]["2024"]["_summary"]["max_abs_delta_pp"] == 1.07, "max abs delta 2024")
need(abs(A["rest_contrast"]["2024"]["D"]["old"]["median"] - 0.21) < 1e-9, "D old median")
need(abs(A["rest_contrast"]["2024"]["D"]["rest"]["median"] + 0.24) < 1e-9, "D rest median")
need("The Wilcoxon BH q was below 0.05 for 7 sections: A (0.0073), B (0.0073), F (0.0044), G (0.0329), H (0.0329), I (0.0044) and N (0.0481)" in T, "text q 2014")
need("The conventional contrast ranked the sections in almost the same order (Spearman 0.9850; median absolute difference 0.23 points) and no section changed sign" in T, "text conv 2014")
need("Section T had a rest-of-industry contrast of +15.87 points (CI 4.56 to 22.29; 7 positive, 1 negative)" in T, "text T 2014")
need("The Spearman correlation between the 2014 and 2024 rest-of-industry contrast medians was 0.8361 across the 20 common reportable sections, and the correlation between the share21 medians was 0.6180" in T, "text year spearman")


def spearman(xs, ys):
    def rank(v):
        srt = sorted(range(len(v)), key=lambda i: v[i])
        r = [0.0] * len(v)
        i = 0
        while i < len(srt):
            j = i
            while j + 1 < len(srt) and v[srt[j + 1]] == v[srt[i]]:
                j += 1
            avg = (i + j) / 2 + 1
            for k in range(i, j + 1):
                r[srt[k]] = avg
            i = j + 1
        return r
    rx, ry = rank(xs), rank(ys)
    n = len(xs)
    mx, my = sum(rx) / n, sum(ry) / n
    return sum((u - mx) * (v - my) for u, v in zip(rx, ry)) / (
        (sum((u - mx) ** 2 for u in rx) * sum((v - my) ** 2 for v in ry)) ** 0.5)


ks = [c for c in SEC if c != "T"]
need(round(spearman([A["rest_contrast"]["2014"][c]["rest"]["median"] for c in ks],
                    [A["rest_contrast"]["2024"][c]["rest"]["median"] for c in ks]), 4) == 0.8361, "spearman rest years")
need(round(spearman([R["sections"][c]["2014"]["share21"]["median"] for c in ks],
                    [R["sections"][c]["2024"]["share21"]["median"] for c in ks]), 4) == 0.6180, "spearman share years")

# partial bounds text
need("among 336 pairs in 2014, 163 were strictly positive, 135 strictly negative and 38 crossed zero (11.3%); among 352 pairs in 2024, 194 were strictly positive, 141 strictly negative and 17 crossed zero (4.8%)" in T, "text pair bounds")
need("the median contrast bound was strictly positive or strictly negative for 17 of 20 reportable sections in 2014 and 18 of 21 in 2024; the three sections whose bound crossed zero were J, M and P in 2014 and M, O and P in 2024" in T, "text section bounds")
RB = U4["partial_bounds_integration"]["rest_contrast_bounds"]
need((RB["2014"]["n_pairs"], RB["2014"]["strictly_positive"], RB["2014"]["strictly_negative"], RB["2014"]["cross_zero"], RB["2014"]["point_inside_bounds_violations"]) == (336, 163, 135, 38, 0), "U4 rest bounds 2014")
need((RB["2024"]["n_pairs"], RB["2024"]["strictly_positive"], RB["2024"]["strictly_negative"], RB["2024"]["cross_zero"], RB["2024"]["point_inside_bounds_violations"]) == (352, 194, 141, 17, 0), "U4 rest bounds 2024")
SB = U4["partial_bounds_integration"]["section_bounds"]
need(SB["2014"]["cross_zero_sections"] == ["J", "M", "P"], "section bounds 2014 cross")
need(SB["2024"]["cross_zero_sections"] == ["M", "O", "P"], "section bounds 2024 cross")
need(SB["2014"]["definite_positive"] + SB["2014"]["definite_negative"] == 17, "section bounds 2014 determined")
need(SB["2024"]["definite_positive"] + SB["2024"]["definite_negative"] == 18, "section bounds 2024 determined")
need(round(38 / 336 * 100, 1) == 11.3 and round(17 / 352 * 100, 1) == 4.8, "pair percentages")

# ================================================================== TABLE 6
TH = U4["threshold_sensitivity"]
for key, lab in [("080", "0.80"), ("085", "0.85"), ("090", "0.90 (main)"), ("095", "0.95")]:
    x = TH[key]
    ch = x["change_national"]
    row = (f"| {lab} | {x['2014']['n_national']}/{x['2024']['n_national']} | "
           f"{pct(x['2014']['national_median_share21'])}/{pct(x['2024']['national_median_share21'])} | "
           f"{x['2014']['n_reportable_sections_rest']}/{x['2024']['n_reportable_sections_rest']} | "
           f"{x['rest_rank_spearman_vs_090']['2014']:.4f}/{x['rest_rank_spearman_vs_090']['2024']:.4f} | "
           f"{ch['n']}; {sp(ch['median_change_pp'])} | {ch['unflagged_n']}; {sp(ch['median_change_unflagged_pp'])} |")
    need(row in T, "Table 6 Panel A row: " + row)

# Panel B rows built from JSON
B = []
# TOTAL denominator
den = U4["denominator_total_sensitivity"]
nc_tot = R["national_change"]["total_denom"]
B.append(f"National median {pct(den['national']['2014']['median_share21_total'])}% (2014) and {pct(den['national']['2024']['median_share21_total'])}% (2024); "
         f"15-country median change +{nc_tot['median']:.2f} pp (CI {n2(nc_tot['ci95'][0])} to {n2(nc_tot['ci95'][1])}; {nc_tot['n_above']}/{nc_tot['n_below']}; p = {nc_tot['wilcoxon']['p_two_sided']:.4f}); "
         f"conventional contrast ranking Spearman {den['sections']['2014']['conv_rank_spearman_vs_primary']:.4f} (2014), {den['sections']['2024']['conv_rank_spearman_vs_primary']:.4f} (2024)")
# unspecified thresholds
ut = U4["residual_threshold_sensitivity"]["thresholds"]
ok_ut = all(ut[k][y]["n"] == 18 and ut[k][y]["median_share21"] == (0.4036 if y == "2014" else 0.4761)
            for k in ("le_10", "le_20", "le_25") for y in ("2014", "2024"))
need(ok_ut, "residual thresholds unchanged")
B.append("Sample unchanged (18 countries each year; 21 sections in 2024); median share21 40.36%/47.61%; Spearman 1.0000")
# flag exclusion
fb = U4["flag_b_sensitivity"]
uc = fb["unified_change"]["per_section"]
B.append(f"2014 median {pct(fb['median_2014_excl_flag'])}% (n = {fb['n_excl_flag']}); conventional ranking Spearman {R['flag_b_sensitivity']['cross_2014']['sections']['spearman_vs_primary_contrast']:.4f}; "
         f"unified change median sign flip in A ({sp(uc['A']['median_change_pp'])} to {sp(uc['A']['median_change_unflagged_pp'])}) and H ({sp(uc['H']['median_change_pp'])} to {sp(uc['H']['median_change_unflagged_pp'])}); "
         f"2014 rest-of-industry contrast excluding BE, FR, NL: 20 reportable sections, median of section medians +{U7['summary']['median_of_section_medians_sensitivity']:.2f} vs +{U7['summary']['median_of_section_medians_primary']:.2f} (Spearman {U7['summary']['spearman_section_medians']:.4f}), BH q < 0.05 in {len(U7['summary']['bh_lt_05_sensitivity'])} sections with H and R changing status (Supplementary Table S9)")
# extreme
ec = U4["extreme_country_sensitivity"]
B.append(f"Median {pct(ec['medians']['2014']['excl_LV_BG']['median'])}% (2014, n = {ec['medians']['2014']['excl_LV_BG']['n']}), {pct(ec['medians']['2024']['excl_LV_BG']['median'])}% (2024, n = {ec['medians']['2024']['excl_LV_BG']['n']}); "
         f"rest ranking Spearman {ec['rest_rank']['2014']['spearman_vs_primary']:.4f}/{ec['rest_rank']['2024']['spearman_vs_primary']:.4f}; "
         f"paired change excluding BG +{ec['paired_change']['excl_BG']['median_change_pp']:.2f} pp (n = {ec['paired_change']['excl_BG']['n']}; {ec['paired_change']['excl_BG']['n_up']}/{ec['paired_change']['excl_BG']['n_down']})")
# LOO
lo = U4["leave_one_country_out"]
B.append(f"2014 median {pct(lo['2014']['min'][1])}% to {pct(lo['2014']['max'][1])}%; 2024 {pct(lo['2024']['min'][1])}% to {pct(lo['2024']['max'][1])}%; paired change +{lo['paired_change']['min'][1]:.2f} to +{lo['paired_change']['max'][1]:.2f} pp")
# small counts
sc = U4["small_counts"]
er = sc["eligible_rows_dge4"]
sl = sc["section_medians_low"]
B.append(f"Section U median D_GE4 {sl['2014']['U']['median_dge4']:.1f} (2014), {sl['2024']['U']['median_dge4']:.1f} (2024); "
         f"eligible rows with D_GE4 < 20: {er['2014']['lt20']}/{er['2014']['n_rows']} ({er['2014']['lt20'] / er['2014']['n_rows'] * 100:.1f}%) and {er['2024']['lt20']}/{er['2024']['n_rows']} ({er['2024']['lt20'] / er['2024']['n_rows'] * 100:.1f}%); "
         f"< 10: {er['2014']['lt10']}/{er['2014']['n_rows']} ({er['2014']['lt10'] / er['2014']['n_rows'] * 100:.1f}%) and {er['2024']['lt10']}/{er['2024']['n_rows']} ({er['2024']['lt10'] / er['2024']['n_rows'] * 100:.1f}%)")
# rest vs conventional
r14s = A["rest_contrast"]["2014"]["_summary"]
r24s = A["rest_contrast"]["2024"]["_summary"]
B.append(f"Spearman {r14s['spearman_old_vs_rest_median']:.4f} (2014), {r24s['spearman_old_vs_rest_median']:.4f} (2024); median absolute difference {r14s['median_abs_delta_pp']:.2f} and {r24s['median_abs_delta_pp']:.2f} pp; "
         f"sign change only section D in 2024 (conventional +0.21, rest −0.24)")
# partial bounds
B.append(f"2014: {RB['2014']['n_pairs']} pairs, {RB['2014']['strictly_positive']} strictly positive, {RB['2014']['strictly_negative']} strictly negative, {RB['2014']['cross_zero']} cross zero ({RB['2014']['cross_zero'] / RB['2014']['n_pairs'] * 100:.1f}%); "
         f"2024: {RB['2024']['n_pairs']} pairs, {RB['2024']['strictly_positive']} positive, {RB['2024']['strictly_negative']} negative, {RB['2024']['cross_zero']} cross zero ({RB['2024']['cross_zero'] / RB['2024']['n_pairs'] * 100:.1f}%); "
         f"point estimate violations {RB['2014']['point_inside_bounds_violations'] + RB['2024']['point_inside_bounds_violations']}; "
         f"section median sign determined {SB['2014']['definite_positive'] + SB['2014']['definite_negative']}/20 (2014) and {SB['2024']['definite_positive'] + SB['2024']['definite_negative']}/21 (2024)")
# arithmetic midpoint
B.append(f"Ratio to preset midpoint {a14['alt_over_preset_days_ratio']['median']:.4f} (2014) and {a24['alt_over_preset_days_ratio']['median']:.4f} (2024); median long-term day share difference {n2(a14['alt_minus_preset_long_share_pp'][0])} pp in both years")
# two-digit
tw = R["twod_exploratory_2024"]
tops = ", ".join(f"{x['nace']} {pct(x['median_share21'])}%" for x in tw["top5_median_share21"])
bots = ", ".join(f"{x['nace']} {pct(x['median_share21'])}%" for x in tw["bottom5_median_share21"])
B.append(f"{tw['codes_reportable']}/{tw['codes_total']} codes reportable; median share21 {pct(tw['median_range'][0])}%–{pct(tw['median_range'][1])}%; top {tops}; bottom {bots}")
for b in B:
    need(b in T, "Table 6 Panel B row missing: " + b)

# Panel C EU27
E = U3["eu27_aggregate"]
for yr in ("2014", "2024"):
    pass
need(f"| EU27_2020 D_GE4 count | {th(E['2014']['dge4'], 0)} | {th(E['2024']['dge4'], 0)} |" in T, "T6C D_GE4")
need(f"| EU27_2020 seven-band sum | {th(E['2014']['sum7'], 0)} | {th(E['2024']['sum7'], 0)} |" in T, "T6C sum7")
need(f"| EU27_2020 long4 count | {th(E['2014']['long4'], 0)} | {th(E['2024']['long4'], 0)} |" in T, "T6C long4")
need(f"| EU27_2020 residual (NSP 2014, UNK 2024) | {th(E['2014']['residual_n'], 0)} | {th(E['2024']['residual_n'], 0)} |" in T, "T6C residual")
need(f"| EU27_2020 coverage ratio | {E['2014']['cov']:.4f} | {E['2024']['cov']:.4f} |" in T, "T6C cov")
need(f"| EU27_2020 share21 | {pctp(E['2014']['share21'])} | {pctp(E['2024']['share21'])} |" in T, "T6C share21")
need(f"| EU27_2020 residual share of D_GE4 | {pctp(E['2014']['residual_share'])} | {pctp(E['2024']['residual_share'])} |" in T, "T6C residual share")


def eu_bounds(e):
    return (e["long4"] / (e["sum7"] + e["residual_n"]),
            (e["long4"] + e["residual_n"]) / (e["sum7"] + e["residual_n"]))


b14 = eu_bounds(E["2014"])
b24 = eu_bounds(E["2024"])
need(f"| EU27_2020 partial identification bounds | {pctp(b14[0])}–{pctp(b14[1])} | {pctp(b24[0])}–{pctp(b24[1])} |" in T, "T6C bounds")
need(f"| EU27_2020 minus main-sample national median, pp | {sp(U3['main_sample_comparison']['comparison']['2014']['eu27_minus_main_median_pp'])} | {sp(U3['main_sample_comparison']['comparison']['2024']['eu27_minus_main_median_pp'])} |" in T, "T6C minus median")
need(f"| EU27_2020 minus main-sample pooled share, pp | {sp(U3['main_sample_comparison']['comparison']['2014']['eu27_minus_main_pooled_pp'])} | {sp(U3['main_sample_comparison']['comparison']['2024']['eu27_minus_main_pooled_pp'])} |" in T, "T6C minus pooled")
ms14 = U3["member_state_sum_check"]["2014"]
ms24 = U3["member_state_sum_check"]["2024"]
need("| Member-state sum vs EU27_2020 | Seven bands +8,136 counts; NSP −8,140 counts | Differences within ±2 counts for all items |" in T, "T6C member sum row")
need(ms14["band_diff_sum"] == 8136 and ms14["nsp_diff"] == -8140, "member sum 2014 values")
need(all(abs(v) <= 2 for v in ms24["eu27_minus_sum27"].values()), "member sum 2024 within 2")

# Malta rows
MT = U3["malta_nso_validation"]
esaw_mt = MT["esaw_malta_2024"]["long4"] / MT["esaw_malta_2024"]["sum7"]
for key, lab in [("2023_full_year", "Calendar year 2023"), ("2023_jan_jun", "January–June 2023"), ("2024_jan_jun", "January–June 2024")]:
    x = MT["nso_table2"][key]
    share = x["dge21"] / x["n4plus"]
    diff = (share - esaw_mt) * 100
    row = f"| {lab} | {x['dge21']} / {th(x['n4plus'], 0)} | {pctp(share)} | {sp(diff)} |"
    need(row in T, "T6C Malta row: " + row)
need("The ESAW MT 2024 row had D_GE4 = 1,499, sum7 = 1,499, long4 = 413 and share21 = 27.55%" in T, "Malta ESAW text")
mt = MT["esaw_malta_2024"]
need((mt["dge4"], mt["sum7"], mt["long4"]) == (1499.0, 1499.0, 413.0), "Malta ESAW values")
need(round(413 / 1499 * 100, 2) == 27.55, "Malta share21")

# text anchors sensitivity
need("Across coverage thresholds of 0.80, 0.85, 0.90 and 0.95, the median national share21 was 44.33%, 44.33%, 40.36% and 40.75% in 2014 and 47.64%, 47.61%, 47.61% and 48.25% in 2024" in T, "text thresholds medians")
need("The Spearman correlation between the rest-of-industry contrast medians under each threshold and the 0.90 main analysis was 0.9865, 0.9895, 1.0000 and 0.9805 in 2014 and 0.9714, 0.9701, 1.0000 and 0.9403 in 2024" in T, "text thresholds spearman")
need("The all-common (sensitivity) median national change was +1.21, +1.38, +1.34 and +1.28 points under the four thresholds, and the unflagged (main specification) median change was −1.66, +0.50, +0.50 and −0.22 points" in T, "text thresholds change")
need("Under the TOTAL denominator, the national median was 40.05% in 2014 and 47.42% in 2024, the median change among 15 common countries was +1.35 points (CI −1.67 to 3.47; 9 increased, 6 decreased; p = 0.5701), and the sector conventional contrast ranking correlation with the main analysis was 0.9925 in 2014 and 0.9883 in 2024" in T, "text TOTAL denom")
need("Excluding the extreme countries LV and BG in 2014 (n = 16) and BG in 2024 (n = 17; LV was not in the 2024 main sample) changed the national medians to 40.36% in 2014 and 46.99% in 2024, and left the rest-of-industry contrast ordering correlated at 0.9895 in 2014 and 0.9753 in 2024 with the main analysis" in T, "text extreme")
need("Excluding the 2014 break-flagged countries changed the 2014 national median to 39.97% (n = 15) and the conventional contrast ranking correlation to 0.9575" in T, "text flag exclusion")
need("Leave-one-country-out deletion gave national medians from 39.97% to 40.75% in 2014 and from 46.99% to 48.24% in 2024" in T, "text LOO")
need("Capping the unspecified-duration share at 10%, 20% or 25% within the main sample (on top of the 0.90 coverage rule) did not change the sample (18 countries each year; 21 sections in 2024; Spearman 1.0000) because the main-sample unspecified share was at most 9.33% in 2014 and 7.02% in 2024" in T, "text unspecified thresholds")
need("The bootstrapped 95% CI excluded zero only for K (+4.77 points; n = 15; CI 0.54 to 11.56; p = 0.2805) and N (+2.89; n = 14; CI 0.42 to 6.37; p = 0.0303), and no section had a BH q below 0.05 (smallest q = 0.5762 for N; all other reportable sections 0.9250)" in T, "text unified change K/N")
need("After excluding the 2014 break-flagged countries, N remained the largest positive median change at +3.22 (n = 11; 9 up, 2 down)" in T, "text N unflagged")
need("excluding the 2014 flags flipped the median change sign in sections A (+0.26 to −0.87) and H (+0.15 to −0.18)" in T, "text unified flips")
need("Under the earlier sample rule that did not require country TOTAL coverage, excluding the 2014 flags flipped the median sign in five sections (A, D, E, J and P)" in T, "text old-rule flips")
need("five countries were excluded (AT, EL, RO, SI and SK), and 19 sections were reportable (A to S; T and U had n = 8 and are not reportable)" in T, "text unified sample")
need("The largest positive median changes were K +4.77 points (n = 15; 11 increased, 4 decreased; bootstrap 95% CI 0.54 to 11.56; p = 0.2805), D +3.08 (n = 14; 9/5; CI −4.60 to 6.69), N +2.89 (n = 14; 11/3; CI 0.42 to 6.37; p = 0.0303), B +2.35 (n = 13; 9/4), S +2.00 (n = 15; 9/6), F +1.56 (n = 15; 10/5), M +1.55 (n = 15), R +1.49 (n = 15), C and I +1.40 (n = 15 each) and G +1.12 (n = 15)" in T, "text sector change pos")
need("the negative median changes were J −2.87 (n = 15; 7/8; CI −5.12 to 5.22), L −0.85 (n = 14; 6/8), E −0.53 (n = 15; 7/8) and P −0.48 (n = 15; 7/8), with A +0.26 (n = 15), H +0.15 (n = 14), O +0.58 (n = 13) and Q +0.98 (n = 15)" in T, "text sector change neg")
need("Sections T and U had n = 8 (not reportable): T +1.75 points and U −5.34 points (1 country equal)" in T, "text T/U change")
need("Bootstrap 95% intervals excluded zero only for K and N. No section had a BH q below 0.05: the smallest was 0.5762 for N and 0.9250 for all other reportable sections" in T, "text unified change q")

# ================================================================== ABSTRACT NUMBER CROSS-CHECK
ref_pos = T.find("## References")
body_for_abs = T[:ref_pos]
abs_nums = set(re.findall(r"\d+(?:[.,]\d+)*", abstract))
missing = sorted(x for x in abs_nums if x not in body_for_abs)
need(not missing, "abstract numbers missing in body: " + ",".join(missing))

# Results / Discussion anchors (abstract wording)
need("The national median share21 was 40.36% in 2014 and 47.61% in 2024, with pooled partial identification bounds of 42.64% (42.43–42.94%) and 41.86% (41.02–43.03%)" in T, "abstract national")
need("The primary paired change excluding three 2014 break-flagged countries (n = 12) was +0.50 points (95% CI −2.80 to 1.58) and the sensitivity 15-country change was +1.34 points (95% CI −2.43 to 3.33)." in T, "abstract paired change")
need("In 2024, median share21 was highest in mining 59.30%, agriculture 54.73% and real estate 54.16%, and lowest in accommodation and food service 38.53%, health and social work 42.43% and extraterritorial organisations 42.50%; bootstrap intervals of the rest-of-industry contrast excluded zero for eight positive and three negative sections" in T, "abstract sectors")
need("Estimated days lost per 100 accidents had a median of 2,733 to 3,839 days in 2014 and 2,920 to 4,293 in 2024; long-term bands were 85.05% to 86.65% of estimated days in 2024" in T, "abstract days")
need("EU27 aggregates were 44.08% and 41.92%, and the Maltese release gave 27.30% to 27.87% against ESAW 27.55%" in T, "abstract benchmark")

# ================================================================== OUTPUT
out = {"checks": NCHECK[0], "failures": len(FAILS), "fails": FAILS,
       "abstract_words": abs_words, "abstract_tokens": abs_tokens,
       "references": len(ref_lines), "tables": 6, "figures": 5}
with open(os.path.join(S3, "check_numbers_en_v6_result.json"), "w", encoding="utf-8") as fh:
    json.dump(out, fh, ensure_ascii=False, indent=1)
print(f"checks={NCHECK[0]} failures={len(FAILS)} abstract_words={abs_words} abstract_tokens={abs_tokens}")
for f in FAILS:
    print("FAIL:", f)
sys.exit(0 if not FAILS else 1)
