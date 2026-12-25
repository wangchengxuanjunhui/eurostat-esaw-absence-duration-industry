# -*- coding: utf-8 -*-
"""Regenerate Figure 4 and Figure 5 (and source CSVs) for Manuscript_draft_v0.2.

v0.2 changes:
- Primary sector contrast is the rest-of-industry contrast
  (section share21 minus pooled share21 of the other 20 sections, same country-year),
  read from results_v02_addendum.json rest_contrast.
- Conventional contrast (against the national share21) is retained as secondary
  comparator in the source CSV only.
- Figure 5 Panel A shows rest-of-industry contrast median + bootstrap 95% CI for
  the 21 sections in 2024 (filled marker where the CI excludes zero).
- Figure 5 Panel B compares 2014 and 2024 rest-of-industry contrast medians for
  the 20 sections reportable in both years (2014 reportable: A-S and U; T excluded).
- Figure 4 itself is unchanged (share21 median/IQR and n by section in 2024),
  but its source CSV is rebuilt with the v0.2 Table 4 contrast columns.
"""
import csv
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

BASE = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线"
S2 = os.path.join(BASE, "阶段2-Eurostat缺勤时长行业")
S3 = os.path.join(BASE, "阶段3-Eurostat缺勤时长行业")
FIG = os.path.dirname(os.path.abspath(__file__))

with open(os.path.join(S2, "results_stage2.json"), encoding="utf-8") as fh:
    R = json.load(fh)
with open(os.path.join(S2, "results_v02_addendum.json"), encoding="utf-8") as fh:
    ADD = json.load(fh)
RC = ADD["rest_contrast"]

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 8,
    "axes.titlesize": 9,
    "axes.labelsize": 8,
    "xtick.labelsize": 7.5,
    "ytick.labelsize": 7.5,
    "legend.fontsize": 7,
    "figure.dpi": 120,
})

SECTIONS = list("ABCDEFGHIJKLMNOPQRSTU")
SN = {
    "A": "A Agriculture/forestry", "B": "B Mining", "C": "C Manufacturing",
    "D": "D Electricity/gas", "E": "E Water/waste", "F": "F Construction",
    "G": "G Wholesale/retail", "H": "H Transport/storage", "I": "I Accommodation/food",
    "J": "J Information/comm.", "K": "K Finance/insurance", "L": "L Real estate",
    "M": "M Professional/tech.", "N": "N Administrative", "O": "O Public admin",
    "P": "P Education", "Q": "Q Health/social", "R": "R Arts/recreation",
    "S": "S Other services", "T": "T Households", "U": "U Extraterritorial",
}
BLUE = "#2166ac"
ORANGE = "#d95f02"
GREY = "#8c8c8c"


def save(fig, name):
    fig.savefig(os.path.join(FIG, name + ".png"), dpi=300, bbox_inches="tight", facecolor="white")
    fig.savefig(os.path.join(FIG, name + ".tif"), dpi=600, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def write_csv(name, header, rows):
    with open(os.path.join(FIG, name), "w", encoding="utf-8-sig", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(header)
        w.writerows(rows)


def fmt(x, nd=4):
    return f"{float(x):.{nd}f}"


def rank(values):
    order = sorted(range(len(values)), key=lambda i: values[i])
    r = [0.0] * len(values)
    i = 0
    while i < len(values):
        j = i
        while j + 1 < len(values) and values[order[j + 1]] == values[order[i]]:
            j += 1
        avg = (i + j) / 2.0 + 1.0
        for k in range(i, j + 1):
            r[order[k]] = avg
        i = j + 1
    return r


def spearman(a, b):
    ra, rb = rank(a), rank(b)
    ma, mb = sum(ra) / len(ra), sum(rb) / len(rb)
    num = sum((x - ma) * (y - mb) for x, y in zip(ra, rb))
    den = (sum((x - ma) ** 2 for x in ra) * sum((y - mb) ** 2 for y in rb)) ** 0.5
    return num / den


COMMON_2014 = [s for s in SECTIONS if RC["2014"][s]["reportable_n_ge10"]]
SPEARMAN = spearman([RC["2014"][s]["rest"]["median"] for s in COMMON_2014],
                    [RC["2024"][s]["rest"]["median"] for s in COMMON_2014])
assert len(COMMON_2014) == 20, len(COMMON_2014)
assert abs(round(SPEARMAN, 4) - 0.8361) < 1e-4, SPEARMAN


# ------------------------------------------------------------------ Figure 4
def figure4():
    secs = sorted(SECTIONS, key=lambda s: -R["sections"][s]["2024"]["share21"]["median"])
    med = [R["sections"][s]["2024"]["share21"]["median"] * 100 for s in secs]
    q1 = [R["sections"][s]["2024"]["share21"]["q1"] * 100 for s in secs]
    q3 = [R["sections"][s]["2024"]["share21"]["q3"] * 100 for s in secs]
    ns = [R["sections"][s]["2024"]["n_eligible"] for s in secs]

    fig, axes = plt.subplots(2, 1, figsize=(8.4, 7.8), gridspec_kw={"height_ratios": [3.2, 1.6]})
    ax = axes[0]
    y = np.arange(len(secs))
    ax.barh(y, med, color=BLUE, height=0.66, alpha=0.88)
    ax.errorbar(med, y, xerr=[np.array(med) - np.array(q1), np.array(q3) - np.array(med)],
                fmt="none", ecolor="#333333", elinewidth=0.9, capsize=2.2)
    for i, s in enumerate(secs):
        ax.text(max(q3[i], med[i]) + 1.2, i, f"{med[i]:.2f}", va="center", fontsize=6.5, color="#333333")
    ax.axvline(R["national"]["2024"]["share21"]["median"] * 100, color=GREY, ls="--", lw=0.9,
               label="National median (47.61%)")
    ax.set_yticks(y)
    ax.set_yticklabels([SN[s] for s in secs], fontsize=7)
    ax.invert_yaxis()
    ax.set_xlim(0, 85)
    ax.set_xlabel("Long-term absence share in 2024 (median, IQR; %)")
    ax.set_title("A. Sector-level share21, 2024 (21 NACE sections)")
    ax.legend(loc="lower right", frameon=False)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    ax = axes[1]
    ax.barh(y, ns, color="#9ecae1", height=0.66)
    for i, s in enumerate(secs):
        ax.text(ns[i] + 0.25, i, str(ns[i]), va="center", fontsize=6.5)
    ax.set_yticks(y)
    ax.set_yticklabels(secs, fontsize=6.5)
    ax.invert_yaxis()
    ax.set_xlim(0, 22)
    ax.set_xlabel("Eligible countries (n)")
    ax.set_title("B. Country count by section")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    fig.tight_layout()
    save(fig, "Figure4_sector_share21_2024")

    rows = []
    for s in SECTIONS:
        x = R["sections"][s]["2024"]
        rest = RC["2024"][s]["rest"]
        conv = x["contrast"]
        rows.append([
            s, SN[s], x["n_eligible"],
            fmt(x["share21"]["median"] * 100), fmt(x["share21"]["q1"] * 100), fmt(x["share21"]["q3"] * 100),
            fmt(rest["median"]), fmt(rest["ci95"][0]), fmt(rest["ci95"][1]),
            fmt(conv["median"]), fmt(conv["ci95"][0]), fmt(conv["ci95"][1]),
            rest["n_above"], rest["n_below"], fmt(rest["q_wilcoxon_bh"]),
        ])
    write_csv("Figure4_source.csv",
              ["sector", "label", "n", "share21_median_pct", "share21_q1_pct", "share21_q3_pct",
               "rest_contrast_median_pp", "rest_contrast_ci_low", "rest_contrast_ci_high",
               "conv_contrast_median_pp", "conv_contrast_ci_low", "conv_contrast_ci_high",
               "rest_n_above", "rest_n_below", "rest_bh_q_wilcoxon"], rows)


# ------------------------------------------------------------------ Figure 5
def figure5():
    order = sorted(SECTIONS, key=lambda s: RC["2024"][s]["rest"]["median"])
    med = [RC["2024"][s]["rest"]["median"] for s in order]
    lo = [RC["2024"][s]["rest"]["ci95"][0] for s in order]
    hi = [RC["2024"][s]["rest"]["ci95"][1] for s in order]
    excl = [(lo[i] > 0 or hi[i] < 0) for i in range(len(order))]

    fig, axes = plt.subplots(1, 2, figsize=(9.8, 4.5), gridspec_kw={"width_ratios": [1.32, 1.0]})
    ax = axes[0]
    y = np.arange(len(order))
    for i, s in enumerate(order):
        col = BLUE if med[i] > 0 else ORANGE
        ax.plot([lo[i], hi[i]], [i, i], color=col if excl[i] else "#aaaaaa", lw=1.2)
        ax.scatter([med[i]], [i], color=col if excl[i] else "white",
                   edgecolor=col if excl[i] else "#888888", s=28 if excl[i] else 20, zorder=3)
        ax.text(30.4, i, f"{med[i]:+.2f}".replace("-", "\u2212"), va="center", ha="left",
                fontsize=5.8, color="#444444")
    ax.axvline(0, color="black", lw=0.8)
    ax.set_yticks(y)
    ax.set_yticklabels([SN[s] for s in order], fontsize=6.8)
    ax.set_xlim(-33, 38)
    ax.set_xlabel("Rest-of-industry contrast (pp, median, 95% CI)")
    ax.set_title("A. 2024 rest-of-industry contrast (21 sections)")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    ax = axes[1]
    x14 = [RC["2014"][s]["rest"]["median"] for s in COMMON_2014]
    y24 = [RC["2024"][s]["rest"]["median"] for s in COMMON_2014]
    ax.scatter(x14, y24, s=22, color=BLUE, alpha=0.85, zorder=3)
    offsets = {"E": (4, 5), "S": (5, -9), "I": (5, -3)}
    for i, s in enumerate(COMMON_2014):
        dx, dy = offsets.get(s, (3, 2))
        ax.annotate(s, (x14[i], y24[i]), fontsize=6.5, xytext=(dx, dy), textcoords="offset points")
    lim = [-10, 14]
    ax.plot(lim, lim, color="#888888", ls="--", lw=0.9)
    ax.set_xlim(lim)
    ax.set_ylim(lim)
    ax.set_xlabel("2014 rest-of-industry contrast median (pp)")
    ax.set_ylabel("2024 rest-of-industry contrast median (pp)")
    ax.set_title("B. 2014 vs 2024 rest contrast (20 sections)")
    ax.text(-9.2, 12.2, f"Spearman {SPEARMAN:.4f}", fontsize=7)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    fig.tight_layout()
    save(fig, "Figure5_sector_contrast")

    rows = []
    for s in SECTIONS:
        r24 = RC["2024"][s]["rest"]
        r14 = RC["2014"][s]["rest"]
        c24 = R["sections"][s]["2024"]["contrast"]
        c14 = R["sections"][s]["2014"]["contrast"]
        rows.append([
            s, SN[s],
            fmt(r24["median"]), fmt(r24["ci95"][0]), fmt(r24["ci95"][1]),
            r24["n_above"], r24["n_below"], fmt(r24["q_wilcoxon_bh"]),
            fmt(r14["median"]), fmt(r14["ci95"][0]), fmt(r14["ci95"][1]),
            r14["n_above"], r14["n_below"],
            fmt(c24["median"]), fmt(c24["ci95"][0]), fmt(c24["ci95"][1]),
            fmt(c14["median"]), fmt(c14["ci95"][0]), fmt(c14["ci95"][1]),
            "1" if RC["2014"][s]["reportable_n_ge10"] else "0",
            "1" if s in COMMON_2014 else "0",
        ])
    write_csv("Figure5_source.csv",
              ["sector", "label",
               "rest_2024_median_pp", "rest_2024_ci_low", "rest_2024_ci_high",
               "rest_2024_n_above", "rest_2024_n_below", "rest_2024_bh_q_wilcoxon",
               "rest_2014_median_pp", "rest_2014_ci_low", "rest_2014_ci_high",
               "rest_2014_n_above", "rest_2014_n_below",
               "conv_2024_median_pp", "conv_2024_ci_low", "conv_2024_ci_high",
               "conv_2014_median_pp", "conv_2014_ci_low", "conv_2014_ci_high",
               "reportable_2014", "common_reportable"], rows)


def update_metadata():
    """Rewrite figure_captions.md (exactly the five legends in v0.2) and figure_sources.json."""
    with open(os.path.join(S3, "Manuscript_draft_v0.2.md"), encoding="utf-8") as fh:
        ms_lines = fh.read().splitlines()
    legends = []
    for ln in ms_lines:
        for i in range(1, 6):
            if ln.startswith(f"**Figure {i}.**"):
                legends.append(ln.strip())
    assert len(legends) == 5, len(legends)
    with open(os.path.join(FIG, "figure_captions.md"), "w", encoding="utf-8") as fh:
        fh.write("# Figure captions · 阶段3-Eurostat缺勤时长行业 Manuscript_draft_v0.2\n\n")
        fh.write("\n\n".join(legends))
        fh.write("\n")

    meta = {
        "stage": "阶段3-Eurostat缺勤时长行业",
        "manuscript": "Manuscript_draft_v0.2.md",
        "created": "2026-12-25",
        "updated": "2026-12-26",
        "script": "figures/make_figures_v02.py",
        "verify_script": "figures/verify_figures_v02.py",
        "data_sources": [
            "阶段2-Eurostat缺勤时长行业/results_stage2.json",
            "阶段2-Eurostat缺勤时长行业/results_v02_addendum.json",
            "阶段2-Eurostat缺勤时长行业/absence_industry_panel.csv",
        ],
        "figure_format": {"png_dpi": 300, "tif_dpi": 600, "tif_compression": "default"},
        "v02_changes": "Figure 4 PNG/TIF unchanged (re-saved); Figure4_source.csv rebuilt with v0.2 Table 4 rest-of-industry and conventional contrast columns. Figure 5 PNG/TIF regenerated for the rest-of-industry contrast (primary) per v0.2 legend; Figure5_source.csv rebuilt from results_v02_addendum.json rest_contrast plus conventional contrast and section counts. Figures 1-3 unchanged from v0.1. v0.1 files backed up under _src/round013_absence_industry/figures_v01_backup/.",
        "figures": [
            {"id": "Figure1", "file_png": "Figure1_sample_and_completeness.png",
             "file_tif": "Figure1_sample_and_completeness.tif", "source_csv": "Figure1_source.csv",
             "panels": "A main sample vs below 0.90; B unspecified duration share by country-year",
             "values_from": "results_stage2.json national[*].n_eligible/low_lt_090 and absence_industry_panel.csv TOTAL rows (unspecified_share, elig_090)",
             "changed_in_v02": False},
            {"id": "Figure2", "file_png": "Figure2_national_share21.png",
             "file_tif": "Figure2_national_share21.tif", "source_csv": "Figure2_source.csv",
             "panels": "A country distribution with median and IQR; B paired change for 15 common countries",
             "values_from": "absence_industry_panel.csv TOTAL rows share21; results_stage2.json national[*].share21 and national_change.common",
             "changed_in_v02": False},
            {"id": "Figure3", "file_png": "Figure3_national_change.png",
             "file_tif": "Figure3_national_change.tif", "source_csv": "Figure3_source.csv",
             "panels": "Within-country change 2014-2024 (pp) for 15 common countries",
             "values_from": "absence_industry_panel.csv TOTAL rows share21 (2024 minus 2014); results_stage2.json national_change.unflagged_excluded",
             "changed_in_v02": False},
            {"id": "Figure4", "file_png": "Figure4_sector_share21_2024.png",
             "file_tif": "Figure4_sector_share21_2024.tif", "source_csv": "Figure4_source.csv",
             "panels": "A sector share21 median and IQR 2024; B eligible countries by section",
             "values_from": "results_stage2.json sections[*].2024.share21 and n_eligible; rest-of-industry contrast from results_v02_addendum.json rest_contrast.2024[*].rest; conventional contrast from results_stage2.json sections[*].2024.contrast",
             "changed_in_v02": "source CSV rebuilt with v0.2 Table 4 columns"},
            {"id": "Figure5", "file_png": "Figure5_sector_contrast.png",
             "file_tif": "Figure5_sector_contrast.tif", "source_csv": "Figure5_source.csv",
             "panels": "A 2024 rest-of-industry contrast median with bootstrap 95% CI (21 sections, filled where CI excludes zero); B 2014 vs 2024 rest-of-industry contrast medians (20 common reportable sections)",
             "values_from": "results_v02_addendum.json rest_contrast.2014 and rest_contrast.2024; conventional contrast from results_stage2.json sections[*].2014/2024.contrast",
             "changed_in_v02": "regenerated for rest-of-industry contrast; Spearman 2014 vs 2024 = %.4f" % SPEARMAN},
        ],
    }
    with open(os.path.join(FIG, "figure_sources.json"), "w", encoding="utf-8") as fh:
        json.dump(meta, fh, ensure_ascii=False, indent=1)


if __name__ == "__main__":
    figure4()
    figure5()
    update_metadata()
    print("v0.2 figures written to", FIG)
    print("spearman", round(SPEARMAN, 4), "common sections", "".join(COMMON_2014))
