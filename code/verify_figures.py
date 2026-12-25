# -*- coding: utf-8 -*-
"""Verify figures, source CSVs and figure-source registration for round-013 stage 3."""
import csv
import json
import os

BASE = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线"
S2 = os.path.join(BASE, "阶段2-Eurostat缺勤时长行业")
S3 = os.path.join(BASE, "阶段3-Eurostat缺勤时长行业")
FIG = os.path.dirname(os.path.abspath(__file__))

with open(os.path.join(S2, "results_stage2.json"), encoding="utf-8") as fh:
    R = json.load(fh)
with open(os.path.join(S3, "Manuscript_draft_v0.1.md"), encoding="utf-8") as fh:
    MS = fh.read()

checks = []


def check(cond, msg):
    checks.append({"ok": bool(cond), "msg": msg})
    if not cond:
        print("FAIL:", msg)


for base in ["Figure1_sample_and_completeness", "Figure2_national_share21", "Figure3_national_change",
             "Figure4_sector_share21_2024", "Figure5_sector_contrast"]:
    for ext in [".png", ".tif"]:
        p = os.path.join(FIG, base + ext)
        check(os.path.exists(p) and os.path.getsize(p) > 50000, f"{base}{ext} exists and >50KB")

rows = list(csv.DictReader(open(os.path.join(FIG, "Figure1_source.csv"), encoding="utf-8-sig")))
check(len(rows) == 31, "Figure1 source 31 countries")
r14 = R["national"]["2014"]["unspecified"]["among_all_countries"]["median"]
check(abs(sum(float(x["unspecified_share_2014_pct"]) for x in rows if x["unspecified_share_2014_pct"]) > 0), "Figure1 has data")

rows = list(csv.DictReader(open(os.path.join(FIG, "Figure2_source.csv"), encoding="utf-8-sig")))
check(len(rows) == 21, "Figure2 source 21 union countries")
union = set(R["national"]["2014"]["eligible"]) | set(R["national"]["2024"]["eligible"])
for r in rows:
    check(r["country"] in union, f"Figure2 union country {r['country']}")
check({r["country"] for r in rows if r["paired"] == "1"} == set(R["national_change"]["common"]), "Figure2 15 paired countries")
check({r["country"] for r in rows if r["flag_2014"] == "1"} == set(R["national"]["2014"]["flag_b_eligible"]), "Figure2 3 flagged countries")

rows = list(csv.DictReader(open(os.path.join(FIG, "Figure3_source.csv"), encoding="utf-8-sig")))
check(len(rows) == 15, "Figure3 source 15 countries")
for r in rows:
    g = r["country"]
    check("| %s " % g in MS, f"Figure3 country {g} in Table 3B")

rows = list(csv.DictReader(open(os.path.join(FIG, "Figure4_source.csv"), encoding="utf-8-sig")))
check(len(rows) == 21, "Figure4 source 21 sections")
for r in rows:
    x = R["sections"][r["sector"]]["2024"]
    check(int(r["n"]) == x["n_eligible"], f"Figure4 n {r['sector']}")
    check(abs(float(r["share21_median_pct"]) - x["share21"]["median"] * 100) < 1e-6, f"Figure4 median {r['sector']}")
    check(abs(float(r["share21_q1_pct"]) - x["share21"]["q1"] * 100) < 1e-6, f"Figure4 q1 {r['sector']}")
    check(abs(float(r["share21_q3_pct"]) - x["share21"]["q3"] * 100) < 1e-6, f"Figure4 q3 {r['sector']}")
    check(abs(float(r["contrast_median_pp"]) - x["contrast"]["median"]) < 1e-6, f"Figure4 contrast {r['sector']}")

rows = list(csv.DictReader(open(os.path.join(FIG, "Figure5_source.csv"), encoding="utf-8-sig")))
check(len(rows) == 21, "Figure5 source 21 sections")
check(sum(1 for r in rows if r["common_reportable"] == "1") == 20, "Figure5 20 common reportable sections")
for r in rows:
    x24 = R["sections"][r["sector"]]["2024"]["contrast"]
    x14 = R["sections"][r["sector"]]["2014"]["contrast"]
    check(abs(float(r["contrast_2024_median"]) - x24["median"]) < 1e-6, f"Figure5 2024 median {r['sector']}")
    check(abs(float(r["contrast_2024_ci_low"]) - x24["ci95"][0]) < 1e-6, f"Figure5 2024 ci low {r['sector']}")
    check(abs(float(r["contrast_2014_median"]) - x14["median"]) < 1e-6, f"Figure5 2014 median {r['sector']}")

# manuscript figure legends reference the right source files
for i in range(1, 6):
    check(f"Figure{i}_source.csv" in MS, f"Figure{i} source referenced in manuscript legend")

# figure_sources.json and figure_captions.md checks
check(os.path.exists(os.path.join(FIG, "figure_sources.json")), "figure_sources.json exists")
check(os.path.exists(os.path.join(FIG, "figure_captions.md")), "figure_captions.md exists")

n_checks = len(checks)
n_fail = sum(1 for c in checks if not c["ok"])
out = {"n_checks": n_checks, "failures": n_fail, "checks": checks}
with open(os.path.join(FIG, "verify_figures.json"), "w", encoding="utf-8") as fh:
    json.dump(out, fh, ensure_ascii=False, indent=1)
print(f"checks={n_checks} failures={n_fail}")
raise SystemExit(1 if n_fail else 0)
