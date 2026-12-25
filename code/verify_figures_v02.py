# -*- coding: utf-8 -*-
"""Verify v0.2 Figure 4/5 images, source CSVs and metadata against Manuscript_draft_v0.2.md."""
import csv
import json
import math
import os
import re

from PIL import Image

BASE = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线"
S2 = os.path.join(BASE, "阶段2-Eurostat缺勤时长行业")
S3 = os.path.join(BASE, "阶段3-Eurostat缺勤时长行业")
FIG = os.path.dirname(os.path.abspath(__file__))

with open(os.path.join(S2, "results_stage2.json"), encoding="utf-8") as fh:
    R = json.load(fh)
with open(os.path.join(S2, "results_v02_addendum.json"), encoding="utf-8") as fh:
    ADD = json.load(fh)
RC = ADD["rest_contrast"]
with open(os.path.join(S3, "Manuscript_draft_v0.2.md"), encoding="utf-8") as fh:
    MS = fh.read()
MSL = MS.splitlines()

checks = []


def check(cond, msg):
    checks.append({"ok": bool(cond), "msg": msg})
    if not cond:
        print("FAIL:", msg)


def close(a, b, tol=1e-3):
    return abs(float(a) - float(b)) <= tol


SECTIONS = list("ABCDEFGHIJKLMNOPQRSTU")
CONV_RX = re.compile(r"^([+-]?[0-9.]+) \(([+-]?[0-9.]+)(?:\u2013| to )([+-]?[0-9.]+)\)$")
SHARE_RX = re.compile(r"^([0-9.]+) \(([0-9.]+)\u2013([0-9.]+)\)$")


def parse_table(header_prefix, n_expected):
    start = None
    for i, ln in enumerate(MSL):
        if ln.startswith(header_prefix):
            start = i
            break
    assert start is not None, header_prefix
    rows = {}
    i = start + 1
    while i < len(MSL):
        ln = MSL[i]
        if not ln.startswith("|"):
            if rows:
                break
            i += 1
            continue
        i += 1
        if "---" in ln or ln.startswith("| NACE"):
            continue
        parts = [p.strip() for p in ln.strip().strip("|").split("|")]
        if len(parts) < 7 or not re.match(r"^[A-U]\b", parts[0]):
            continue
        sec = parts[0].split()[0]
        rows[sec] = parts
    check(len(rows) == n_expected, f"{header_prefix} parsed {len(rows)} rows == {n_expected}")
    return rows


# ---------------- images
for base, min_w, min_h in [("Figure4_sector_share21_2024", 2000, 1800),
                           ("Figure5_sector_contrast", 2500, 1200)]:
    for ext, dpi_exp in [(".png", 300), (".tif", 600)]:
        p = os.path.join(FIG, base + ext)
        check(os.path.exists(p) and os.path.getsize(p) > 100000, f"{base}{ext} exists and >100KB")
        im = Image.open(p)
        check(im.size[0] >= min_w and im.size[1] >= min_h,
              f"{base}{ext} size {im.size} >= ({min_w},{min_h})")
        dpi = im.info.get("dpi", (0, 0))[0]
        check(abs(float(dpi) - dpi_exp) < 1.5, f"{base}{ext} dpi {dpi} ~ {dpi_exp}")
        check(im.mode in ("RGBA", "RGB"), f"{base}{ext} mode {im.mode}")

# ---------------- Figure4 source CSV vs JSON + Table 4
f4 = {r["sector"]: r for r in csv.DictReader(open(os.path.join(FIG, "Figure4_source.csv"), encoding="utf-8-sig"))}
check(list(f4.keys()) == SECTIONS, "Figure4 CSV has 21 sections in order")
t4 = parse_table("### Table 4.", 21)
for s in SECTIONS:
    x = R["sections"][s]["2024"]
    r24 = RC["2024"][s]["rest"]
    conv = x["contrast"]
    r = f4[s]
    check(int(r["n"]) == x["n_eligible"] == int(t4[s][1]), f"Fig4 n {s} csv/json/Table4 match")
    check(close(r["share21_median_pct"], x["share21"]["median"] * 100, 1e-4), f"Fig4 share median {s}")
    check(close(r["share21_q1_pct"], x["share21"]["q1"] * 100, 1e-4), f"Fig4 share q1 {s}")
    check(close(r["share21_q3_pct"], x["share21"]["q3"] * 100, 1e-4), f"Fig4 share q3 {s}")
    check(close(r["rest_contrast_median_pp"], r24["median"], 1e-4), f"Fig4 rest median {s}")
    check(close(r["rest_contrast_ci_low"], r24["ci95"][0], 1e-4), f"Fig4 rest ci low {s}")
    check(close(r["rest_contrast_ci_high"], r24["ci95"][1], 1e-4), f"Fig4 rest ci high {s}")
    check(close(r["conv_contrast_median_pp"], conv["median"], 1e-4), f"Fig4 conv median {s}")
    check(close(r["conv_contrast_ci_low"], conv["ci95"][0], 1e-4), f"Fig4 conv ci low {s}")
    check(close(r["conv_contrast_ci_high"], conv["ci95"][1], 1e-4), f"Fig4 conv ci high {s}")
    check(int(r["rest_n_above"]) == r24["n_above"] and int(r["rest_n_below"]) == r24["n_below"], f"Fig4 pos/neg {s}")
    check(close(r["rest_bh_q_wilcoxon"], r24["q_wilcoxon_bh"], 1e-4), f"Fig4 BH q {s}")
    # Table 4 parsed row
    p = t4[s]
    m = SHARE_RX.match(p[2])
    check(m is not None, f"Table4 share parsed {s}")
    if m:
        check(int(p[1]) == x["n_eligible"], f"Table4 n {s}")
        check(close(m.group(1), x["share21"]["median"] * 100, 0.006), f"Table4 share median {s}")
        check(close(m.group(2), x["share21"]["q1"] * 100, 0.006), f"Table4 share q1 {s}")
        check(close(m.group(3), x["share21"]["q3"] * 100, 0.006), f"Table4 share q3 {s}")
    m = CONV_RX.match(p[3])
    check(m is not None, f"Table4 rest contrast parsed {s}")
    if m:
        check(close(m.group(1), r24["median"], 0.006), f"Table4 rest median {s}")
        check(close(m.group(2), r24["ci95"][0], 0.006), f"Table4 rest ci low {s}")
        check(close(m.group(3), r24["ci95"][1], 0.006), f"Table4 rest ci high {s}")
    m = CONV_RX.match(p[4])
    check(m is not None, f"Table4 conv contrast parsed {s}")
    if m:
        check(close(m.group(1), conv["median"], 0.006), f"Table4 conv median {s}")
        check(close(m.group(2), conv["ci95"][0], 0.006), f"Table4 conv ci low {s}")
        check(close(m.group(3), conv["ci95"][1], 0.006), f"Table4 conv ci high {s}")
    check(p[5] == f"{r24['n_above']}/{r24['n_below']}", f"Table4 pos/neg {s}")
    check(close(p[6], r24["q_wilcoxon_bh"], 0.0006), f"Table4 BH q {s}")

# ---------------- Figure5 source CSV vs JSON + Tables 4/5
f5 = {r["sector"]: r for r in csv.DictReader(open(os.path.join(FIG, "Figure5_source.csv"), encoding="utf-8-sig"))}
check(list(f5.keys()) == SECTIONS, "Figure5 CSV has 21 sections in order")
t5 = parse_table("### Table 5.", 20)
for s in SECTIONS:
    r = f5[s]
    r24 = RC["2024"][s]["rest"]
    r14 = RC["2014"][s]["rest"]
    c24 = R["sections"][s]["2024"]["contrast"]
    c14 = R["sections"][s]["2014"]["contrast"]
    for key, val, tol in [
        ("rest_2024_median_pp", r24["median"], 1e-4), ("rest_2024_ci_low", r24["ci95"][0], 1e-4),
        ("rest_2024_ci_high", r24["ci95"][1], 1e-4), ("rest_2014_median_pp", r14["median"], 1e-4),
        ("rest_2014_ci_low", r14["ci95"][0], 1e-4), ("rest_2014_ci_high", r14["ci95"][1], 1e-4),
        ("rest_2024_bh_q_wilcoxon", r24["q_wilcoxon_bh"], 1e-4),
        ("conv_2024_median_pp", c24["median"], 1e-4), ("conv_2024_ci_low", c24["ci95"][0], 1e-4),
        ("conv_2024_ci_high", c24["ci95"][1], 1e-4), ("conv_2014_median_pp", c14["median"], 1e-4),
        ("conv_2014_ci_low", c14["ci95"][0], 1e-4), ("conv_2014_ci_high", c14["ci95"][1], 1e-4)]:
        check(close(r[key], val, tol), f"Fig5 {key} {s}")
    check(int(r["rest_2024_n_above"]) == r24["n_above"] and int(r["rest_2024_n_below"]) == r24["n_below"], f"Fig5 2024 pos/neg {s}")
    check(int(r["rest_2014_n_above"]) == r14["n_above"] and int(r["rest_2014_n_below"]) == r14["n_below"], f"Fig5 2014 pos/neg {s}")
    check(r["reportable_2014"] == ("1" if RC["2014"][s]["reportable_n_ge10"] else "0"), f"Fig5 reportable_2014 {s}")
    check(r["common_reportable"] == ("1" if s != "T" and RC["2014"][s]["reportable_n_ge10"] else "0"), f"Fig5 common_reportable {s}")

check(sum(1 for r in f5.values() if r["common_reportable"] == "1") == 20, "Figure5 20 common reportable sections")
common = [s for s in SECTIONS if f5[s]["common_reportable"] == "1"]
x14 = [float(f5[s]["rest_2014_median_pp"]) for s in common]
y24 = [float(f5[s]["rest_2024_median_pp"]) for s in common]


def rank(v):
    order = sorted(range(len(v)), key=lambda i: v[i])
    r = [0.0] * len(v)
    i = 0
    while i < len(v):
        j = i
        while j + 1 < len(v) and v[order[j + 1]] == v[order[i]]:
            j += 1
        avg = (i + j) / 2 + 1
        for k in range(i, j + 1):
            r[order[k]] = avg
        i = j + 1
    return r


rx, ry = rank(x14), rank(y24)
mx, my = sum(rx) / len(rx), sum(ry) / len(ry)
sp = sum((a - mx) * (b - my) for a, b in zip(rx, ry)) / math.sqrt(
    sum((a - mx) ** 2 for a in rx) * sum((b - my) ** 2 for b in ry))
check(abs(round(sp, 4) - 0.8361) < 1e-6, f"Spearman computed {sp:.6f} == 0.8361 (Table text)")
check("0.8361" in MS, "manuscript reports 0.8361")

# Table 5 (2014 reportable 20 rows) check against addendum rest and stage2
for s, p in t5.items():
    x = R["sections"][s]["2014"]
    r14 = RC["2014"][s]["rest"]
    conv = x["contrast"]
    check(s in RC["2014"] and RC["2014"][s]["reportable_n_ge10"], f"Table5 section reportable {s}")
    check(int(p[1]) == x["n_eligible"], f"Table5 n {s}")
    m = SHARE_RX.match(p[2])
    check(m is not None, f"Table5 share parsed {s}")
    if m:
        check(close(m.group(1), x["share21"]["median"] * 100, 0.006), f"Table5 share median {s}")
        check(close(m.group(2), x["share21"]["q1"] * 100, 0.006), f"Table5 share q1 {s}")
        check(close(m.group(3), x["share21"]["q3"] * 100, 0.006), f"Table5 share q3 {s}")
    m = CONV_RX.match(p[3])
    check(m is not None, f"Table5 rest parsed {s}")
    if m:
        check(close(m.group(1), r14["median"], 0.006), f"Table5 rest median {s}")
        check(close(m.group(2), r14["ci95"][0], 0.006), f"Table5 rest ci low {s}")
        check(close(m.group(3), r14["ci95"][1], 0.006), f"Table5 rest ci high {s}")
    m = CONV_RX.match(p[4])
    check(m is not None, f"Table5 conv parsed {s}")
    if m:
        check(close(m.group(1), conv["median"], 0.006), f"Table5 conv median {s}")
        check(close(m.group(2), conv["ci95"][0], 0.006), f"Table5 conv ci low {s}")
        check(close(m.group(3), conv["ci95"][1], 0.006), f"Table5 conv ci high {s}")
    check(p[5] == f"{r14['n_above']}/{r14['n_below']}", f"Table5 pos/neg {s}")
    check(close(p[6], r14["q_wilcoxon_bh"], 0.0006), f"Table5 BH q {s}")

# Table 5 T footnote
check("rest-of-industry contrast +15.87 pp (95% CI 4.56" in MS or "+15.87 pp (95% CI 4.56\u201322.29" in MS,
      "Table5 T footnote rest contrast present")
check(abs(RC["2014"]["T"]["rest"]["median"] - 15.87) < 1e-9, "T 2014 rest median 15.87")

# ---------------- captions and metadata
with open(os.path.join(FIG, "figure_captions.md"), encoding="utf-8") as fh:
    captions = fh.read()
for i in range(1, 6):
    legend = next(ln.strip() for ln in MSL if ln.startswith(f"**Figure {i}.**"))
    check(legend in captions, f"caption file contains v0.2 Figure {i} legend verbatim")
check("Manuscript_draft_v0.2" in captions, "caption header references v0.2")
with open(os.path.join(FIG, "figure_sources.json"), encoding="utf-8") as fh:
    meta = json.load(fh)
check(meta.get("manuscript") == "Manuscript_draft_v0.2.md", "figure_sources manuscript v0.2")
check(meta.get("script") == "figures/make_figures_v02.py", "figure_sources script")
check(meta.get("verify_script") == "figures/verify_figures_v02.py", "figure_sources verify script")
ids = [f["id"] for f in meta.get("figures", [])]
check(ids == ["Figure1", "Figure2", "Figure3", "Figure4", "Figure5"], "figure_sources five figures")
f5meta = meta["figures"][4]
check("0.8361" in f5meta.get("changed_in_v02", ""), "figure_sources Figure5 records 0.8361")
check("rest_contrast" in f5meta.get("values_from", ""), "figure_sources Figure5 rest_contrast source")
check(any("results_v02_addendum.json" in x for x in meta.get("data_sources", [])), "figure_sources lists addendum")

n_checks = len(checks)
n_fail = sum(1 for c in checks if not c["ok"])
out = {"n_checks": n_checks, "failures": n_fail, "checks": checks,
       "spearman_rest_2014_vs_2024": round(sp, 6)}
with open(os.path.join(FIG, "verify_figures_v02.json"), "w", encoding="utf-8") as fh:
    json.dump(out, fh, ensure_ascii=False, indent=1)
print(f"checks={n_checks} failures={n_fail} spearman={sp:.6f}")
raise SystemExit(1 if n_fail else 0)
