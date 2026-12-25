# -*- coding: utf-8 -*-
"""Independent number verification for Manuscript_draft_v0.3.md (round-013 candidate 1).

1) Regenerates every v0.2 table row (Tables 4-8) from results_v02_addendum.json and
   results_stage2.json and requires the exact strings in the manuscript.
2) Independently recomputes the rest-of-industry contrast medians, the unified change
   medians and the national medians from absence_industry_panel.csv.
3) Checks structure (abstract words, keywords, tables, figures, references, citation order,
   self-citations) and text anchors for the v0.2 revisions.
Exit code 0 only if no failures.
"""
import csv
import json
import os
import re
import statistics as st

BASE = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线"
S2 = os.path.join(BASE, "阶段2-Eurostat缺勤时长行业")
S3 = os.path.join(BASE, "阶段3-Eurostat缺勤时长行业")
MS = os.path.join(S3, "Manuscript_draft_v0.3.md")

with open(MS, encoding="utf-8") as fh:
    T = fh.read()
with open(os.path.join(S2, "results_stage2.json"), encoding="utf-8") as fh:
    R = json.load(fh)
with open(os.path.join(S2, "results_v02_addendum.json"), encoding="utf-8") as fh:
    A = json.load(fh)

ROWS = []
with open(os.path.join(S2, "absence_industry_panel.csv"), encoding="utf-8-sig") as fh:
    for r in csv.DictReader(fh):
        ROWS.append(r)

FAILS = []
NCHECK = [0]


def need(cond, msg):
    NCHECK[0] += 1
    if not cond:
        FAILS.append(msg)


def pct(x):
    return f"{x * 100:.2f}"


def sgn(x):
    return f"{x:+.2f}"


def qv(q):
    return "—" if q is None else f"{q:.4f}"


def ci_pp(a):
    lo, hi = a[0], a[1]
    if lo < 0 or hi < 0:
        return f"{lo:.2f} to {hi:.2f}"
    return f"{lo:.2f}–{hi:.2f}"


def median_q(seq):
    xs = sorted(seq)
    if len(xs) == 1:
        return xs[0], xs[0], xs[0]
    q = st.quantiles(xs, n=4, method="inclusive")
    return st.median(xs), q[0], q[2]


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
    return sum((u - mx) * (v - my) for u, v in zip(rx, ry)) / (
        (sum((u - mx) ** 2 for u in rx) * sum((v - my) ** 2 for v in ry)) ** 0.5)


# ----------------------------------------------------------- structure checks
abstract = T.split("## Abstract")[1].split("**Keywords:**")[0]
abs_clean = re.sub(r"\*\*(Purpose|Methods|Results|Conclusions):\*\*", "", abstract)
abstract_words = len(abs_clean.split())
need(abstract_words <= 400, f"abstract words {abstract_words}")
kw = T.split("**Keywords:**")[1].split("\n")[0]
need(len([k for k in kw.split(";") if k.strip()]) == 6, "6 keywords")
need(len(re.findall(r"^### Table ", T, flags=re.M)) == 10, "10 tables")
need(len(re.findall(r"^\*\*Figure \d+\.", T, flags=re.M)) == 5, "5 figure legends")
ref_entries = re.findall(r"^\[(\d+)\] ", T, flags=re.M)
need(len(ref_entries) == 21 and ref_entries == [str(i) for i in range(1, 22)], "21 numbered references")
need(T.count("中国安全科学学报, 20") == 3, "3 journal self-citations")
body = T.split("## References")[0]
cited = sorted({int(x) for x in re.findall(r"\[(\d+(?:,\s*\d+)*)\]", body) for x in x.split(",")})
need(cited == list(range(1, 22)), f"all 21 refs cited in body: {cited}")
seen = []
for m in re.finditer(r"\[(\d+(?:,\s*\d+)*)\]", body):
    for x in m.group(1).split(","):
        n = int(x)
        if n not in seen:
            seen.append(n)
need(seen == list(range(1, 22)), f"citation first-appearance order: {seen}")

# ----------------------------------------------------------- Tables 4 / 5 from JSON
S = R["sections"]
RC = A["rest_contrast"]
SEC = list("ABCDEFGHIJKLMNOPQRSTU")
SN = {"A": "A Agriculture, forestry and fishing", "B": "B Mining and quarrying", "C": "C Manufacturing",
      "D": "D Electricity, gas, steam and air conditioning", "E": "E Water supply, sewerage, waste management",
      "F": "F Construction", "G": "G Wholesale and retail trade", "H": "H Transportation and storage",
      "I": "I Accommodation and food service", "J": "J Information and communication",
      "K": "K Financial and insurance activities", "L": "L Real estate activities",
      "M": "M Professional, scientific and technical", "N": "N Administrative and support services",
      "O": "O Public administration and defence", "P": "P Education", "Q": "Q Human health and social work",
      "R": "R Arts, entertainment and recreation", "S": "S Other service activities",
      "T": "T Households as employers", "U": "U Extraterritorial organisations"}

# Table 3 (v0.2 single-primary-test layout)
NC = R["national_change"]
for lab, key in [("All common countries", "all"),
                 ("Excluding 2014 break-flagged (BE, FR, NL)", "unflagged"),
                 ("TOTAL denominator (sensitivity)", "total_denom")]:
    x = NC[key]
    row = (f"| {lab} | {x['n']} | {sgn(x['median'])} | {x['q1']:.2f} | {x['q3']:.2f} | {ci_pp(x['ci95'][:2])} | "
           f"{x['n_above']}/{x['n_below']}/{x['n_equal']} | {x['wilcoxon']['p_two_sided']:.4f} | "
           f"{sgn(x['min'][1])} ({x['min'][0]}) | {sgn(x['max'][1])} ({x['max'][0]}) |")
    need(row in T, f"T3 {key}")

for yr, tbl in [("2024", "T4"), ("2014", "T5")]:
    for s in SEC:
        if yr == "2014" and s == "T":
            continue
        x = S[s][yr]
        sh = x["share21"]
        rest = RC[yr][s]["rest"]
        old = RC[yr][s]["old"]
        row = (f"| {SN[s]} | {x['n_eligible']} | {pct(sh['median'])} ({pct(sh['q1'])}–{pct(sh['q3'])}) | "
               f"{sgn(rest['median'])} ({ci_pp(rest['ci95'][:2])}) | {sgn(old['median'])} ({ci_pp(old['ci95'][:2])}) | "
               f"{rest['n_above']}/{rest['n_below']} | {qv(rest.get('q_wilcoxon_bh'))} |")
        need(row in T, f"{tbl} {s}")

# ----------------------------------------------------------- Table 6 from JSON
UC = A["unified_change"]
for s in SEC:
    v = UC[s]
    a = v["all"]
    u = v["unflagged"]
    o = v["old_stats"]
    flip = "yes" if v["sign_flip_vs_old"] else "no"
    row = (f"| {SN[s]} | {a['n']} | {sgn(a['median'])} | {a['q1']:.2f} | {a['q3']:.2f} | {ci_pp(a['ci95'][:2])} | "
           f"{a['n_above']}/{a['n_below']}/{a['n_equal']} | {a['wilcoxon']['p_two_sided']:.4f} | "
           f"{qv(a.get('q_wilcoxon_bh'))} | {u['n']} | {sgn(u['median'])} | {sgn(o['median'])} ({o['n']}) | {flip} |")
    need(row in T, f"T6 {s}")

# ----------------------------------------------------------- Table 7 from JSON
TS = R["threshold_sensitivity"]
TR = A["threshold_sensitivity_rest"]
for k, lab in [("080", "0.80"), ("085", "0.85"), ("090", "0.90 (main)"), ("095", "0.95")]:
    x = TS[k]
    ch = x["change_national"]
    tr = TR[k]
    row = (f"| {lab} | {x['2014']['national']['n_eligible']}/{x['2024']['national']['n_eligible']} | "
           f"{pct(x['2014']['national']['share21']['median'])}/{pct(x['2024']['national']['share21']['median'])} | "
           f"{x['2014']['sections']['n_reportable']}/{x['2024']['sections']['n_reportable']} | "
           f"{tr['2014']['spearman_vs_090_rest']:.4f}/{tr['2024']['spearman_vs_090_rest']:.4f} | "
           f"{ch['n']} | {sgn(ch['median_change_pp'])} | {sgn(ch['median_change_unflagged_pp'])} |")
    need(row in T, f"T7 {k}")

# ----------------------------------------------------------- Table 8 anchors from JSON
need("| Spearman correlation, rest vs conventional contrast medians | 0.9850 | 0.9961 |" in T, "T8F spearman")
need("| Median absolute difference between the two contrast medians, pp | 0.23 | 0.16 |" in T, "T8F abs diff")
need("| Rest contrast ranking Spearman vs 0.90 at thresholds 0.80/0.85/0.95 | 1.0000/1.0000/0.9805 | 1.0000/1.0000/0.9412 |" in T, "T8F thr spearman")
nat14 = A["outlier_sensitivity"]["national"]["2014"]["excl_LV_BG"]
nat24 = A["outlier_sensitivity"]["national"]["2024"]["excl_LV_BG"]
row_out = f"| Excluding LV and BG: national median (n) | {pct(nat14['median'])}% ({nat14['n']}) | {pct(nat24['median'])}% ({nat24['n']}) |"
need(row_out in T, "T8F outlier national row")
for s, exp in [("B", 11.18), ("T", 7.32), ("A", 6.85), ("I", -7.14), ("G", -4.40), ("Q", -2.93)]:
    need(abs(RC["2024"][s]["rest"]["median"] - exp) < 1e-9, f"rest median 2024 {s}")
need(RC["2024"]["_summary"]["spearman_old_vs_rest_median"] == 0.9961, "rest summary 2024 spearman")
need(RC["2014"]["_summary"]["spearman_old_vs_rest_median"] == 0.985, "rest summary 2014 spearman")
need(A["unified_change"]["_summary"]["all_dropped_countries"] == ["AT", "EL", "RO", "SI", "SK"], "unified dropped countries")
need(A["unified_change"]["_summary"]["sign_flips_vs_old"] == ["E", "J", "P"], "unified sign flips")

# ----------------------------------------------------------- independent recomputation from panel
TOT = {}
SEC_ROWS = {}
for r in ROWS:
    y = int(r["year"])
    if r["is_total"] == "1":
        TOT[(y, r["geo"])] = r
    else:
        SEC_ROWS.setdefault((y, r["geo"]), {})[r["nace"]] = r


def nrow(year, geo):
    return TOT[(year, geo)]


def rest_share(year, geo, sec):
    rows = SEC_ROWS[(year, geo)]
    s7 = sum(float(rows[k]["sum7"]) for k in rows if k != sec)
    l4 = sum(float(rows[k]["long4"]) for k in rows if k != sec)
    return l4 / s7


def rest_contrast_vals(year, sec):
    out = []
    for (y, geo), rows in SEC_ROWS.items():
        if y == year and sec in rows and rows[sec]["elig_090"] == "1":
            out.append(float(rows[sec]["share21"]) * 100 - rest_share(year, geo, sec) * 100)
    return out


for sec, expect in [("B", 11.18), ("T", 7.32), ("A", 6.85), ("L", 6.21), ("F", 6.13),
                    ("I", -7.14), ("G", -4.40), ("Q", -2.93), ("C", -2.14), ("N", -1.63)]:
    vals = rest_contrast_vals(2024, sec)
    mm, _, _ = median_q(vals)
    need(round(mm, 2) == expect, f"recompute rest contrast 2024 {sec}: {mm:.2f} vs {expect}")
for sec, expect in [("A", 8.21), ("B", 7.96), ("F", 5.52), ("I", -7.06), ("C", -3.91), ("G", -3.75)]:
    vals = rest_contrast_vals(2014, sec)
    mm, _, _ = median_q(vals)
    need(round(mm, 2) == expect, f"recompute rest contrast 2014 {sec}: {mm:.2f} vs {expect}")

# unified change recompute: countries with elig_090==1 in both years (same rule as cross-section)
for sec, expect_n, expect_med in [("K", 15, 4.77), ("N", 14, 2.89), ("J", 15, -2.87), ("D", 14, 3.08), ("E", 15, -0.53)]:
    diffs = []
    for (y, geo), rows in SEC_ROWS.items():
        if y == 2014 and sec in rows and rows[sec]["elig_090"] == "1":
            r24 = SEC_ROWS.get((2024, geo), {}).get(sec)
            if r24 is not None and r24["elig_090"] == "1":
                diffs.append((float(r24["share21"]) - float(rows[sec]["share21"])) * 100)
    mm, _, _ = median_q(diffs)
    need(len(diffs) == expect_n, f"unified n {sec}: {len(diffs)} vs {expect_n}")
    need(round(mm, 2) == expect_med, f"unified median {sec}: {mm:.2f} vs {expect_med}")

# national medians & LV/BG exclusion
for yr, exp_all, exp_ex in [(2014, 40.36, 40.36), (2024, 47.61, 46.99)]:
    elig = R["national"][str(yr)]["eligible"]
    vals = [float(nrow(yr, g)["share21"]) * 100 for g in elig]
    m, _, _ = median_q(vals)
    need(round(m, 2) == exp_all, f"recompute national median {yr}: {m:.2f}")
    vals2 = [float(nrow(yr, g)["share21"]) * 100 for g in elig if g not in ("LV", "BG")]
    m2, _, _ = median_q(vals2)
    need(round(m2, 2) == exp_ex, f"recompute national median excl LV/BG {yr}: {m2:.2f}")
    need(len(vals2) == (16 if yr == 2014 else 17), f"recompute n excl LV/BG {yr}")

# rest contrast Spearman vs old contrast, 2024 (independent recompute for all reportable sections)
old_med = []
rest_med = []
for s in SEC:
    if s not in RC["2024"] or s == "_summary":
        continue
    old_med.append(RC["2024"][s]["old"]["median"])
    rest_med.append(RC["2024"][s]["rest"]["median"])
rho = spearman(old_med, rest_med)
need(round(rho, 4) == 0.9961, f"recompute rest-vs-old spearman 2024: {rho:.4f}")

# 2014-2024 rest contrast median Spearman (20 common reportable)
ks = [s for s in SEC if s != "T"]
xs = [RC["2014"][s]["rest"]["median"] for s in ks]
ys = [RC["2024"][s]["rest"]["median"] for s in ks]
rho2 = spearman(xs, ys)
need(round(rho2, 4) == 0.8361, f"recompute rest contrast 2014-2024 spearman: {rho2:.4f}")

# LV 2014 numbers
lv = nrow(2014, "LV")
need(float(lv["sum7"]) == 1564.0 and float(lv["long4"]) == 12.0, "LV 2014 sum7/long4")
need(round(float(lv["share21"]) * 100, 2) == 0.77, "LV 2014 share21")

# ----------------------------------------------------------- key text anchors
anchors = [
    "31 European countries in 2014 and 30 in 2024",
    "40.36% in 2014 and 47.61% in 2024", "+1.34 percentage points", "95% CI -2.43 to 3.33",
    "p = 0.6496", "after excluding three break-flagged countries (n = 12)",
    "rest-of-industry contrast excluded zero for positive contrasts in eight sectors (mining +11.18, transport +7.32, agriculture +6.85)",
    "accommodation and food service -7.14, wholesale and retail trade -4.40, health and social work -2.93",
    "Rest-of-industry and conventional contrast medians correlated at 0.9961, with a median absolute difference of 0.16 points",
    "unified sector-change sample (19 reportable sectors), no sector change passed BH correction (minimum q = 0.5762)",
    "40.36% in 2014 (n = 16) and 46.99% in 2024 (n = 17)",
    "12 long-absence accidents among 1,564 recorded accidents with known duration",
    "Spearman 0.9961", "Spearman 0.9850", "Spearman 0.8361", "share21 medians was 0.6180",
    "0.9895 in 2014 and 0.9753 in 2024", "1.0000 at 0.80, 0.85 and 0.90 in both years, and 0.9805 in 2014 and 0.9412 in 2024 at 0.95",
    "0.5762", "0.9250", "K +4.77 points", "N +2.89", "J -2.87", "D +3.08",
    "After excluding the 2014 break-flagged countries within the unified sample", "+3.22 (n = 11; 9/2)",
    "was not registered in a public registry and is provided as supplementary material",
    "Supplementary Table S2", "statistics.quantiles, method = 'inclusive'",
    "0.6793 in 2014", "0.9599 in 2024", "44.08% and 41.92%",
    "0.00% (Q3 1.30%; maximum 9.33% in LV)", "0.00% (Q3 0.52%; maximum 7.02% in DK)",
    "6.21% (Q3 17.96%; maximum 100.00% in DE)", "0.84% (Q3 19.42%; maximum 100.00% in NO)",
    "5,165 cells", "1,903 non-zero rows (NSP)", "1,404 non-zero rows (UNK)",
    "59,872 in 2014 and 57,978 in 2024", "0.3777",
]
for a in anchors:
    need(a in T, "anchor: " + a)

# ----------------------------------------------------------- v0.3 repository-link assertions
REPO = "https://github.com/wangchengxuanjunhui/eurostat-esaw-absence-duration-industry"
LINES = T.splitlines()
need(T.count(REPO) == 2, "repo URL occurrences == 2")
need(REPO in LINES[152], "Data availability line carries repo URL")
need(REPO in LINES[154], "Code availability line carries repo URL")
need("will be inserted in the submission version" not in T, "no placeholder availability phrase")
need("public repository" in LINES[152], "Data availability mentions public repository")
need("**Data availability:**" in LINES[152] and "**Code availability:**" in LINES[154], "availability anchors")
need(len(LINES) == 505, f"line count {len(LINES)} != 505")

n_checks = NCHECK[0]
n_fails = len(FAILS)
out = {"n_checks": n_checks, "failures": n_fails, "fails": FAILS, "abstract_words": abstract_words,
       "references": len(ref_entries), "tables": len(re.findall(r"^### Table ", T, flags=re.M)),
       "self_citations": T.count("中国安全科学学报, 20")}
with open(os.path.join(S3, "check_numbers_v03_result.json"), "w", encoding="utf-8") as fh:
    json.dump(out, fh, ensure_ascii=False, indent=1)
print(f"checks={n_checks} failures={n_fails} abstract_words={abstract_words} references={len(ref_entries)} "
      f"journal_self_citations={T.count('中国安全科学学报, 20')}")
if FAILS:
    for x in FAILS:
        print("FAIL:", x)
    raise SystemExit(1)
print("FAILS 0")
