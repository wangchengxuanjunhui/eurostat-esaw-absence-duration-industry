# -*- coding: utf-8 -*-
"""Independent number verification for Manuscript_draft_v0.1.md (round-013 candidate 1).

1) Recomputes table rows and key text values from results_stage2.json and formats
   them exactly as the manuscript; every expected string must occur.
2) Independently recomputes key national and sector statistics from the raw panel
   CSV (absence_industry_panel.csv) and the EU27 aggregate from the stage-1 cache JSON.
3) Checks structure: abstract words, keywords, tables, figures, references,
   citation order and self-citation count.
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
CACHE = os.path.join(BASE, "阶段1-Eurostat缺勤时长行业", "_cache")
MS = os.path.join(S3, "Manuscript_draft_v0.1.md")

with open(MS, encoding="utf-8") as fh:
    T = fh.read()
with open(os.path.join(S2, "results_stage2.json"), encoding="utf-8") as fh:
    R = json.load(fh)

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


def f2(x):
    return f"{x:.2f}"


def sgn(x):
    return f"{x:+.2f}"


def pv(p):
    if p < 0.00005:
        return "<0.0001"
    return f"{p:.4f}"


def cirange(a):
    lo, hi = a[0], a[1]
    if lo < 0 or hi < 0:
        return f"{lo:.2f} to {hi:.2f}"
    return f"{lo:.2f}–{hi:.2f}"


def qv(q):
    return "—" if q is None else f"{q:.4f}"


def median_q(seq):
    xs = sorted(seq)
    if len(xs) == 1:
        return xs[0], xs[0], xs[0]
    q = st.quantiles(xs, n=4, method="inclusive")
    return st.median(xs), q[0], q[2]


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
# citation markers in body (before References)
body = T.split("## References")[0]
cited = sorted({int(x) for x in re.findall(r"\[(\d+(?:,\s*\d+)*)\]", body) for x in x.split(",")})
need(cited == list(range(1, 22)), f"all 21 refs cited in body: {cited}")
# first appearance order
seen = []
for m in re.finditer(r"\[(\d+(?:,\s*\d+)*)\]", body):
    for x in m.group(1).split(","):
        n = int(x)
        if n not in seen:
            seen.append(n)
need(seen == list(range(1, 22)), f"citation first-appearance order: {seen}")

# ----------------------------------------------------------- Table 1
N = R["national"]
TS = R["threshold_sensitivity"]
need("| Main sample (coverage ≥ 0.90) | 18 | 18 |" in T, "T1 main 18/18")
need("| Eligible at 0.80 | 23 | 23 |" in T, "T1 080")
need("| Eligible at 0.85 | 23 | 20 |" in T, "T1 085")
need("| Eligible at 0.95 | 15 | 16 |" in T, "T1 095")
need("| 2014 main sample (n = 18) | " + ", ".join(N["2014"]["eligible"]) + " |" in T, "T1 2014 eligible list")
need("| 2024 main sample (n = 18) | " + ", ".join(N["2024"]["eligible"]) + " |" in T, "T1 2024 eligible list")
need("| Common main sample in both years (n = 15) | " + ", ".join(R["national_change"]["common"]) + " |" in T, "T1 common")
for yr, key in [(2014, "2014"), (2024, "2024")]:
    m = N[key]["unspecified"]["among_eligible"]
    row = f"| {yr} main sample | {m['n']} | {pct(m['median'])}% | {pct(m['q1'])}% | {pct(m['q3'])}% | {pct(m['max'])}% | {m['max_country'][0]} | {m['gt_10']} |"
    need(row in T, "T1 unspecified main " + key)
    a = N[key]["unspecified"]["among_all_countries"]
    row = f"| {yr} all country-years | {a['n']} | {pct(a['median'])}% | {pct(a['q1'])}% | {pct(a['q3'])}% | {pct(a['max'])}% | {a['max_country'][0]} | — |"
    need(row in T, "T1 unspecified all " + key)

# ----------------------------------------------------------- Table 2 / 3 rows from JSON
def statrow(label, x):
    if "min" in x and "max" in x:
        mn = f"{pct(x['min'][1])} ({x['min'][0]})"
        mx = f"{pct(x['max'][1])} ({x['max'][0]})"
    else:
        mn = mx = "—"
    return (f"| {label} | {x['n']} | {pct(x['median'])} | {pct(x['q1'])} | {pct(x['q3'])} | {pct(x['mean'])} | "
            f"{cirange([x['ci95'][0]*100, x['ci95'][1]*100])} | {mn} | {mx} |")


NC = R["national_change"]
need(statrow("2014 main sample", N["2014"]["share21"]) in T, "T2 2014 main")
need(statrow("2014 excluding 2014 break-flagged (BE, FR, NL)", N["2014"]["share21_unflagged"]) in T, "T2 2014 unflagged")
need(statrow("2014 TOTAL denominator (sensitivity)", N["2014"]["share21_total_denom"]) in T, "T2 2014 total")
need(statrow("2024 main sample", N["2024"]["share21"]) in T, "T2 2024 main")
need(statrow("2024 TOTAL denominator (sensitivity)", N["2024"]["share21_total_denom"]) in T, "T2 2024 total")


def changerow(label, x):
    return (f"| {label} | {x['n']} | {sgn(x['median'])} | {f2(x['q1'])} | {f2(x['q3'])} | {cirange(x['ci95'][:2])} | "
            f"{x['n_above']}/{x['n_below']}/{x['n_equal']} | {pv(x['wilcoxon']['p_two_sided'])} | "
            f"{pv(x['permutation']['p_two_sided'])} | {pv(x['permutation_median']['p_two_sided'])} | "
            f"{pv(x['sign_test']['p_two_sided'])} | {sgn(x['min'][1])} ({x['min'][0]}) | {sgn(x['max'][1])} ({x['max'][0]}) |")


need(changerow("All common countries", NC["all"]) in T, "T3 all")
need(changerow("Excluding 2014 break-flagged (BE, FR, NL)", NC["unflagged"]) in T, "T3 unflagged")
need(changerow("TOTAL denominator (sensitivity)", NC["total_denom"]) in T, "T3 total")

# ----------------------------------------------------------- Table 4 / 5 / 6 rows from JSON
S = R["sections"]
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
for yr, tbl in [("2024", "T4"), ("2014", "T5")]:
    for s in SEC:
        if yr == "2014" and s == "T":
            continue
        x = S[s][yr]
        sh, c = x["share21"], x["contrast"]
        row = (f"| {SN[s]} | {x['n_eligible']} | {pct(sh['median'])} ({pct(sh['q1'])}–{pct(sh['q3'])}) | "
               f"{sgn(c['median'])} ({cirange(c['ci95'][:2])}) | {c['n_above']}/{c['n_below']} | "
               f"{qv(c.get('q_wilcoxon_bh'))} | {qv(c.get('q_perm_median_bh'))} |")
        need(row in T, f"{tbl} {s}")
for s in SEC:
    a = S[s]["change"]["all"]
    u = S[s]["change"]["unflagged"]
    flip = "yes" if S[s]["change"].get("median_sign_flip_unflagged") else "no"
    row = (f"| {SN[s]} | {a['n']} | {sgn(a['median'])} | {f2(a['q1'])} | {f2(a['q3'])} | {cirange(a['ci95'][:2])} | "
           f"{a['n_above']}/{a['n_below']}/{a['n_equal']} | {pv(a['wilcoxon']['p_two_sided'])} | "
           f"{qv(a.get('q_wilcoxon_bh'))} | {u['n']} | {sgn(u['median'])} | {flip} |")
    need(row in T, f"T6 {s}")

# ----------------------------------------------------------- Table 7 / 8 rows
for k, lab in [("080", "0.80"), ("085", "0.85"), ("090", "0.90 (main)"), ("095", "0.95")]:
    x = TS[k]
    ch = x["change_national"]
    row = (f"| {lab} | {x['2014']['national']['n_eligible']}/{x['2024']['national']['n_eligible']} | "
           f"{pct(x['2014']['national']['share21']['median'])}/{pct(x['2024']['national']['share21']['median'])} | "
           f"{x['2014']['sections']['n_reportable']}/{x['2024']['sections']['n_reportable']} | "
           f"{x['2014']['sections']['spearman_vs_090_contrast_median']:.4f}/{x['2024']['sections']['spearman_vs_090_contrast_median']:.4f} | "
           f"{ch['n']} | {sgn(ch['median_change_pp'])} | {sgn(ch['median_change_unflagged_pp'])} |")
    need(row in T, f"T7 {k}")

for key, lab in [("le_10", "10%"), ("le_20", "20%"), ("le_25", "25%")]:
    x = R["unspecified_sensitivity"]["national"][key]
    y = R["unspecified_sensitivity"]["section_2024"][key]
    row = (f"| {lab} | {x['2014']['n']} | {x['2024']['n']} | {pct(x['2014']['median_share21'])} | "
           f"{pct(x['2024']['median_share21'])} | {y['n_reportable']} |")
    need(row in T, f"T8 unspecified {key}")
TW = R["twod_exploratory_2024"]
need(f"| Two-digit NACE codes reportable / total | {TW['codes_reportable']} / {TW['codes_total']} |" in T, "T8 twod count")
for x in TW["top5_median_share21"]:
    need(f"{x['nace']} {x['median_share21']*100:.2f}% (n={x['n']})" in T, f"T8 top {x['nace']}")
for x in TW["bottom5_median_share21"]:
    need(f"{x['nace']} {x['median_share21']*100:.2f}% (n={x['n']})" in T, f"T8 bottom {x['nace']}")

# ----------------------------------------------------------- independent recomputation from panel
def nrow(year, geo):
    for r in ROWS:
        if r["nace"] == "TOTAL" and int(r["year"]) == year and r["geo"] == geo:
            return r
    return None


def median_share(year, countries):
    vals = [float(nrow(year, g)["share21"]) for g in countries]
    m, q1, q3 = median_q(vals)
    return m * 100, q1 * 100, q3 * 100


for yr, key in [(2014, "2014"), (2024, "2024")]:
    m, q1, q3 = median_share(yr, N[key]["eligible"])
    need(round(m, 2) == round(N[key]["share21"]["median"] * 100, 2) == (40.36 if yr == 2014 else 47.61), f"recompute median {yr}")
    need(round(q1, 2) == round(N[key]["share21"]["q1"] * 100, 2), f"recompute q1 {yr}")
    need(round(q3, 2) == round(N[key]["share21"]["q3"] * 100, 2), f"recompute q3 {yr}")
    need(f"{m:.2f}%" in T, f"median text {yr}")

common = NC["common"]
diffs = []
for g in common:
    diffs.append((float(nrow(2024, g)["share21"]) - float(nrow(2014, g)["share21"])) * 100)
md, dq1, dq3 = median_q(diffs)
need(round(md, 2) == 1.34, f"recompute common change median {md}")
need(sum(1 for d in diffs if d > 0) == 9 and sum(1 for d in diffs if d < 0) == 6, "recompute 9 up/6 down")
need("+1.34 percentage points" in T and "9 countries increased and 6 decreased" in T, "change text")
unflagged = [g for g in common if g not in ("BE", "FR", "NL")]
du = [(float(nrow(2024, g)["share21"]) - float(nrow(2014, g)["share21"])) * 100 for g in unflagged]
mdu, _, _ = median_q(du)
need(round(mdu, 2) == 0.50, f"recompute unflagged median {mdu}")
need("+0.50 points" in T and "6 countries increased and 6 decreased" in T, "unflagged text")

# sector contrast independent recompute for selected sections
def contrast_vals(year, sec):
    out = []
    for r in ROWS:
        if int(r["year"]) == year and r["nace"] == sec and int(r["elig_090"]) == 1:
            out.append(float(r["contrast_pp_090"]))
    return out


for sec, expect in [("B", 11.10), ("F", 5.06), ("I", -6.81), ("G", -3.92), ("Q", -2.58), ("L", 6.16), ("A", 6.59)]:
    vals = contrast_vals(2024, sec)
    mm, _, _ = median_q(vals)
    need(round(mm, 2) == expect, f"recompute contrast 2024 {sec}: {mm:.2f} vs {expect}")
for sec, expect in [("B", 7.96), ("I", -6.58), ("F", 4.79), ("A", 7.73)]:
    vals = contrast_vals(2014, sec)
    mm, _, _ = median_q(vals)
    need(round(mm, 2) == expect, f"recompute contrast 2014 {sec}: {mm:.2f} vs {expect}")

# CZ benchmark
cz = nrow(2014, "CZ")
need(round(float(cz["long4"]) / float(cz["sum7"]) * 100, 2) == 53.45, "CZ 2014 share21 recompute")
need(round(float(cz["long4"]) / float(cz["dge4"]) * 100, 2) == 23.95, "CZ 2014 long4/dge4 recompute")
need(round(float(cz["unspecified_share"]) * 100, 2) == 55.20, "CZ 2014 unspecified recompute")
need("23.95% rather than 53.45%" in T, "CZ benchmark text")
for yr, geo, exp in [(2014, "CZ", 55.20), (2024, "CZ", 54.46), (2024, "LV", 51.51), (2014, "DE", 100.00), (2024, "NO", 100.00)]:
    r = nrow(yr, geo)
    need(round(float(r["unspecified_share"]) * 100, 2) == exp, f"unspecified {geo} {yr}")

# EU27 from cache
def eu27():
    out = {}
    bands = ["D4-6", "D7-13", "D14-20", "D21-M1", "M1-3", "M3-6", "D_GE183_PI"]
    long4 = ["D21-M1", "M1-3", "M3-6", "D_GE183_PI"]
    order = ["freq", "nace_r2", "severity", "unit", "geo", "time"]
    for yr in (2014, 2024):
        d = json.load(open(os.path.join(CACHE, f"hsw_n2_04_NR_all_{yr}.json"), encoding="utf-8"))
        dims = d["dimension"]
        size = d["size"]
        idx = {k: dims[k]["category"]["index"] for k in order}
        vals = d["value"]

        def cell(nace, sev, geo, time):
            pos = 0
            pos = pos * size[0] + idx["freq"]["A"]
            pos = pos * size[1] + idx["nace_r2"][nace]
            pos = pos * size[2] + idx["severity"][sev]
            pos = pos * size[3] + idx["unit"]["NR"]
            pos = pos * size[4] + idx["geo"][geo]
            pos = pos * size[5] + idx["time"][time]
            return vals.get(str(pos)) or 0

        s7 = sum(cell("TOTAL", b, "EU27_2020", str(yr)) for b in bands)
        l4 = sum(cell("TOTAL", b, "EU27_2020", str(yr)) for b in long4)
        dge4 = cell("TOTAL", "D_GE4", "EU27_2020", str(yr))
        out[yr] = {"dge4": dge4, "sum7": s7, "cov": s7 / dge4, "share21": l4 / s7}
    return out


E = eu27()
need(E[2014]["dge4"] == 3031648 and E[2024]["dge4"] == 2780969, "EU27 D_GE4")
need(E[2014]["sum7"] == 2059348 and E[2024]["sum7"] == 2669432, "EU27 sum7")
need(round(E[2014]["cov"], 4) == 0.6793 and round(E[2024]["cov"], 4) == 0.9599, "EU27 coverage")
need(round(E[2014]["share21"], 4) == 0.4408 and round(E[2024]["share21"], 4) == 0.4192, "EU27 share21")
for s in ["| D_GE4 count | 3,031,648 | 2,780,969 |", "| Seven-band sum | 2,059,348 | 2,669,432 |",
          "| Coverage ratio | 0.6793 | 0.9599 |", "| share21 | 44.08% | 41.92% |"]:
    need(s in T, "EU27 table row " + s)

# ----------------------------------------------------------- key text anchors
anchors = [
    "40.36% in 2014 and 47.61% in 2024", "+1.34 percentage points", "95% CI -2.43 to 3.33",
    "p = 0.6496", "after excluding three break-flagged countries (n = 12)",
    "mining 59.30%", "agriculture and forestry 54.73%", "real estate 54.16%", "arts and recreation 52.91%",
    "construction 50.51%", "accommodation and food service 38.53%", "health and social work 42.43%",
    "wholesale and retail trade 43.66%", "manufacturing 44.65%", "administrative support 45.52%",
    "mining +11.10; agriculture +6.59; construction +5.06",
    "accommodation and food service -6.81; wholesale and retail trade -3.92; health and social work -2.58",
    "Spearman 0.8241", "0.6793 in 2014", "0.9599 in 2024", "44.08% and 41.92%",
    "0.00% (Q3 1.30%; maximum 9.33% in LV)", "0.00% (Q3 0.52%; maximum 7.02% in DK)",
    "6.21% (Q3 17.96%; maximum 100.00% in DE)", "0.84% (Q3 19.42%; maximum 100.00% in NO)",
    "5,165 cells", "1,903 non-zero rows (NSP)", "1,404 non-zero rows (UNK)",
    "59,872 in 2014 and 57,978 in 2024", "0.3777", "0.8241", "0.6180",
    "0.0169", "0.0029", "0.0078", "0.0251", "0.0154", "0.0194",
]
for a in anchors:
    need(a in T, "anchor: " + a)

n_checks = NCHECK[0]
n_fails = len(FAILS)
out = {"n_checks": n_checks, "failures": n_fails, "fails": FAILS, "abstract_words": abstract_words,
       "references": len(ref_entries), "tables": len(re.findall(r"^### Table ", T, flags=re.M)),
       "self_citations": T.count("中国安全科学学报, 20")}
with open(os.path.join(S3, "check_numbers_v01_result.json"), "w", encoding="utf-8") as fh:
    json.dump(out, fh, ensure_ascii=False, indent=1)
print(f"checks={n_checks} failures={n_fails} abstract_words={abstract_words} references={len(ref_entries)} journal_self_citations={T.count('中国安全科学学报, 20')}")
if FAILS:
    for x in FAILS:
        print("FAIL:", x)
    raise SystemExit(1)
print("FAILS 0")
