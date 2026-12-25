# -*- coding: utf-8 -*-
"""Build v0.2 supplementary files for round-013 candidate 1:
  - Table_S1_country_year_sector_v0.2.csv  (all eligible country-year-sector rows, with conventional and rest-of-industry contrasts)
  - Supplementary_tables_v0.2.md            (Table S2: full test results, secondary permutation and sign tests)
"""
import csv
import json
import os

BASE = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线"
S2 = os.path.join(BASE, "阶段2-Eurostat缺勤时长行业")
S3 = os.path.join(BASE, "阶段3-Eurostat缺勤时长行业")

ROWS = list(csv.DictReader(open(os.path.join(S2, "absence_industry_panel.csv"), encoding="utf-8-sig")))
R2 = json.load(open(os.path.join(S2, "results_stage2.json"), encoding="utf-8"))
A2 = json.load(open(os.path.join(S2, "results_v02_addendum.json"), encoding="utf-8"))

TOT = {}
SEC = {}
LABEL = {}
for r in ROWS:
    y = int(r["year"])
    if r["is_total"] == "1":
        TOT[(y, r["geo"])] = r
    else:
        SEC.setdefault((y, r["geo"]), {})[r["nace"]] = r
        LABEL[r["nace"]] = r["nace_label"]

# ---------------------------------------------------------------- Table S1 CSV
out_csv = os.path.join(S3, "Table_S1_country_year_sector_v0.2.csv")
rows_out = []
for (y, geo), secs in sorted(SEC.items()):
    for nace in sorted(secs):
        r = secs[nace]
        if r["elig_090"] != "1":
            continue
        others = [secs[k] for k in secs if k != nace]
        s7o = sum(float(o["sum7"]) for o in others)
        l4o = sum(float(o["long4"]) for o in others)
        rest_share = l4o / s7o if s7o > 0 else None
        rest_contrast = float(r["share21"]) * 100 - rest_share * 100 if rest_share is not None else None
        rows_out.append({
            "year": y, "geo": geo, "nace": nace, "nace_label": r["nace_label"],
            "sum7": r["sum7"], "long4": r["long4"],
            "share21_pct": round(float(r["share21"]) * 100, 4),
            "coverage_ratio": round(float(r["cov"]), 4),
            "conventional_contrast_pp": round(float(r["contrast_pp_090"]), 4),
            "rest_share21_pct": round(rest_share * 100, 4),
            "rest_contrast_pp": round(rest_contrast, 4),
            "flag_b_nace": r["flag_b_nace"],
        })
fields = ["year", "geo", "nace", "nace_label", "sum7", "long4", "share21_pct", "coverage_ratio",
          "conventional_contrast_pp", "rest_share21_pct", "rest_contrast_pp", "flag_b_nace"]
with open(out_csv, "w", encoding="utf-8-sig", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=fields)
    w.writeheader()
    w.writerows(rows_out)
print("wrote", out_csv, len(rows_out), "rows")

# ---------------------------------------------------------------- Table S2 md
SECN = list("ABCDEFGHIJKLMNOPQRSTU")
SN = {"A": "A Agriculture, forestry and fishing", "B": "B Mining and quarrying", "C": "C Manufacturing",
      "D": "D Electricity, gas, steam and air conditioning", "E": "E Water supply, sewerage, waste management",
      "F": "F Construction", "G": "G Wholesale and retail trade", "H": "H Transportation and storage",
      "I": "I Accommodation and food service", "J": "J Information and communication",
      "K": "K Financial and insurance activities", "L": "L Real estate activities",
      "M": "M Professional, scientific and technical", "N": "N Administrative and support services",
      "O": "O Public administration and defence", "P": "P Education", "Q": "Q Human health and social work",
      "R": "R Arts, entertainment and recreation", "S": "S Other service activities",
      "T": "T Households as employers", "U": "U Extraterritorial organisations"}


def pv(p):
    return f"{p:.6f}" if p >= 0.00005 else "<0.0001"


def qv(q):
    return "—" if q is None else f"{q:.4f}"


lines = ["# Supplementary tables v0.2 (round-013 candidate 1, Eurostat ESAW hsw_n2_04)",
         "",
         "Companion to `Manuscript_draft_v0.2.md`. Table S1 is a separate CSV file. Table S2 lists the full test "
         "results for the primary contrasts and paired changes, including the secondary sign-flip permutation and "
         "exact sign tests that are summarised in the main text.",
         "",
         "## Table S1. Country-year-sector eligible rows for 2014 and 2024",
         "",
         f"File: `Table_S1_country_year_sector_v0.2.csv` ({len(rows_out)} rows: "
         f"{sum(1 for r in rows_out if r['year'] == 2014)} in 2014 and {sum(1 for r in rows_out if r['year'] == 2024)} in 2024). "
         "Eligible rows are country-year-sectors with country TOTAL coverage ≥ 0.90 and section coverage ≥ 0.90. "
         "Columns: sum7, long4, share21_pct, coverage_ratio, conventional_contrast_pp (section share21 minus same "
         "country-year national share21), rest_share21_pct (pooled share21 of the other 20 sections in the same "
         "country-year), rest_contrast_pp (section share21 minus rest_share21_pct), flag_b_nace (2014 break flag).",
         "",
         "## Table S2. Test results for paired contrasts and paired changes",
         "",
         "### Panel A. National paired change 2014 to 2024 (share21, percentage points)",
         "",
         "| Group | n | Median | Bootstrap 95% CI | Wilcoxon p | Permutation mean p | Permutation median p | Sign test p |",
         "|---|---|---|---|---|---|---|---|"]
NC = R2["national_change"]
for lab, key in [("All common countries", "all"), ("Excluding 2014 break-flagged (BE, FR, NL)", "unflagged"),
                 ("TOTAL denominator (sensitivity)", "total_denom")]:
    x = NC[key]
    lines.append(f"| {lab} | {x['n']} | {x['median']:+.2f} | {x['ci95'][0]:.2f} to {x['ci95'][1]:.2f} | "
                 f"{pv(x['wilcoxon']['p_two_sided'])} | {pv(x['permutation']['p_two_sided'])} | "
                 f"{pv(x['permutation_median']['p_two_sided'])} | {pv(x['sign_test']['p_two_sided'])} |")

for yr in ("2024", "2014"):
    lines += ["", f"### Panel {'B' if yr == '2024' else 'C'}. Rest-of-industry contrast tests, {yr} (percentage points)",
              "", "| NACE section | n | Rest median | Wilcoxon p | Permutation mean p | Permutation median p | Sign test p | BH q (Wilcoxon) | BH q (permutation median) |",
              "|---|---|---|---|---|---|---|---|---|"]
    RC = A2["rest_contrast"][yr]
    for s in SECN:
        if s == "_summary" or (yr == "2014" and s == "T"):
            continue
        x = RC[s]["rest"]
        lines.append(f"| {SN[s]} | {x['n']} | {x['median']:+.2f} | {pv(x['wilcoxon']['p_two_sided'])} | "
                     f"{pv(x['permutation']['p_two_sided'])} | {pv(x['permutation_median']['p_two_sided'])} | "
                     f"{pv(x['sign_test']['p_two_sided'])} | {qv(x.get('q_wilcoxon_bh'))} | {qv(x.get('q_perm_median_bh'))} |")
    if yr == "2014":
        x = RC["T"]["rest"]
        lines.append(f"| {SN['T']} (not reportable) | {x['n']} | {x['median']:+.2f} | {pv(x['wilcoxon']['p_two_sided'])} | "
                     f"{pv(x['permutation']['p_two_sided'])} | {pv(x['permutation_median']['p_two_sided'])} | "
                     f"{pv(x['sign_test']['p_two_sided'])} | — | — |")

lines += ["", "### Panel D. Unified-sample sector-level paired change 2014 to 2024 (exploratory, percentage points)",
          "", "| NACE section | n | Median change | Wilcoxon p | Permutation mean p | Permutation median p | Sign test p | BH q (Wilcoxon) | BH q (permutation median) |",
          "|---|---|---|---|---|---|---|---|---|"]
for s in SECN:
    a = A2["unified_change"][s]["all"]
    lines.append(f"| {SN[s]} | {a['n']} | {a['median']:+.2f} | {pv(a['wilcoxon']['p_two_sided'])} | "
                 f"{pv(a['permutation']['p_two_sided'])} | {pv(a['permutation_median']['p_two_sided'])} | "
                 f"{pv(a['sign_test']['p_two_sided'])} | {qv(a.get('q_wilcoxon_bh'))} | {qv(a.get('q_perm_median_bh'))} |")

lines += ["", "Note. Bootstrap 95% CI from 2,000 country resamples (seed 20261225). Wilcoxon signed-rank normal "
          "approximation with tie correction; sign-flip permutation 20,000 draws; exact two-sided sign test. "
          "BH q computed across the reportable sections: 21 in 2024, 20 in 2014, and 19 under the unified change rule. "
          "The main text retains the Wilcoxon test and BH q as the primary paired test; the permutation and sign "
          "tests are secondary checks."]

out_md = os.path.join(S3, "Supplementary_tables_v0.2.md")
with open(out_md, "w", encoding="utf-8", newline="\n") as fh:
    fh.write("\n".join(lines) + "\n")
print("wrote", out_md, len(lines), "lines")
