# -*- coding: utf-8 -*-
"""Create Figure 1-5 and source CSVs for round-013 candidate 1 from results_stage2.json."""
import csv
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

BASE = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线"
S2 = os.path.join(BASE, "阶段2-Eurostat缺勤时长行业")
FIG = os.path.dirname(os.path.abspath(__file__))

with open(os.path.join(S2, "results_stage2.json"), encoding="utf-8") as fh:
    R = json.load(fh)

PANEL = {}
with open(os.path.join(S2, "absence_industry_panel.csv"), encoding="utf-8-sig") as fh:
    for r in csv.DictReader(fh):
        if r["nace"] == "TOTAL":
            PANEL[(int(r["year"]), r["geo"])] = r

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
GREEN = "#1b7837"


def save(fig, name):
    fig.savefig(os.path.join(FIG, name + ".png"), dpi=300, bbox_inches="tight", facecolor="white")
    fig.savefig(os.path.join(FIG, name + ".tif"), dpi=600, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def write_csv(name, header, rows):
    with open(os.path.join(FIG, name), "w", encoding="utf-8-sig", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(header)
        w.writerows(rows)


# ------------------------------------------------------------------ Figure 1
def figure1():
    fig, axes = plt.subplots(1, 2, figsize=(8.6, 3.4))
    ax = axes[0]
    years = ["2014", "2024"]
    main = [R["national"][y]["n_eligible"] for y in years]
    low = [len(R["national"][y]["low_lt_090"]) for y in years]
    x = np.arange(2)
    ax.bar(x, main, 0.5, color=BLUE, label="Main sample (coverage ≥ 0.90)")
    ax.bar(x, low, 0.5, bottom=main, color="#bdbdbd", label="Below 0.90")
    for i in range(2):
        ax.text(x[i], main[i] / 2, str(main[i]), ha="center", va="center", color="white", fontsize=8)
        ax.text(x[i], main[i] + low[i] / 2, str(low[i]), ha="center", va="center", color="#333333", fontsize=8)
        for thr, col in [("080", None), ("085", None), ("095", None)]:
            pass
    ax.set_xticks(x)
    ax.set_xticklabels(["2014 (31 countries)", "2024 (30 countries)"])
    ax.set_ylabel("Countries")
    ax.set_ylim(0, 36)
    ax.set_title("A. Main sample and coverage")
    ax.legend(loc="upper right", frameon=False)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    ax = axes[1]
    for yr, dx, col in [(2014, -0.09, BLUE), (2024, 0.09, ORANGE)]:
        geos = sorted(g for (y, g) in PANEL if y == yr)
        for g in geos:
            r = PANEL[(yr, g)]
            val = float(r["unspecified_share"]) * 100
            main_flag = int(float(r["elig_090"])) == 1
            xpos = (0 if yr == 2014 else 1) + dx + (hash(g) % 7 - 3) * 0.012
            ax.scatter(xpos, val, s=16, color=col if main_flag else GREY,
                       marker="o" if main_flag else "x", alpha=0.85, linewidths=0.7)
    ax.axhline(10, color="#777777", ls="--", lw=0.8)
    ax.axhline(20, color="#777777", ls=":", lw=0.8)
    ax.text(1.38, 11, "10%", fontsize=6.5, color="#555555")
    ax.text(1.38, 21, "20%", fontsize=6.5, color="#555555")
    from matplotlib.lines import Line2D
    ax.legend(handles=[
        Line2D([0], [0], marker="o", color="w", markerfacecolor=BLUE, markersize=5, label="Main sample 2014"),
        Line2D([0], [0], marker="o", color="w", markerfacecolor=ORANGE, markersize=5, label="Main sample 2024"),
        Line2D([0], [0], marker="x", color=GREY, markersize=5, label="Below 0.90"),
    ], loc="upper left", frameon=False, fontsize=6.3)
    ax.set_xticks([0, 1])
    ax.set_xticklabels(["2014 (NSP 2014)", "2024 (UNK 2024)"])
    ax.set_ylabel("Unspecified duration share (% of D_GE4)")
    ax.set_ylim(-3, 105)
    ax.set_xlim(-0.45, 1.45)
    ax.set_title("B. Unspecified duration share by country-year")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    fig.tight_layout()
    save(fig, "Figure1_sample_and_completeness")

    rows = []
    for g in sorted({g for (y, g) in PANEL if y == 2014} | {g for (y, g) in PANEL if y == 2024}):
        r14 = PANEL.get((2014, g))
        r24 = PANEL.get((2024, g))
        rows.append([
            g,
            f"{float(r14['unspecified_share'])*100:.4f}" if r14 is not None else "",
            f"{int(float(r14['elig_090']))}" if r14 is not None else "",
            f"{float(r14['share21'])*100:.4f}" if r14 is not None and r14["share21"] else "",
            f"{float(r24['unspecified_share'])*100:.4f}" if r24 is not None else "",
            f"{int(float(r24['elig_090']))}" if r24 is not None else "",
            f"{float(r24['share21'])*100:.4f}" if r24 is not None and r24["share21"] else "",
        ])
    write_csv("Figure1_source.csv",
              ["country", "unspecified_share_2014_pct", "main_2014", "share21_2014_pct",
               "unspecified_share_2024_pct", "main_2024", "share21_2024_pct"], rows)


# ------------------------------------------------------------------ Figure 2
def figure2():
    e14 = R["national"]["2014"]["eligible"]
    e24 = R["national"]["2024"]["eligible"]
    common = R["national_change"]["common"]
    flags = set(R["national"]["2014"]["flag_b_eligible"])

    fig, axes = plt.subplots(1, 2, figsize=(8.8, 3.8))
    ax = axes[0]
    rng = np.random.default_rng(20261225)
    for i, (yr, elig, col) in enumerate([(2014, e14, BLUE), (2024, e24, ORANGE)]):
        vals = [float(PANEL[(yr, g)]["share21"]) * 100 for g in elig]
        xpos = i + rng.uniform(-0.16, 0.16, len(vals))
        ax.scatter(xpos, vals, s=18, color=col, alpha=0.8, zorder=3)
        med = R["national"][str(yr)]["share21"]["median"] * 100
        q1 = R["national"][str(yr)]["share21"]["q1"] * 100
        q3 = R["national"][str(yr)]["share21"]["q3"] * 100
        ax.errorbar([i], [med], yerr=[[med - q1], [q3 - med]], fmt="D", color="black",
                    capsize=4, ms=5, lw=1.2, zorder=4)
        xt = 0 if i == 0 else 1
        ax.text(xt - 0.06, max(vals) + 3, f"n={len(vals)}", fontsize=7, ha="center")
    for g in e14:
        if g in ("BG", "PL", "LV", "FI"):
            ax.annotate(g, (0 - 0.24 if g in ("LV", "FI") else 0 + 0.12, float(PANEL[(2014, g)]["share21"]) * 100),
                        fontsize=6, color="#555555", va="center", ha="right" if g in ("LV", "FI") else "left")
    for g in e24:
        if g in ("BG", "RO", "IE", "MT"):
            ax.annotate(g, (1 - 0.24 if g in ("IE", "MT") else 1 + 0.12, float(PANEL[(2024, g)]["share21"]) * 100),
                        fontsize=6, color="#555555", va="center", ha="right" if g in ("IE", "MT") else "left")
    ax.set_xticks([0, 1])
    ax.set_xticklabels(["2014", "2024"])
    ax.set_xlim(-0.4, 1.6)
    ax.set_ylabel("Long-term absence share (share21, %)")
    ax.set_title("A. Country distribution, median and IQR")
    ax.set_ylim(0, 92)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    ax = axes[1]
    labeled = set(flags) | {"BG", "PL", "ES", "IE"}
    for g in common:
        a = float(PANEL[(2014, g)]["share21"]) * 100
        b = float(PANEL[(2024, g)]["share21"]) * 100
        col = ORANGE if g in flags else BLUE
        ax.plot([0, 1], [a, b], color=col, lw=1.0 if g not in flags else 1.6, alpha=0.8)
        if g in labeled:
            ax.text(-0.03, a, g, fontsize=6.5, ha="right", va="center", color=col if g in flags else "#333333")
            ax.text(1.03, b, g, fontsize=6.5, ha="left", va="center", color=col if g in flags else "#333333")
    ax.set_xlim(-0.28, 1.28)
    ax.set_xticks([0, 1])
    ax.set_xticklabels(["2014", "2024"])
    ax.set_ylim(0, 92)
    ax.set_title("B. Paired change, 15 common countries")
    ax.text(-0.26, 87, "Orange: 2014 break-flagged (BE, FR, NL)", fontsize=6, color=ORANGE)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    fig.tight_layout()
    save(fig, "Figure2_national_share21")

    rows = []
    for g in sorted(set(e14) | set(e24)):
        a = PANEL.get((2014, g))
        b = PANEL.get((2024, g))
        rows.append([
            g,
            f"{float(a['share21'])*100:.4f}" if a is not None and a["share21"] else "",
            f"{float(b['share21'])*100:.4f}" if b is not None and b["share21"] else "",
            "1" if g in common else "0",
            "1" if g in flags else "0",
        ])
    write_csv("Figure2_source.csv", ["country", "share21_2014_pct", "share21_2024_pct", "paired", "flag_2014"], rows)


# ------------------------------------------------------------------ Figure 3
def figure3():
    common = R["national_change"]["common"]
    flags = set(R["national_change"]["unflagged_excluded"])
    data = []
    for g in common:
        ch = (float(PANEL[(2024, g)]["share21"]) - float(PANEL[(2014, g)]["share21"])) * 100
        data.append((g, ch, g in flags))
    data.sort(key=lambda x: x[1])
    fig, ax = plt.subplots(figsize=(7.2, 3.6))
    y = np.arange(len(data))
    cols = [ORANGE if fl else BLUE for (_, _, fl) in data]
    ax.barh(y, [d[1] for d in data], color=cols, height=0.66, alpha=0.9)
    for i, (g, ch, fl) in enumerate(data):
        off = 0.50 if ch >= 0 else -0.50
        ha = "left" if ch >= 0 else "right"
        ax.text(ch + off, i, g, va="center", ha=ha, fontsize=6.5, color="#333333")
        off2 = 1.75 if ch >= 0 else -1.75
        ax.text(ch + off2, i, f"{ch:+.2f}", va="center", ha=ha, fontsize=6, color="#666666")
    ax.axvline(0, color="black", lw=0.8)
    ax.axvline(0.50, color=BLUE, ls="--", lw=0.9, label="Unflagged median (+0.50)")
    ax.axvline(1.34, color="#999999", ls=":", lw=0.9, label="All 15 median (+1.34)")
    ax.set_yticks(y)
    ax.set_yticklabels([d[0] for d in data], fontsize=7)
    ax.set_xlabel("Change in share21, 2014 to 2024 (percentage points)")
    ax.set_title("Within-country change in long-term absence share")
    ax.legend(loc="lower right", frameon=False)
    ax.set_xlim(-12, 12)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    fig.tight_layout()
    save(fig, "Figure3_national_change")

    rows = [[g, f"{ch:.4f}", "1" if fl else "0"] for (g, ch, fl) in sorted(data, key=lambda x: x[0])]
    write_csv("Figure3_source.csv", ["country", "change_pp", "flag_2014"], rows)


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
        rows.append([s, SN[s], x["n_eligible"],
                     f"{x['share21']['median']*100:.4f}", f"{x['share21']['q1']*100:.4f}", f"{x['share21']['q3']*100:.4f}",
                     f"{x['contrast']['median']:.2f}", f"{x['contrast']['ci95'][0]:.2f}", f"{x['contrast']['ci95'][1]:.2f}"])
    write_csv("Figure4_source.csv", ["sector", "label", "n", "share21_median_pct", "share21_q1_pct", "share21_q3_pct",
                                      "contrast_median_pp", "contrast_ci_low", "contrast_ci_high"], rows)


# ------------------------------------------------------------------ Figure 5
def figure5():
    order = sorted(SECTIONS, key=lambda s: R["sections"][s]["2024"]["contrast"]["median"])
    med = [R["sections"][s]["2024"]["contrast"]["median"] for s in order]
    lo = [R["sections"][s]["2024"]["contrast"]["ci95"][0] for s in order]
    hi = [R["sections"][s]["2024"]["contrast"]["ci95"][1] for s in order]
    excl = [(lo[i] > 0 or hi[i] < 0) for i in range(len(order))]

    fig, axes = plt.subplots(1, 2, figsize=(9.4, 4.2), gridspec_kw={"width_ratios": [1.25, 1.0]})
    ax = axes[0]
    y = np.arange(len(order))
    for i, s in enumerate(order):
        col = BLUE if med[i] > 0 else ORANGE
        ax.plot([lo[i], hi[i]], [i, i], color=col if excl[i] else "#aaaaaa", lw=1.2)
        ax.scatter([med[i]], [i], color=col if excl[i] else "white",
                   edgecolor=col if excl[i] else "#888888", s=28 if excl[i] else 20, zorder=3)
    ax.axvline(0, color="black", lw=0.8)
    ax.set_yticks(y)
    ax.set_yticklabels([SN[s] for s in order], fontsize=6.8)
    ax.set_xlim(-40, 45)
    ax.set_xlabel("Sector minus national share21 contrast (pp, 95% CI)")
    ax.set_title("A. 2024 within-country-year contrast")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    ax = axes[1]
    common = [s for s in SECTIONS if s != "T"]
    x14 = [R["sections"][s]["2014"]["contrast"]["median"] for s in common]
    x24 = [R["sections"][s]["2024"]["contrast"]["median"] for s in common]
    ax.scatter(x14, x24, s=22, color=BLUE, alpha=0.85, zorder=3)
    for i, s in enumerate(common):
        ax.annotate(s, (x14[i], x24[i]), fontsize=6.5, xytext=(3, 2), textcoords="offset points")
    lim = [-12, 30]
    ax.plot(lim, lim, color="#888888", ls="--", lw=0.9)
    ax.set_xlim(lim)
    ax.set_ylim(lim)
    ax.set_xlabel("2014 contrast median (pp)")
    ax.set_ylabel("2024 contrast median (pp)")
    ax.set_title("B. 2014 vs 2024 contrast (20 sections)")
    ax.text(-11, 25, "Spearman 0.8241", fontsize=7)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    fig.tight_layout()
    save(fig, "Figure5_sector_contrast")

    rows = []
    for s in SECTIONS:
        c24 = R["sections"][s]["2024"]["contrast"]
        c14 = R["sections"][s]["2014"]["contrast"]
        rows.append([s, SN[s], f"{c24['median']:.2f}", f"{c24['ci95'][0]:.2f}", f"{c24['ci95'][1]:.2f}",
                     f"{c14['median']:.2f}", f"{c14['ci95'][0]:.2f}", f"{c14['ci95'][1]:.2f}",
                     "1" if s != "T" else "0"])
    write_csv("Figure5_source.csv", ["sector", "label", "contrast_2024_median", "contrast_2024_ci_low",
                                      "contrast_2024_ci_high", "contrast_2014_median", "contrast_2014_ci_low",
                                      "contrast_2014_ci_high", "common_reportable"], rows)


if __name__ == "__main__":
    figure1()
    figure2()
    figure3()
    figure4()
    figure5()
    print("figures written to", FIG)
