# -*- coding: utf-8 -*-
"""Build Additional_file_1_InjuryEpidemiology_v6.md (Supplementary Tables S1 to S9).

All table values are generated from the frozen data and result files and the v6 manuscript.
S8 embeds a reader-facing copy of STROBE_checklist_v6.md; S9 reports the 2014 rest-of-industry contrast excluding BE, FR, NL.
Writes build_additional_file_v6_check.json with assertion results.
Exit code 0 only if every assertion passes.
"""
import csv
import io
import json
import os
import re
import statistics as st
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
S1DIR = os.path.join(os.path.dirname(BASE), "阶段1-Eurostat缺勤时长行业")
S2DIR = os.path.join(os.path.dirname(BASE), "阶段2-Eurostat缺勤时长行业")

PANEL_CSV = os.path.join(S2DIR, "absence_industry_panel.csv")
RES2_JSON = os.path.join(S2DIR, "results_stage2.json")
ADD_JSON = os.path.join(S2DIR, "results_v02_addendum.json")
U1_JSON = os.path.join(BASE, "upgrade_U1_partial_bounds.json")
U2_JSON = os.path.join(BASE, "upgrade_U2_burden_conversion.json")
U7_JSON = os.path.join(BASE, "upgrade_U7_flag_rest_sensitivity.json")
MANU = os.path.join(BASE, "Manuscript_en_v6_InjuryEpidemiology.md")
STROBE = os.path.join(BASE, "STROBE_checklist_v6.md")
CACHE24 = os.path.join(S1DIR, "_cache", "hsw_n2_04_NR_all_2024.json")
OUT_MD = os.path.join(BASE, "Additional_file_1_InjuryEpidemiology_v6.md")
OUT_JSON = os.path.join(BASE, "build_additional_file_v6_check.json")

BANDS = ["D4-6", "D7-13", "D14-20", "D21-M1", "M1-3", "M3-6", "D_GE183_PI"]
LONG = ["D21-M1", "M1-3", "M3-6", "D_GE183_PI"]
NACE_ORDER = list("ABCDEFGHIJKLMNOPQRSTU")

checks = []
fails = []


def check(cond, msg):
    checks.append({"name": msg, "pass": bool(cond)})
    if not cond:
        fails.append(msg)


def f2(x):
    return f"{x:.2f}"


def fsigned(x):
    return f"{x:+.2f}"


def fnum(x):
    if x is None:
        return ""
    if abs(x - round(x)) < 1e-9:
        return f"{int(round(x)):,}"
    return f"{x:,.2f}"


def fdays(x):
    return f"{x:,.2f}"


def fpval(p):
    if p is None:
        return "—"
    if p < 0.0001:
        return "<0.0001"
    return f"{p:.6f}"


def fq(q):
    if q is None:
        return "—"
    return f"{q:.4f}"


def ci_txt(ci):
    return f"{ci[0]:.2f} to {ci[1]:.2f}"


def md_table(headers, rows):
    out = []
    out.append("| " + " | ".join(headers) + " |")
    out.append("|" + "|".join(["---"] * len(headers)) + "|")
    for r in rows:
        out.append("| " + " | ".join(str(c) for c in r) + " |")
    return "\n".join(out)


# ---------------------------------------------------------------- load inputs
panel = list(csv.DictReader(io.open(PANEL_CSV, encoding="utf-8-sig")))
res2 = json.load(io.open(RES2_JSON, encoding="utf-8"))
add = json.load(io.open(ADD_JSON, encoding="utf-8"))
u1 = json.load(io.open(U1_JSON, encoding="utf-8"))
u2 = json.load(io.open(U2_JSON, encoding="utf-8"))
u7 = json.load(io.open(U7_JSON, encoding="utf-8"))
manu = io.open(MANU, encoding="utf-8").read()
strobe = io.open(STROBE, encoding="utf-8").read()

check(len(panel) == 1342, f"panel rows {len(panel)} != 1342")
check(res2["assertions"]["failed"] == 0, "stage2 assertions failed != 0")
check(add["assertions"]["failed"] == 0, "addendum assertions failed != 0")
check(all(a["pass"] for a in u1["assertions"]), "U1 assertions not all pass")
check(u2["assertions"]["failed"] == 0, "U2 assertions failed != 0")
check(u7["assertions"]["failed"] == 0, "U7 assertions failed != 0")

tot = {(r["year"], r["geo"]): r for r in panel if r["nace"] == "TOTAL"}
main14 = res2["national"]["2014"]["eligible"]
main24 = res2["national"]["2024"]["eligible"]
common = res2["national_change"]["common"]
union = sorted(set(main14) | set(main24))

# ---------------------------------------------------------------- Table S1
check(len(main14) == 18 and len(main24) == 18, "main sample sizes not 18/18")
check(len(common) == 15, f"common countries {len(common)} != 15")
check(len(union) == 21, f"union main-sample countries {len(union)} != 21")

s1_rows = []
for g in union:
    a = tot.get(("2014", g))
    b = tot.get(("2024", g))
    a_val = f2(float(a["share21"]) * 100) if (a and g in main14) else "—"
    b_val = f2(float(b["share21"]) * 100) if (b and g in main24) else "—"
    a_flag = ("b" if a["flag_b_country"] == "1" else "no") if (a and g in main14) else "—"
    b_flag = ("b" if b["flag_b_country"] == "1" else "no") if (b and g in main24) else "—"
    s1_rows.append([g, a_val, a_flag, b_val, b_flag, "yes" if g in common else "no"])

flag14_main = sorted([g for g in main14 if tot[("2014", g)]["flag_b_country"] == "1"])
check(flag14_main == ["BE", "FR", "NL"], f"2014 main-sample break-flagged {flag14_main}")
for token in ["0.77", "78.72", "23.80", "76.01", "27.12", "27.55", "63.02"]:
    check(token in manu, f"S1 spot value missing from manuscript: {token}")

s1_md = "\n".join([
    "## Supplementary Table S1. Country-level long-term absence share (share21, %) in the 2014 and 2024 main samples, with break-flag and paired-sample markers",
    "",
    md_table(["Country", "2014 share21 (%)", "2014 break flag", "2024 share21 (%)", "2024 break flag", "Paired in both years (n = 15)"], s1_rows),
    "",
    "Note. Country-level TOTAL rows from Eurostat ESAW hsw_n2_04; share21 = sum of the four long duration bands (D21-M1, M1-3, M3-6, D_GE183_PI) divided by the seven-band sum (sum7). Main sample = country-year with coverage ratio (sum7/D_GE4) at least 0.90. \"b\" = 2014 break-in-series flag; no flag was present in 2024. \"Paired\" marks the 15 countries in the main sample in both years. — = not in the main sample for that year. The 21 countries shown are the union of the 18 countries in the 2014 main sample and the 18 countries in the 2024 main sample.",
])

# ---------------------------------------------------------------- Table S2
s2_rows = []
chg_vals = []
unflagged_chg = []
for g in sorted(common):
    a = float(tot[("2014", g)]["share21"]) * 100
    b = float(tot[("2024", g)]["share21"]) * 100
    c = b - a
    chg_vals.append(c)
    flag = tot[("2014", g)]["flag_b_country"] == "1"
    if not flag:
        unflagged_chg.append(c)
    s2_rows.append([g, f2(a), f2(b), fsigned(c), "b" if flag else "no"])

med_chg = st.median(chg_vals)
med_unflagged = st.median(unflagged_chg)
n_up = sum(1 for c in chg_vals if c > 0)
n_down = sum(1 for c in chg_vals if c < 0)
check(round(med_chg, 2) == 1.34, f"median paired change {med_chg:.4f} != 1.34")
check(round(med_unflagged, 2) == 0.50, f"unflagged median change {med_unflagged:.4f} != 0.50")
check(n_up == 9 and n_down == 6, f"up/down {n_up}/{n_down} != 9/6")
check(round(min(chg_vals), 2) == -7.45 and round(max(chg_vals), 2) == 7.46, "paired change range mismatch")
check(round(med_chg, 2) == round(res2["national_change"]["all"]["median"], 2), "S2 median differs from stage2 all median")
check(round(med_unflagged, 2) == round(res2["national_change"]["unflagged"]["median"], 2), "S2 unflagged median differs from stage2")

s2_md = "\n".join([
    "## Supplementary Table S2. Country-level paired change in long-term absence share, 2014 to 2024 (15 common countries)",
    "",
    md_table(["Country", "2014 share21 (%)", "2024 share21 (%)", "Change (pp)", "2014 break flag"], s2_rows),
    "",
    f"Note. Change = 2024 share21 minus 2014 share21 in the same country, in percentage points. Under the main specification excluding the three 2014 break-flagged countries (BE, FR, NL; n = 12), the median change was {fsigned(med_unflagged)} pp (6 increased, 6 decreased; bootstrap 95% CI −2.80 to 1.58; Wilcoxon p = 0.4802). In the sensitivity analysis including all 15 common countries, the median change was {fsigned(med_chg)} pp (9 increased, 6 decreased; bootstrap 95% CI −2.43 to 3.33; Wilcoxon p = 0.6496; Supplementary Table S4).",
])

# ---------------------------------------------------------------- Table S3
s3_rows = []
for y in ["2014", "2024"]:
    for x in u1["out_of_main_countries"][y]:
        point = "undefined" if x["share21"] is None else f2(x["share21"] * 100)
        s3_rows.append([
            y, x["geo"], f"{x['cov']:.4f}", point,
            f2(x["lb"] * 100), f2(x["ub"] * 100), f2(x["width"] * 100),
            fnum(x["residual_n"]), fnum(x["sum7"]), fnum(x["long4"]),
        ])
check(len(u1["out_of_main_countries"]["2014"]) == 13, "U1 out-of-main 2014 count != 13")
check(len(u1["out_of_main_countries"]["2024"]) == 12, "U1 out-of-main 2024 count != 12")
check(len(s3_rows) == 25, f"S3 rows {len(s3_rows)} != 25")
for tok in ["23.95", "79.15", "21.90", "76.36", "48.09", "25.35", "78.40", "53.99", "51.86", "0.35"]:
    check(tok in manu, f"S3 spot value missing from manuscript: {tok}")

s3_md = "\n".join([
    "## Supplementary Table S3. Partial identification bounds for countries outside the main sample",
    "",
    md_table(["Year", "Country", "Coverage ratio", "Point share21 (%)", "Lower bound (%)", "Upper bound (%)", "Width (pp)", "Residual n", "sum7", "long4"], s3_rows),
    "",
    "Note. Countries with valid data but country TOTAL coverage ratio (sum7/D_GE4) below 0.90 (compared at four decimals), shown for 2014 and 2024. Lower bound = long4/(sum7 + residual_n); upper bound = (long4 + residual_n)/(sum7 + residual_n); width = residual_n/(sum7 + residual_n) in percentage points. When sum7 = 0 the point share is undefined and the bounds span 0 to 100%. Bounds are worst-case partial identification bounds, not confidence intervals. Source: upgrade_U1_partial_bounds.json.",
])

# ---------------------------------------------------------------- Table S4
s4_rows_a = []
for label, key in [("Excluding 2014 break-flagged (BE, FR, NL) — main specification", "unflagged"), ("All common countries — sensitivity", "all"), ("TOTAL denominator (sensitivity)", "total_denom")]:
    r = res2["national_change"][key]
    s4_rows_a.append([
        label, r["n"], fsigned(r["median"]), ci_txt(r["ci95"]),
        fpval(r["wilcoxon"]["p_two_sided"]), fpval(r["permutation"]["p_two_sided"]),
        fpval(r["permutation_median"]["p_two_sided"]), fpval(r["sign_test"]["p_two_sided"]),
    ])
check(len(s4_rows_a) == 3, "S4 Panel A rows != 3")


def contrast_rows(year):
    rows = []
    for nace in NACE_ORDER:
        block = add["rest_contrast"][str(year)][nace]
        r = block["rest"]
        label = nace if block["reportable_n_ge10"] else f"{nace} (not reportable)"
        rows.append([
            label, r["n"], fsigned(r["median"]),
            fpval(r["wilcoxon"]["p_two_sided"]), fpval(r["permutation"]["p_two_sided"]),
            fpval(r["permutation_median"]["p_two_sided"]), fpval(r["sign_test"]["p_two_sided"]),
            fq(r["q_wilcoxon_bh"]), fq(r["q_perm_median_bh"]),
        ])
    return rows


s4_rows_b = contrast_rows(2024)
s4_rows_c = contrast_rows(2014)
check(len(s4_rows_b) == 21, "S4 Panel B rows != 21")
check(len(s4_rows_c) == 21, "S4 Panel C rows != 21")
check("0.0169" in manu, "S4 2024 B BH q missing from manuscript")
check("0.0073" in manu, "S4 2014 BH q missing from manuscript")

s4_rows_d = []
for nace in NACE_ORDER:
    block = add["unified_change"][nace]
    r = block["all"]
    label = nace if r["reportable_n_ge10"] else f"{nace} (not reportable)"
    s4_rows_d.append([
        label, r["n"], fsigned(r["median"]),
        fpval(r["wilcoxon"]["p_two_sided"]), fpval(r["permutation"]["p_two_sided"]),
        fpval(r["permutation_median"]["p_two_sided"]), fpval(r["sign_test"]["p_two_sided"]),
        fq(r["q_wilcoxon_bh"]), fq(r["q_perm_median_bh"]),
    ])
check(len(s4_rows_d) == 21, "S4 Panel D rows != 21")

s4_md = "\n".join([
    "## Supplementary Table S4. Sign-flip permutation and exact sign tests for national and sector-level contrasts and paired changes",
    "",
    "Panel A. National paired change 2014 to 2024 (share21, percentage points)",
    "",
    md_table(["Group", "n", "Median", "Bootstrap 95% CI", "Wilcoxon p", "Permutation mean p", "Permutation median p", "Exact sign test p"], s4_rows_a),
    "",
    "Panel B. Rest-of-industry contrast tests, 2024 (percentage points)",
    "",
    md_table(["NACE section", "n", "Median", "Wilcoxon p", "Permutation mean p", "Permutation median p", "Exact sign test p", "BH q (Wilcoxon)", "BH q (permutation median)"], s4_rows_b),
    "",
    "Panel C. Rest-of-industry contrast tests, 2014 (percentage points)",
    "",
    md_table(["NACE section", "n", "Median", "Wilcoxon p", "Permutation mean p", "Permutation median p", "Exact sign test p", "BH q (Wilcoxon)", "BH q (permutation median)"], s4_rows_c),
    "",
    "Panel D. Unified-sample sector-level paired change tests, 2014 to 2024 (exploratory; percentage points)",
    "",
    md_table(["NACE section", "n", "Median change", "Wilcoxon p", "Permutation mean p", "Permutation median p", "Exact sign test p", "BH q (Wilcoxon)", "BH q (permutation median)"], s4_rows_d),
    "",
    "Note. Wilcoxon signed-rank test (normal approximation with tie correction, two-sided) is the primary test in the main text; sign-flip permutation tests (20,000 permutations) on the mean and median and the exact two-sided sign test are secondary checks. BH q values are computed across reportable sections only; T (2014 cross-section, n = 8) and T and U (unified paired change, n = 8) are not reportable and are outside the multiplicity family. Rest-of-industry contrast = section share21 minus pooled share21 of the other 20 sections in the same country-year. Panel D uses the unified sample rule (both-year country TOTAL and section coverage at least 0.90; excludes AT, EL, RO, SI and SK). Sources: results_stage2.json (national_change) and results_v02_addendum.json (rest_contrast, unified_change).",
])

# ---------------------------------------------------------------- Table S5
s5_rows_a = []
s5_rows_b = []
for nace in NACE_ORDER:
    block = add["unified_change"][nace]
    r = block["all"]
    u = block["unflagged"]
    suffix = "" if r["reportable_n_ge10"] else " (not reportable)"
    s5_rows_a.append([
        nace + suffix, r["n"], fsigned(r["median"]), f"{fsigned(r['q1'])} to {fsigned(r['q3'])}",
        ci_txt(r["ci95"]), f"{r['n_above']}/{r['n_below']}",
        fpval(r["wilcoxon"]["p_two_sided"]), fq(r["q_wilcoxon_bh"]), fq(r["q_perm_median_bh"]),
    ])
    s5_rows_b.append([
        nace + suffix, u["n"], fsigned(u["median"]), f"{u['n_above']}/{u['n_below']}",
        block["old_stats"]["n"], fsigned(block["old_stats"]["median"]),
        fsigned(block["delta_median_vs_old"]), "yes" if block["sign_flip_vs_old"] else "no",
    ])
check(len(s5_rows_a) == 21 and len(s5_rows_b) == 21, "S5 row counts != 21")
summary = add["unified_change"]["_summary"]
check(len(summary["reportable_sections"]) == 19, "S5 reportable sections != 19")
check(summary["bh_wilcoxon_lt_05"] == [] and summary["bh_perm_median_lt_05"] == [], "S5 BH significant sections not empty")
check(round(add["unified_change"]["K"]["all"]["median"], 2) == 4.77, "S5 K median != 4.77")
check(round(add["unified_change"]["N"]["all"]["median"], 2) == 2.89, "S5 N median != 2.89")
check(round(add["unified_change"]["N"]["all"]["q_wilcoxon_bh"], 4) == 0.5762, "S5 N BH q != 0.5762")
check(round(add["unified_change"]["A"]["all"]["q_wilcoxon_bh"], 4) == 0.9250, "S5 A BH q != 0.9250")
check(round(add["unified_change"]["N"]["unflagged"]["median"], 2) == 3.22, "S5 N unflagged median != 3.22")
check(summary["sign_flips_vs_old"] == ["E", "J", "P"], f"S5 sign flips {summary['sign_flips_vs_old']}")
check(summary["all_dropped_countries"] == ["AT", "EL", "RO", "SI", "SK"], "S5 dropped countries mismatch")
for tok in ["+4.77", "+2.89", "0.5762", "+3.22"]:
    check(tok in manu, f"S5 spot value missing from manuscript: {tok}")

s5_md = "\n".join([
    "## Supplementary Table S5. Sector-level paired change in long-term absence share, 2014 to 2024, unified sample rule and old-rule comparison",
    "",
    "Panel A. Unified sample rule, all common countries (percentage points)",
    "",
    md_table(["NACE section", "n", "Median change", "Q1 to Q3", "Bootstrap 95% CI", "Up/Down", "Wilcoxon p", "BH q (Wilcoxon)", "BH q (permutation median)"], s5_rows_a),
    "",
    "Panel B. Excluding 2014 break-flagged countries and comparison with the earlier sample rule (percentage points)",
    "",
    md_table(["NACE section", "Unflagged n", "Unflagged median", "Up/Down", "Old-rule n", "Old-rule median", "Unified minus old (pp)", "Sign flip vs old"], s5_rows_b),
    "",
    "Note. The unified sample rule requires the country TOTAL coverage ratio and the section coverage ratio to be at least 0.90 in both years; it excludes AT, EL, RO, SI and SK (dropped countries by section: " + ", ".join(f"{k}: {','.join(v)}" for k, v in sorted({n: add['unified_change'][n]['dropped_countries'] for n in NACE_ORDER if add['unified_change'][n]['dropped_countries']}.items())) + "). Nineteen sections (A to S) are reportable; T and U have n = 8 and are outside the multiplicity family. No reportable section had a BH q below 0.05 (smallest q = 0.5762 for N; 0.9250 for all other reportable sections). The bootstrap 95% CI excluded zero only for K (+4.77; n = 15; CI 0.54 to 11.56; p = 0.2805) and N (+2.89; n = 14; CI 0.42 to 6.37; p = 0.0303). After excluding the 2014 break-flagged countries, N remained the largest positive median change (+3.22; n = 11; 9 up, 2 down). Relative to the earlier sample rule, median change sign flipped in E, J and P; in the unified-sample flag-exclusion sensitivity sign flipped in A (+0.26 to −0.87) and H (+0.15 to −0.18). Sector-level change is a secondary exploratory outcome and does not support a trend claim.",
])

# ---------------------------------------------------------------- Table S6
s6_rows = []
for r in u2["section_table_rows"]:
    lo = r["lower"]
    mid = r["midpoint"]
    s6_rows.append([
        r["year"], r["nace"], r["n"], f2(r["share21_median"] * 100),
        f"{fdays(lo['days_per_100_sum7_median'])} ({fdays(lo['days_per_100_sum7_q1'])} to {fdays(lo['days_per_100_sum7_q3'])})",
        f"{fdays(mid['days_per_100_sum7_median'])} ({fdays(mid['days_per_100_sum7_q1'])} to {fdays(mid['days_per_100_sum7_q3'])})",
        f"{r['mid_over_lower_days_per_100']:.3f}",
        f2(lo["long_share_days_median"] * 100), f2(mid["long_share_days_median"] * 100),
    ])
check(len(s6_rows) == 41, f"S6 rows {len(s6_rows)} != 41")
check(sum(1 for r in u2["section_table_rows"] if r["year"] == 2014) == 20, "S6 2014 rows != 20")
check(sum(1 for r in u2["section_table_rows"] if r["year"] == 2024) == 21, "S6 2024 rows != 21")
lookup = {(r["year"], r["nace"]): r for r in u2["section_table_rows"]}
check(abs(lookup[(2024, "B")]["midpoint"]["days_per_100_sum7_median"] - 5225.96) < 0.005, "S6 2024 B midpoint != 5225.96")
check(abs(lookup[(2024, "I")]["midpoint"]["days_per_100_sum7_median"] - 3472.12) < 0.005, "S6 2024 I midpoint != 3472.12")
check(abs(lookup[(2014, "U")]["midpoint"]["days_per_100_sum7_median"] - 4654.32) < 0.005, "S6 2014 U midpoint != 4654.32")
check(abs(lookup[(2014, "A")]["midpoint"]["days_per_100_sum7_median"] - 4379.34) < 0.005, "S6 2014 A midpoint != 4379.34")
check(abs(lookup[(2024, "B")]["midpoint"]["long_share_days_median"] * 100 - 93.15) < 0.005, "S6 2024 B long share != 93.15")
check(abs(lookup[(2024, "I")]["midpoint"]["long_share_days_median"] * 100 - 81.44) < 0.005, "S6 2024 I long share != 81.44")
s6_md_early = md_table(["Year", "NACE section", "n", "share21 median (%)", "Lower-bound days per 100 (IQR)", "Midpoint days per 100 (IQR)", "Midpoint/lower ratio", "Long-term day share, lower (%)", "Long-term day share, midpoint (%)"], s6_rows)
check("5,225.96" in s6_md_early, "S6 table string missing 5,225.96")
check("3,472.12" in s6_md_early, "S6 table string missing 3,472.12")
check("4,654.32" in s6_md_early, "S6 table string missing 4,654.32")
check("4,379.34" in s6_md_early, "S6 table string missing 4,379.34")

s6_md = "\n".join([
    "## Supplementary Table S6. Sector-level estimated days lost per 100 accidents under lower-bound and midpoint schemes, 2014 and 2024",
    "",
    md_table(["Year", "NACE section", "n", "share21 median (%)", "Lower-bound days per 100 (IQR)", "Midpoint days per 100 (IQR)", "Midpoint/lower ratio", "Long-term day share, lower (%)", "Long-term day share, midpoint (%)"], s6_rows),
    "",
    "Note. Each of the seven duration-band counts was multiplied by a days value and summed. Lower-bound scheme days: 4, 7, 14, 21, 32, 92 and 183 for D4-6, D7-13, D14-20, D21-M1, M1-3, M3-6 and D_GE183_PI; midpoint scheme: 5, 10, 17, 26, 61, 137 and 183. The lower-bound scheme is a prespecified mapping, not the lower endpoint of each band: M1-3 and M3-6 take 32 and 92 days rather than the 31-day and 91-day band lower edges. One month was taken as 30 days and the open-ended band was set to 183 days in both schemes. Calendar days were used without a 5/7 working-day conversion or monetary valuation. Estimates are medians across eligible country-section rows, expressed per 100 seven-band recorded accidents; IQR, interquartile range; n = number of contributing countries. 2014 has 20 reportable sections (section T n = 8 is not reportable and not listed); 2024 has all 21 sections reportable. Source: upgrade_U2_burden_conversion.json.",
])

# ---------------------------------------------------------------- Table S7 (recompute from 2024 cache, same rule as stage2)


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
    return V, cats


d24 = json.load(io.open(CACHE24, encoding="utf-8"))
V24, cats24 = unpack(d24)
nace_lab24 = {k: d24["dimension"]["nace_r2"]["category"]["label"][k] for k in cats24["nace_r2"]}
twod = sorted([n for n in nace_lab24 if len(n) == 3])
good24 = set(res2["national"]["2024"]["eligible"])
tw = []
for n in twod:
    vals = []
    for g in sorted(good24):
        dge = V24.get(("A", n, "D_GE4", "NR", g, "2024"))
        bs = sum(V24.get(("A", n, b, "NR", g, "2024"), 0.0) or 0.0 for b in BANDS)
        lon = sum(V24.get(("A", n, b, "NR", g, "2024"), 0.0) or 0.0 for b in LONG)
        if dge and bs and bs / dge >= 0.90 and dge >= 20:
            vals.append(lon / bs)
    if len(vals) >= 10:
        tw.append({"nace": n, "label": nace_lab24[n], "n": len(vals), "median_share21": round(st.median(vals), 4)})
tw_sorted = sorted(tw, key=lambda x: -x["median_share21"])
tw_expl = res2["twod_exploratory_2024"]
check(len(twod) == tw_expl["codes_total"] == 90, f"two-digit total codes {len(twod)} != 90")
check(len(tw) == tw_expl["codes_reportable"] == 65, f"two-digit reportable codes {len(tw)} != 65")
check([(x["nace"], x["n"], x["median_share21"]) for x in tw_sorted[:5]] ==
      [(x["nace"], x["n"], x["median_share21"]) for x in tw_expl["top5_median_share21"]], "two-digit top5 mismatch")
check(sorted((x["nace"], x["n"], x["median_share21"]) for x in tw_sorted[-5:]) ==
      sorted((x["nace"], x["n"], x["median_share21"]) for x in tw_expl["bottom5_median_share21"]), "two-digit bottom5 mismatch")
check(round(tw_sorted[-1]["median_share21"], 4) == tw_expl["median_range"][0], "two-digit min median mismatch")
check(round(tw_sorted[0]["median_share21"], 4) == tw_expl["median_range"][1], "two-digit max median mismatch")
for tok in ["56.05", "55.42", "54.16", "53.78", "53.62", "38.55", "36.92", "36.82", "32.21", "31.11", "65 of 90"]:
    check(tok in manu, f"S7 spot value missing from manuscript: {tok}")

s7_rows = []
for i, r in enumerate(tw_sorted, 1):
    s7_rows.append([i, r["nace"], r["label"], r["n"], f2(r["median_share21"] * 100)])
check(len(s7_rows) == 65, f"S7 rows {len(s7_rows)} != 65")

s7_md = "\n".join([
    "## Supplementary Table S7. Exploratory two-digit NACE results, 2024",
    "",
    md_table(["Rank", "NACE code", "Description", "n countries", "Median share21 (%)"], s7_rows),
    "",
    "Note. Exploratory analysis of 2024 two-digit NACE codes (NACE Rev.2), outside the main conclusions. Eligibility: country-year in the 2024 main sample (country TOTAL coverage at least 0.90), code coverage ratio (seven-band sum/D_GE4) at least 0.90, code D_GE4 at least 20, and at least 10 countries; 65 of 90 two-digit codes were reportable. Median share21 ranged from 31.11% (H51 air transport) to 56.05% (A02 forestry and logging). Top five: A02 56.05% (n = 15), F42 55.42% (n = 18), L68 54.16% (n = 12), A01 53.78% (n = 17), R93 53.62% (n = 14). Bottom five: N78 38.55% (n = 15), I56 36.92% (n = 18), Q88 36.82% (n = 15), M75 32.21% (n = 11), H51 31.11% (n = 11). Computed from the Eurostat ESAW two-digit table hsw_n2_04_NR_all_2024.json under the same eligibility rule and cross-checked against results_stage2.json (twod_exploratory_2024).",
])

# ---------------------------------------------------------------- Table S8 (STROBE)
strobe_lines = strobe.splitlines()
check(strobe_lines[0].startswith("# STROBE checklist"), "STROBE checklist title line missing")
strobe_body = "\n".join(strobe_lines[1:]).lstrip("\n")
strobe_rows = [ln for ln in strobe_body.splitlines() if ln.startswith("|")]
check(len(strobe_rows) >= 36, "STROBE table not embedded correctly")
check("| 6b |" in strobe_body and "| 22 |" in strobe_body, "STROBE rows 6b/22 missing")
# reader-facing cleanup of the embedded STROBE metadata (no table cell changed)
strobe_body = re.sub(
    r"Corresponds to `Manuscript_en_v6_InjuryEpidemiology\.md` \([^)]*\)",
    "Corresponds to the line-numbered main text",
    strobe_body)
strobe_body = strobe_body.replace("reference [22] of the v6 manuscript", "reference [22] of the manuscript")
strobe_body = strobe_body.replace("by the number reconciliation and gate checks.", "by the number reconciliation checks.")
strobe_body = re.sub(
    r"Anchors refer to `Manuscript_en_v6_InjuryEpidemiology\.md` \([^)]*\)\. Line numbers are checked by `verify_strobe_v6\.py`\.",
    "Anchors refer to line numbers of the main text.",
    strobe_body)
for bad in ["Manuscript_en_", "verify_strobe_", "gate checks", "v5", "v6"]:
    check(bad not in strobe_body, f"embedded STROBE still has internal marker: {bad}")
s8_md = "\n".join([
    "## Supplementary Table S8. STROBE checklist (Additional file 1)",
    "",
    strobe_body,
])

# ---------------------------------------------------------------- Table S9 (v3 P1-A)
u7s = u7["summary"]
ps = u7["per_section"]
check(u7s["n_reportable_primary"] == 20 and u7s["n_reportable_sensitivity"] == 20,
      "S9 reportable sections not 20/20")
check(len(ps) == 21, "S9 per_section not 21")
s9_rows = []
for nace in NACE_ORDER:
    p = ps[nace]["primary"]
    s = ps[nace]["excluded_2014_flag"]
    label = nace if s["reportable"] else f"{nace} (not reportable)"
    p_q = "—" if p["q_wilcoxon_bh"] is None else fq(p["q_wilcoxon_bh"])
    s_q = "—" if s["q_wilcoxon_bh"] is None else fq(s["q_wilcoxon_bh"])
    if ps[nace]["q_lt_05_primary"] != ps[nace]["q_lt_05_sensitivity"]:
        qchg = "loses q<0.05" if ps[nace]["q_lt_05_primary"] else "gains q<0.05"
    else:
        qchg = "—"
    signchg = "yes" if ps[nace]["sign_change"] else "no"
    s9_rows.append([
        label, p["n"], fsigned(p["median"]), p_q, s["n"], fsigned(s["median"]),
        ci_txt(s["ci95"]), fpval(s["wilcoxon"]["p_two_sided"]), s_q,
        fsigned(ps[nace]["delta_median_pp"]), qchg, signchg,
    ])
check(len(s9_rows) == 21, f"S9 rows {len(s9_rows)} != 21")
s9m = {r[0]: r for r in s9_rows}
check(s9m["A"][1] == 17 and s9m["A"][2] == "+8.21" and s9m["A"][4] == 14 and s9m["A"][5] == "+8.28"
      and s9m["A"][6] == "6.24 to 14.75" and s9m["A"][8] == "0.0098",
      "S9 A row values mismatch: " + repr(s9m.get("A")))
check(s9m["I"][5] == "-7.88" and s9m["I"][8] == "0.0098", "S9 I row mismatch: " + repr(s9m.get("I")))
check(s9m["H"][8] == "0.0549" and s9m["H"][10] == "loses q<0.05", "S9 H q status mismatch: " + repr(s9m.get("H")))
check(s9m["R"][8] == "0.0306" and s9m["R"][10] == "gains q<0.05", "S9 R q status mismatch: " + repr(s9m.get("R")))
check(s9m["U"][4] == 10 and s9m["U"][5] == "+9.97" and s9m["U"][9] == "+2.96", "S9 U row mismatch: " + repr(s9m.get("U")))
check(s9m["J"][11] == "yes" and s9m["P"][11] == "yes" and s9m["A"][11] == "no", "S9 sign change markers mismatch")
check(s9m["T (not reportable)"][4] == 6 and s9m["T (not reportable)"][8] == "—", "S9 T row mismatch")
check(u7s["spearman_section_medians"] == 0.982, "S9 summary spearman != 0.982")
for tok in ["0.9820", "+0.85", "+0.94", "Supplementary Table S9"]:
    check(tok in manu, f"S9 spot value missing from manuscript: {tok}")

s9_md = "\n".join([
    "## Supplementary Table S9. 2014 rest-of-industry contrast excluding the 2014 break-flagged countries (BE, FR, NL), with bootstrap 95% CIs and BH q",
    "",
    md_table(["NACE section", "Primary n", "Primary median (pp)", "Primary BH q", "Excl. n", "Excl. median (pp)", "Excl. bootstrap 95% CI", "Excl. Wilcoxon p", "Excl. BH q", "Median change (pp)", "BH q < 0.05 change", "Sign change"], s9_rows),
    "",
    "Note. 2014 rest-of-industry contrast = section share21 minus the pooled share21 of the remaining 20 one-digit sections in the same country-year (percentage points), under the 2014 main-sample eligibility rule (country TOTAL and section coverage at least 0.90) after excluding the 2014 break-flagged countries BE, FR and NL. Primary columns repeat the main 2014 cross-section. Excluded columns recompute the contrast without BE, FR and NL. Bootstrap 95% CI from 2,000 country resamples (seed 20261225). Wilcoxon signed-rank test two-sided (normal approximation with tie correction). BH q computed across the 20 reportable sections (n ≥ 10 after exclusion; section T has n = 6 and is outside the multiplicity family). Across the 20 reportable sections the median of section medians changed from +0.94 to +0.85 percentage points (Spearman 0.9820); the bootstrap 95% CI excluded zero for A, B, F, H and R (positive) and C, G, I and N (negative); BH q < 0.05 for A, B, F, G, I, N and R; section H lost and section R gained q < 0.05 status; median sign changed only in J (+0.35 to −0.06) and P (−0.11 to +1.33). Source: upgrade_U7_flag_rest_sensitivity.json.",
])

# ---------------------------------------------------------------- assemble
header = """# Additional file 1. Supplementary tables (Injury Epidemiology submission)

> This file contains Supplementary Tables S1 to S9, including the STROBE checklist as Table S8. Main text tables are Tables 1 to 6 and main figures are Figures 1 to 5.
> Sources: aggregated Eurostat ESAW hsw_n2_04 statistics for 2014 and 2024 and derived analysis files (absence_industry_panel.csv, 1,342 rows; results_stage2.json; results_v02_addendum.json; upgrade_U1_partial_bounds.json; upgrade_U2_burden_conversion.json; upgrade_U7_flag_rest_sensitivity.json; the 2024 two-digit NACE file hsw_n2_04_NR_all_2024.json). Derived data, analysis scripts, result files and the dated analysis plan (docs/analysis_plan.md) are available in the public repository https://github.com/wangchengxuanjunhui/eurostat-esaw-absence-duration-industry.
> Definitions: share21 = long4 / sum7, where long4 = D21-M1 + M1-3 + M3-6 + D_GE183_PI and sum7 is the sum of the seven duration bands D4-6, D7-13, D14-20, D21-M1, M1-3, M3-6 and D_GE183_PI. Coverage ratio = sum7 / D_GE4. Main sample: country-year coverage at least 0.90. Rest-of-industry contrast = section share21 minus the pooled share21 of the other 20 sections in the same country-year. 2014 break-in-series flag = b. All values are proportions of recorded non-fatal accidents, not incidence rates or individual risks; the analysis is descriptive and ecological.

"""
body = "\n\n".join([header.rstrip("\n"), s1_md, s2_md, s3_md, s4_md, s5_md, s6_md, s7_md, s8_md, s9_md]) + "\n"
io.open(OUT_MD, "w", encoding="utf-8", newline="\n").write(body)

payload = {
    "output": os.path.basename(OUT_MD),
    "characters": len(body),
    "lines": len(body.splitlines()),
    "tables": 9,
    "checks": len(checks),
    "failed": len(fails),
    "fails": fails,
    "notes": {
        "S1_rows": len(s1_rows),
        "S2_rows": len(s2_rows),
        "S3_rows": len(s3_rows),
        "S4_panel_rows": [len(s4_rows_a), len(s4_rows_b), len(s4_rows_c), len(s4_rows_d)],
        "S5_panel_rows": [len(s5_rows_a), len(s5_rows_b)],
        "S6_rows": len(s6_rows),
        "S7_rows": len(s7_rows),
        "S7_codes_reportable": len(tw),
        "S7_median_range": [round(tw_sorted[-1]["median_share21"] * 100, 2), round(tw_sorted[0]["median_share21"] * 100, 2)],
        "S9_rows": len(s9_rows),
    },
    "verdict": "PASS" if not fails else "FAIL",
}
json.dump(payload, io.open(OUT_JSON, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

print(f"assertions: {len(checks)}, failed: {len(fails)}")
if fails:
    for f in fails:
        print("FAIL:", f)
    sys.exit(1)
print(f"wrote {OUT_MD}: {len(body)} chars, {len(body.splitlines())} lines")
print("rows S1-S8:", len(s1_rows), len(s2_rows), len(s3_rows), len(s4_rows_d), len(s5_rows_a), len(s6_rows), len(s7_rows))
print("VERDICT PASS")
