# -*- coding: utf-8 -*-
"""round-013 候选 1 阶段 2 主分析：Eurostat ESAW hsw_n2_04 行业 x 缺勤时长（2014 与 2024）。

只读本目录 absence_industry_panel.csv（不联网），输出 results_stage2.json。
统计约定：国家整群 bootstrap B=2000，符号翻转置换 20000 次，随机种子 20261225。
主分母为七个缺勤时段合计（sum7），share21 = 四个长期段（>=21 天）/ sum7。
"""
import csv
import json
import random
import statistics as st
from math import comb, erf, sqrt
from pathlib import Path

S2 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段2-Eurostat缺勤时长行业")
S1 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段1-Eurostat缺勤时长行业")
SEED = 20261225
B = 2000
BP = 20000
YEARS = (2014, 2024)
THRESHOLDS = (0.80, 0.85, 0.90, 0.95)
FLAG_B_2014 = ["BE", "EL", "FR", "NL", "NO"]
BANDS = ["D4-6", "D7-13", "D14-20", "D21-M1", "M1-3", "M3-6", "D_GE183_PI"]
LONG = ["D21-M1", "M1-3", "M3-6", "D_GE183_PI"]


# ---------- statistics helpers ----------
def med(v):
    return st.median(v) if v else None


def q4r(xs):
    xs = sorted(xs)
    if not xs:
        return None, None, None
    if len(xs) == 1:
        return xs[0], xs[0], xs[0]
    q = st.quantiles(xs, n=4, method="inclusive")
    return st.median(xs), q[0], q[2]


def pctl(sv, p):
    return sv[int(p * (len(sv) - 1))]


def boot_ci(vals, nd, seed=SEED, Bn=B):
    if not vals:
        return None
    n = len(vals)
    rng = random.Random(seed)
    boots = []
    for _ in range(Bn):
        s = [vals[rng.randrange(n)] for _ in range(n)]
        boots.append(st.median(s))
    boots.sort()
    return [round(pctl(boots, 0.025), nd), round(pctl(boots, 0.975), nd), round(st.median(boots), nd)]


def norm_cdf(z):
    return 0.5 * (1.0 + erf(z / sqrt(2.0)))


def bh_q(pvals):
    items = sorted([(k, p) for k, p in pvals.items() if p is not None], key=lambda t: t[1])
    m = len(items)
    out = {}
    prev = 1.0
    for i in range(m - 1, -1, -1):
        k, p = items[i]
        q = min(prev, p * m / (i + 1))
        prev = q
        out[k] = round(min(1.0, q), 6)
    for k in pvals:
        if k not in out:
            out[k] = None
    return out


def wilcoxon_signed_rank(diffs):
    d = [x for x in diffs if abs(x) > 1e-12]
    n = len(d)
    if n == 0:
        return {"n_nonzero": 0, "W_plus": None, "z": None, "p_two_sided": None}
    absd = sorted((abs(x), i) for i, x in enumerate(d))
    ranks = {}
    ties = []
    i = 0
    while i < n:
        j = i
        while j + 1 < n and absd[j + 1][0] == absd[i][0]:
            j += 1
        avg = ((i + 1) + (j + 1)) / 2.0
        sz = j - i + 1
        if sz > 1:
            ties.append(sz)
        for k in range(i, j + 1):
            ranks[absd[k][1]] = avg
        i = j + 1
    W = sum(ranks[i] for i, x in enumerate(d) if x > 0)
    mu = n * (n + 1) / 4.0
    var = n * (n + 1) * (2 * n + 1) / 24.0 - sum(t * (t * t - 1) / 48.0 for t in ties)
    if var <= 0:
        z, p = 0.0, 1.0
    else:
        z = (W - mu) / sqrt(var)
        p = 2.0 * (1.0 - norm_cdf(abs(z)))
    return {"n_nonzero": n, "W_plus": round(W, 2), "n_ties": len(ties),
            "z": round(z, 3), "p_two_sided": round(min(1.0, p), 6)}


def perm_mean(diffs, seed=SEED):
    if not diffs:
        return {"n": 0, "p_two_sided": None}
    obs = sum(diffs) / len(diffs)
    rng = random.Random(seed)
    n = len(diffs)
    ge = 0
    for _ in range(BP):
        s = 0.0
        for x in diffs:
            s += -x if rng.random() < 0.5 else x
        if abs(s / n) >= abs(obs) - 1e-15:
            ge += 1
    return {"n": n, "p_two_sided": round((ge + 1) / (BP + 1), 6)}


def perm_median(diffs, seed=SEED):
    if not diffs:
        return {"n": 0, "p_two_sided": None}
    obs = st.median(diffs)
    rng = random.Random(seed + 1)
    n = len(diffs)
    ge = 0
    for _ in range(BP):
        vals = [(-x if rng.random() < 0.5 else x) for x in diffs]
        if abs(st.median(vals)) >= abs(obs) - 1e-15:
            ge += 1
    return {"n": n, "p_two_sided": round((ge + 1) / (BP + 1), 6)}


def sign_test(diffs):
    pos = sum(1 for x in diffs if x > 1e-12)
    neg = sum(1 for x in diffs if x < -1e-12)
    n = pos + neg
    if n == 0:
        return {"n_nonzero": 0, "n_pos": 0, "n_neg": 0, "p_two_sided": None}
    p = 0.0
    for k in range(0, min(pos, neg) + 1):
        p += comb(n, k)
    p = min(1.0, 2.0 * p / (2 ** n))
    return {"n_nonzero": n, "n_pos": pos, "n_neg": neg, "p_two_sided": round(p, 6)}


def pair_stats(diffs, pairs=None, nd=2, seed=SEED):
    """diffs: list of numeric; pairs: optional list of (geo, diff)."""
    if not diffs:
        return None
    m, q1, q3 = q4r(diffs)
    out = {
        "n": len(diffs),
        "median": round(m, nd),
        "q1": round(q1, nd),
        "q3": round(q3, nd),
        "mean": round(sum(diffs) / len(diffs), nd),
        "ci95": boot_ci(diffs, nd, seed),
        "n_above": sum(1 for x in diffs if x > 1e-12),
        "n_below": sum(1 for x in diffs if x < -1e-12),
        "n_equal": sum(1 for x in diffs if abs(x) <= 1e-12),
        "wilcoxon": wilcoxon_signed_rank(diffs),
        "permutation": perm_mean(diffs, seed),
        "permutation_median": perm_median(diffs, seed),
        "sign_test": sign_test(diffs),
    }
    if pairs:
        ps = sorted(pairs, key=lambda t: t[1])
        out["min"] = [ps[0][0], round(ps[0][1], nd)]
        out["max"] = [ps[-1][0], round(ps[-1][1], nd)]
    return out


def share_stats(vals, nd=4, seed=SEED, pairs=None):
    if not vals:
        return None
    m, q1, q3 = q4r(vals)
    out = {"n": len(vals), "median": round(m, nd), "q1": round(q1, nd), "q3": round(q3, nd),
           "mean": round(sum(vals) / len(vals), nd), "ci95": boot_ci(vals, nd, seed)}
    if pairs:
        ps = sorted(pairs, key=lambda t: t[1])
        out["min"] = [ps[0][0], round(ps[0][1], nd)]
        out["max"] = [ps[-1][0], round(ps[-1][1], nd)]
    return out


def rank_avg(xs):
    order = sorted(range(len(xs)), key=lambda i: xs[i])
    ranks = [0.0] * len(xs)
    i = 0
    while i < len(xs):
        j = i
        while j + 1 < len(xs) and xs[order[j + 1]] == xs[order[i]]:
            j += 1
        avg = (i + j) / 2.0 + 1.0
        for k in range(i, j + 1):
            ranks[order[k]] = avg
        i = j + 1
    return ranks


def spearman(x, y):
    n = len(x)
    if n < 2:
        return None
    rx, ry = rank_avg(x), rank_avg(y)
    mx, my = sum(rx) / n, sum(ry) / n
    num = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    den = sqrt(sum((a - mx) ** 2 for a in rx) * sum((b - my) ** 2 for b in ry))
    return round(num / den, 4) if den > 0 else None


# ---------- load panel ----------
NUM = ["dge4", "total", "fat", "nsp", "unk", "residual_n", "sum7", "long4", "cov", "share21",
       "unspecified_share", "share21_total", "country_cov", "country_share21", "contrast_pp_090"]
INT = ["year", "is_total", "flag_b_country", "flag_b_nace", "valid_share", "dge4_ge20",
       "elig_080", "elig_085", "elig_090", "elig_095", "ind_090"]
rows = []
with (S2 / "absence_industry_panel.csv").open(encoding="utf-8-sig", newline="") as f:
    for r in csv.DictReader(f):
        rr = dict(r)
        for k in NUM:
            rr[k] = float(rr[k]) if rr[k] not in ("", None) else None
        for k in INT:
            rr[k] = int(float(rr[k])) if rr[k] not in ("", None) else None
        rows.append(rr)

sections = sorted({r["nace"] for r in rows if r["nace"] != "TOTAL"})
sec_label = {r["nace"]: r["nace_label"] for r in rows if r["nace"] != "TOTAL"}
total_by = {y: {r["geo"]: r for r in rows if r["year"] == y and r["nace"] == "TOTAL"} for y in YEARS}
sec_by = {y: {n: {r["geo"]: r for r in rows if r["year"] == y and r["nace"] == n} for n in sections} for y in YEARS}

assertions = []
def check(cond, msg):
    assertions.append({"check": msg, "pass": bool(cond)})
    return bool(cond)

stage1 = json.loads((S1 / "stage1_absence_industry_check.json").read_text(encoding="utf-8"))


def ekey(thr):
    return "elig_%03d" % int(round(thr * 100))


# ---------- national ----------
national = {}
for y in YEARS:
    tr = total_by[y]
    geos = sorted(tr)
    elig = sorted(g for g in geos if tr[g]["elig_090"] == 1)
    shares = [tr[g]["share21"] for g in elig]
    pairs = [(g, tr[g]["share21"]) for g in elig]
    dge4s = [tr[g]["dge4"] for g in elig if tr[g]["dge4"] is not None]
    unspec = [tr[g]["unspecified_share"] for g in elig if tr[g]["unspecified_share"] is not None]
    all_unspec = [tr[g]["unspecified_share"] for g in geos if tr[g]["unspecified_share"] is not None]
    unflagged = [g for g in elig if g not in FLAG_B_2014] if y == 2014 else elig
    shares_u = [tr[g]["share21"] for g in unflagged]
    tot_share = [tr[g]["share21_total"] for g in elig if tr[g]["share21_total"] is not None]
    national[str(y)] = {
        "n_countries": len(geos),
        "n_eligible": len(elig),
        "eligible": elig,
        "low_lt_090": sorted(g for g in geos if tr[g]["cov"] is not None and tr[g]["cov"] < 0.90),
        "zero_no_dge4": sorted(g for g in geos if tr[g]["cov"] is None),
        "share21": share_stats(shares, 4, SEED, pairs),
        "share21_unflagged": share_stats(shares_u, 4, SEED, [(g, tr[g]["share21"]) for g in unflagged]),
        "share21_total_denom": share_stats(tot_share, 4, SEED),
        "dge4_median": round(med(dge4s), 1) if dge4s else None,
        "unspecified": {
            "among_eligible": {
                "n": len(unspec),
                "median": round(med(unspec), 4) if unspec else None,
                "q1": round(q4r(unspec)[1], 4) if unspec else None,
                "q3": round(q4r(unspec)[2], 4) if unspec else None,
                "max": round(max(unspec), 4) if unspec else None,
                "max_country": (sorted([(g, tr[g]["unspecified_share"]) for g in elig if tr[g]["unspecified_share"] is not None], key=lambda t: -t[1])[0] if unspec else None),
                "gt_10": sum(1 for x in unspec if x > 0.10),
                "gt_20": sum(1 for x in unspec if x > 0.20),
                "gt_25": sum(1 for x in unspec if x > 0.25),
                "gt_50": sum(1 for x in unspec if x > 0.50),
                "gt_25_countries": sorted(g for g in elig if tr[g]["unspecified_share"] is not None and tr[g]["unspecified_share"] > 0.25),
                "gt_50_countries": sorted(g for g in elig if tr[g]["unspecified_share"] is not None and tr[g]["unspecified_share"] > 0.50),
            },
            "among_all_countries": {
                "n": len(all_unspec),
                "median": round(med(all_unspec), 4) if all_unspec else None,
                "q1": round(q4r(all_unspec)[1], 4) if all_unspec else None,
                "q3": round(q4r(all_unspec)[2], 4) if all_unspec else None,
                "max": round(max(all_unspec), 4) if all_unspec else None,
                "max_country": (sorted([(g, tr[g]["unspecified_share"]) for g in geos if tr[g]["unspecified_share"] is not None], key=lambda t: -t[1])[0] if all_unspec else None),
            },
        },
        "flag_b_eligible": sorted(g for g in elig if tr[g]["flag_b_country"] == 1),
    }

# national change 2014 -> 2024
common_nat = sorted(set(national["2014"]["eligible"]) & set(national["2024"]["eligible"]))
d_nat = [100.0 * (total_by[2024][g]["share21"] - total_by[2014][g]["share21"]) for g in common_nat]
common_nat_u = [g for g in common_nat if g not in FLAG_B_2014]
d_nat_u = [100.0 * (total_by[2024][g]["share21"] - total_by[2014][g]["share21"]) for g in common_nat_u]
d_nat_tot = [100.0 * (total_by[2024][g]["share21_total"] - total_by[2014][g]["share21_total"]) for g in common_nat]
national_change = {
    "common": common_nat,
    "all": pair_stats(d_nat, [(g, d) for g, d in zip(common_nat, d_nat)], 2),
    "unflagged": pair_stats(d_nat_u, [(g, d) for g, d in zip(common_nat_u, d_nat_u)], 2),
    "unflagged_excluded": sorted(set(common_nat) - set(common_nat_u)),
    "total_denom": pair_stats(d_nat_tot, [(g, d) for g, d in zip(common_nat, d_nat_tot)], 2),
}

# ---------- sections ----------
section_res = {}
for n in sections:
    sr = {"label": sec_label[n]}
    for y in YEARS:
        sn = sec_by[y][n]
        geos = sorted(sn)
        el = [g for g in geos if sn[g]["elig_090"] == 1]
        shares = [sn[g]["share21"] for g in el]
        pairs_s = [(g, sn[g]["share21"]) for g in el]
        diffs = []
        pairs_d = []
        for g in el:
            if sn[g]["contrast_pp_090"] is not None:
                diffs.append(sn[g]["contrast_pp_090"])
                pairs_d.append((g, sn[g]["contrast_pp_090"]))
        rec_share = share_stats(shares, 4, SEED, pairs_s) if shares else None
        rec_contrast = pair_stats(diffs, pairs_d, 2, SEED) if diffs else None
        dge4s = [sn[g]["dge4"] for g in el if sn[g]["dge4"] is not None]
        unspecs = [sn[g]["unspecified_share"] for g in el if sn[g]["unspecified_share"] is not None]
        sr[str(y)] = {
            "n_eligible": len(el),
            "eligible": el,
            "reportable_n_ge10": len(el) >= 10,
            "share21": rec_share,
            "contrast": rec_contrast,
            "dge4_median": round(med(dge4s), 1) if dge4s else None,
            "n_dge4_lt20": sum(1 for x in dge4s if x < 20),
            "n_dge4_lt10": sum(1 for x in dge4s if x < 10),
            "unspecified_median": round(med(unspecs), 4) if unspecs else None,
        }
    # change common industry-good both years (industry coverage >= 0.90; aligns stage 1 change definition)
    c14 = set(sec_by[2014][n][g]["geo"] for g in sec_by[2014][n] if sec_by[2014][n][g]["ind_090"] == 1)
    c24 = set(sec_by[2024][n][g]["geo"] for g in sec_by[2024][n] if sec_by[2024][n][g]["ind_090"] == 1)
    common = sorted(c14 & c24)
    ch = [100.0 * (sec_by[2024][n][g]["share21"] - sec_by[2014][n][g]["share21"]) for g in common]
    common_u = [g for g in common if g not in FLAG_B_2014]
    ch_u = [100.0 * (sec_by[2024][n][g]["share21"] - sec_by[2014][n][g]["share21"]) for g in common_u]
    st_all = pair_stats(ch, [(g, d) for g, d in zip(common, ch)], 2) if ch else None
    st_u = pair_stats(ch_u, [(g, d) for g, d in zip(common_u, ch_u)], 2) if ch_u else None
    sign_flip = False
    if st_all and st_u:
        sa = st_all["median"]
        su = st_u["median"]
        sign_flip = (sa > 0 and su < 0) or (sa < 0 and su > 0)
    sr["change"] = {
        "common": common,
        "all": st_all,
        "unflagged": st_u,
        "unflagged_excluded": sorted(set(common) - set(common_u)),
        "median_sign_flip_unflagged": bool(sign_flip),
    }
    section_res[n] = sr

# BH q across sections (reportable at each year)
for y in YEARS:
    p_w = {}
    p_pm = {}
    for n in sections:
        rec = section_res[n][str(y)]["contrast"]
        rep = section_res[n][str(y)]["reportable_n_ge10"]
        p_w[n] = rec["wilcoxon"]["p_two_sided"] if (rec and rep) else None
        p_pm[n] = rec["permutation_median"]["p_two_sided"] if (rec and rep) else None
    qw = bh_q(p_w)
    qpm = bh_q(p_pm)
    for n in sections:
        rec = section_res[n][str(y)]["contrast"]
        if rec:
            rec["q_wilcoxon_bh"] = qw[n]
            rec["q_perm_median_bh"] = qpm[n]
        section_res[n][str(y)]["reportable_n_ge10"] = section_res[n][str(y)]["reportable_n_ge10"]

# BH q for change across sections (reportable n>=10)
p_w = {}
p_pm = {}
for n in sections:
    rec = section_res[n]["change"]["all"]
    rep = rec is not None and rec["n"] >= 10
    p_w[n] = rec["wilcoxon"]["p_two_sided"] if rep else None
    p_pm[n] = rec["permutation_median"]["p_two_sided"] if rep else None
qw = bh_q(p_w)
qpm = bh_q(p_pm)
for n in sections:
    rec = section_res[n]["change"]["all"]
    if rec:
        rec["q_wilcoxon_bh"] = qw[n]
        rec["q_perm_median_bh"] = qpm[n]
        rec["reportable_n_ge10"] = rec["n"] >= 10

# ---------- threshold sensitivity ----------
thr_sens = {}
for thr in THRESHOLDS:
    k = ekey(thr)
    key = "%03d" % int(round(thr * 100))
    ent = {}
    for y in YEARS:
        tr = total_by[y]
        elig = sorted(g for g in tr if tr[g][k] == 1)
        sh = [tr[g]["share21"] for g in elig]
        secs = {}
        for n in sections:
            sn = sec_by[y][n]
            el = [g for g in sorted(sn) if sn[g][k] == 1]
            shares = [sn[g]["share21"] for g in el]
            diffs = [100.0 * (sn[g]["share21"] - sn[g]["country_share21"]) for g in el
                     if sn[g]["share21"] is not None and sn[g]["country_share21"] is not None]
            secs[n] = {"n": len(el), "reportable": len(el) >= 10,
                       "share21_median": round(med(shares), 4) if shares else None,
                       "contrast_median": round(med(diffs), 2) if diffs else None}
        rep = [n for n in sections if secs[n]["reportable"]]
        top = sorted(rep, key=lambda x: -secs[x]["contrast_median"])[:5]
        bot = sorted(rep, key=lambda x: secs[x]["contrast_median"])[:5]
        ent[str(y)] = {
            "national": {
                "n_eligible": len(elig), "countries": elig,
                "share21": share_stats(sh, 4, SEED) if sh else None,
                "excluded_vs_090": sorted(set(elig) ^ set(national[str(y)]["eligible"])),
            },
            "sections": {
                "n_reportable": len(rep),
                "top5": [[x, secs[x]["contrast_median"], secs[x]["n"]] for x in top],
                "bottom5": [[x, secs[x]["contrast_median"], secs[x]["n"]] for x in bot],
                "median_of_section_share21_medians": round(med([secs[x]["share21_median"] for x in rep]), 4) if rep else None,
                "median_of_section_contrast_medians": round(med([secs[x]["contrast_median"] for x in rep]), 2) if rep else None,
                "per_section": secs,
            },
        }
    # change national at threshold
    c = sorted(set(ent["2014"]["national"]["countries"]) & set(ent["2024"]["national"]["countries"]))
    diffs = [100.0 * (total_by[2024][g]["share21"] - total_by[2014][g]["share21"]) for g in c]
    cu = [g for g in c if g not in FLAG_B_2014]
    diffs_u = [100.0 * (total_by[2024][g]["share21"] - total_by[2014][g]["share21"]) for g in cu]
    ent["change_national"] = {
        "common": c, "n": len(c),
        "median_change_pp": round(med(diffs), 2) if diffs else None,
        "n_up": sum(1 for d in diffs if d > 0), "n_down": sum(1 for d in diffs if d < 0),
        "ci95": boot_ci(diffs, 2, SEED) if diffs else None,
        "unflagged_n": len(cu),
        "median_change_unflagged_pp": round(med(diffs_u), 2) if diffs_u else None,
        "n_up_unflagged": sum(1 for d in diffs_u if d > 0),
        "n_down_unflagged": sum(1 for d in diffs_u if d < 0),
    }
    thr_sens[key] = ent

# spearman vs 0.90 for each threshold & year (section contrast medians over sections reportable at both)
for key, ent in thr_sens.items():
    for y in YEARS:
        a = ent[str(y)]["sections"]["per_section"]
        b = thr_sens["090"][str(y)]["sections"]["per_section"]
        common = [n for n in sections if a[n]["reportable"] and b[n]["reportable"]]
        ent[str(y)]["sections"]["spearman_vs_090_contrast_median"] = spearman(
            [a[n]["contrast_median"] for n in common], [b[n]["contrast_median"] for n in common]) if len(common) >= 2 else None

# ---------- denominator TOTAL sensitivity ----------
den_total = {"national": {}, "sections": {}}
for y in YEARS:
    tr = total_by[y]
    elig = national[str(y)]["eligible"]
    vals = [tr[g]["share21_total"] for g in elig if tr[g]["share21_total"] is not None]
    den_total["national"][str(y)] = share_stats(vals, 4, SEED)
for y in YEARS:
    secs = {}
    for n in sections:
        sn = sec_by[y][n]
        el = [g for g in sorted(sn) if sn[g]["elig_090"] == 1]
        diffs = [100.0 * (sn[g]["share21_total"] - total_by[y][g]["share21_total"]) for g in el
                 if sn[g]["share21_total"] is not None and total_by[y][g]["share21_total"] is not None]
        secs[n] = {"n": len(el), "reportable": len(el) >= 10,
                   "contrast_median": round(med(diffs), 2) if diffs else None,
                   "share21_total_median": round(med([sn[g]["share21_total"] for g in el if sn[g]["share21_total"] is not None]), 4) if el else None}
    rep = [n for n in sections if secs[n]["reportable"]]
    top = sorted(rep, key=lambda x: -secs[x]["contrast_median"])[:5]
    bot = sorted(rep, key=lambda x: secs[x]["contrast_median"])[:5]
    den_total["sections"][str(y)] = {
        "n_reportable": len(rep),
        "top5": [[x, secs[x]["contrast_median"], secs[x]["n"]] for x in top],
        "bottom5": [[x, secs[x]["contrast_median"], secs[x]["n"]] for x in bot],
        "per_section": secs,
    }
# rank correlation primary vs TOTAL denominator 2024 & 2014
for y in YEARS:
    pr = [n for n in sections if section_res[n][str(y)]["reportable_n_ge10"]]
    den_total["sections"][str(y)]["spearman_vs_primary_sum7_contrast"] = spearman(
        [section_res[n][str(y)]["contrast"]["median"] for n in pr],
        [den_total["sections"][str(y)]["per_section"][n]["contrast_median"] for n in pr]) if len(pr) >= 2 else None

# national change under TOTAL denom already in national_change["total_denom"]

# ---------- unspecified share sensitivity ----------
unspec = {"national": {}, "section_2024": {}}
for y in YEARS:
    tr = total_by[y]
    elig = national[str(y)]["eligible"]
    for thr in (0.10, 0.20, 0.25):
        kk = "le_%02d" % int(thr * 100)
        sub = [g for g in elig if tr[g]["unspecified_share"] is not None and tr[g]["unspecified_share"] <= thr]
        unspec["national"].setdefault(kk, {})[str(y)] = {
            "n": len(sub),
            "median_share21": round(med([tr[g]["share21"] for g in sub]), 4) if sub else None,
            "countries": sub,
        }
for thr in (0.10, 0.20, 0.25):
    kk = "le_%02d" % int(thr * 100)
    secs = {}
    for n in sections:
        sn = sec_by[2024][n]
        diffs = []
        for g in sorted(sn):
            r = sn[g]
            if r["elig_090"] != 1:
                continue
            tr = total_by[2024][g]
            if r["unspecified_share"] is None or r["unspecified_share"] > thr:
                continue
            if tr["unspecified_share"] is None or tr["unspecified_share"] > thr:
                continue
            diffs.append(r["contrast_pp_090"])
        secs[n] = {"n": len(diffs), "reportable": len(diffs) >= 10,
                   "contrast_median": round(med(diffs), 2) if diffs else None}
    rep = [n for n in sections if secs[n]["reportable"]]
    top = sorted(rep, key=lambda x: -secs[x]["contrast_median"])[:5]
    bot = sorted(rep, key=lambda x: secs[x]["contrast_median"])[:5]
    primary = [n for n in sections if section_res[n]["2024"]["reportable_n_ge10"]]
    common = [n for n in rep if n in primary]
    unspec["section_2024"][kk] = {
        "n_reportable": len(rep),
        "top5": [[x, secs[x]["contrast_median"], secs[x]["n"]] for x in top],
        "bottom5": [[x, secs[x]["contrast_median"], secs[x]["n"]] for x in bot],
        "spearman_vs_primary_contrast": spearman(
            [section_res[n]["2024"]["contrast"]["median"] for n in common],
            [secs[n]["contrast_median"] for n in common]) if len(common) >= 2 else None,
        "per_section": secs,
    }

# ---------- b-flag sensitivity (2014 cross-section excluding flag countries; change sign flips) ----------
flag_sens = {"cross_2014": {}, "sign_flip_sections": []}
tr14 = total_by[2014]
el14 = national["2014"]["eligible"]
el14u = [g for g in el14 if g not in FLAG_B_2014]
flag_sens["cross_2014"]["national"] = {
    "excluded": sorted(set(el14) - set(el14u)),
    "n": len(el14u),
    "share21": share_stats([tr14[g]["share21"] for g in el14u], 4, SEED, [(g, tr14[g]["share21"]) for g in el14u]),
}
secs = {}
for n in sections:
    sn = sec_by[2014][n]
    el = [g for g in sorted(sn) if sn[g]["elig_090"] == 1 and g not in FLAG_B_2014]
    diffs = [sn[g]["contrast_pp_090"] for g in el if sn[g]["contrast_pp_090"] is not None]
    secs[n] = {"n": len(el), "reportable": len(el) >= 10,
               "contrast_median": round(med(diffs), 2) if diffs else None}
rep = [n for n in sections if secs[n]["reportable"]]
top = sorted(rep, key=lambda x: -secs[x]["contrast_median"])[:5]
bot = sorted(rep, key=lambda x: secs[x]["contrast_median"])[:5]
primary14 = [n for n in sections if section_res[n]["2014"]["reportable_n_ge10"] and section_res[n]["2014"]["contrast"]]
common = [n for n in rep if n in primary14]
flag_sens["cross_2014"]["sections"] = {
    "n_reportable": len(rep),
    "top5": [[x, secs[x]["contrast_median"], secs[x]["n"]] for x in top],
    "bottom5": [[x, secs[x]["contrast_median"], secs[x]["n"]] for x in bot],
    "spearman_vs_primary_contrast": spearman(
        [section_res[n]["2014"]["contrast"]["median"] for n in common],
        [secs[n]["contrast_median"] for n in common]) if len(common) >= 2 else None,
    "per_section": secs,
}
for n in sections:
    if section_res[n]["change"]["median_sign_flip_unflagged"]:
        flag_sens["sign_flip_sections"].append(n)

# ---------- small counts ----------
small = {"sections_2024": {}, "sections_2014": {}}
for y in YEARS:
    for n in sections:
        sr = section_res[n][str(y)]
        small["sections_%d" % y][n] = {"dge4_median": sr["dge4_median"], "n_lt20": sr["n_dge4_lt20"],
                                       "n_lt10": sr["n_dge4_lt10"], "n_eligible": sr["n_eligible"]}
    small["n_sections_median_dge4_lt20_%d" % y] = sum(1 for n in sections if small["sections_%d" % y][n]["dge4_median"] is not None and small["sections_%d" % y][n]["dge4_median"] < 20)
    small["n_sections_median_dge4_lt10_%d" % y] = sum(1 for n in sections if small["sections_%d" % y][n]["dge4_median"] is not None and small["sections_%d" % y][n]["dge4_median"] < 10)

# ---------- two-digit NACE exploratory (2024) ----------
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

d24 = json.loads((S1 / "_cache" / "hsw_n2_04_NR_all_2024.json").read_text(encoding="utf-8"))
V24, cats24 = unpack(d24)
nace_lab24 = {k: d24["dimension"]["nace_r2"]["category"]["label"][k] for k in cats24["nace_r2"]}
twod = sorted([n for n in nace_lab24 if len(n) == 3])
good24 = set(national["2024"]["eligible"])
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
        tw.append({"nace": n, "label": nace_lab24[n], "n": len(vals), "median_share21": round(med(vals), 4)})
tw_sorted = sorted(tw, key=lambda x: -x["median_share21"])
twod_expl = {
    "year": 2024,
    "note": "2-digit NACE exploratory only, eligibility 2024 TOTAL cov>=0.90, code cov>=0.90, code D_GE4>=20, n countries>=10",
    "codes_total": len(twod),
    "codes_reportable": len(tw),
    "top5_median_share21": tw_sorted[:5],
    "bottom5_median_share21": tw_sorted[-5:],
    "median_range": [tw_sorted[-1]["median_share21"], tw_sorted[0]["median_share21"]] if tw_sorted else None,
}

# ---------- patterns summary ----------
def ci_excl_zero_above(rec):
    return rec and rec["ci95"] and rec["ci95"][0] > 0


def ci_excl_zero_below(rec):
    return rec and rec["ci95"] and rec["ci95"][1] < 0


patterns = {}
for y in YEARS:
    rep = [n for n in sections if section_res[n][str(y)]["reportable_n_ge10"]]
    patterns[str(y)] = {
        "n_reportable_sections": len(rep),
        "contrast_ci_above_zero": [n for n in rep if ci_excl_zero_above(section_res[n][str(y)]["contrast"])],
        "contrast_ci_below_zero": [n for n in rep if ci_excl_zero_below(section_res[n][str(y)]["contrast"])],
        "contrast_ci_contains_zero": [n for n in rep if not ci_excl_zero_above(section_res[n][str(y)]["contrast"]) and not ci_excl_zero_below(section_res[n][str(y)]["contrast"])],
    }
common_rep = [n for n in sections if section_res[n]["2014"]["reportable_n_ge10"] and section_res[n]["2024"]["reportable_n_ge10"]]
patterns["spearman_contrast_2014_vs_2024"] = spearman(
    [section_res[n]["2014"]["contrast"]["median"] for n in common_rep],
    [section_res[n]["2024"]["contrast"]["median"] for n in common_rep])
patterns["spearman_share21_2014_vs_2024"] = spearman(
    [section_res[n]["2014"]["share21"]["median"] for n in common_rep],
    [section_res[n]["2024"]["share21"]["median"] for n in common_rep])
patterns["common_reportable_sections"] = common_rep
patterns["n_sections_change_n_ge10"] = sum(1 for n in sections if section_res[n]["change"]["all"] and section_res[n]["change"]["all"]["n"] >= 10)

# ---------- assertions vs stage 1 ----------
for y in YEARS:
    ys = str(y)
    check(national[ys]["eligible"] == stage1["years"][ys]["good"], "national eligible aligns stage1 %s" % ys)
    check(national[ys]["share21"]["median"] == stage1["years"][ys]["share21_median"], "national median share21 %s" % ys)
    check([national[ys]["share21"]["q1"], national[ys]["share21"]["q3"]] == stage1["years"][ys]["share21_iqr"], "national IQR %s" % ys)
check(national["2014"]["share21_unflagged"]["median"] == stage1["years"]["2014"]["share21_median_unflagged"], "2014 unflagged median")
check(national_change["all"]["n"] == stage1["change"]["TOTAL"]["n"] == 15, "national change n=15")
check(national_change["all"]["median"] == stage1["change"]["TOTAL"]["median_change_pp"] == 1.34, "national change median 1.34")
check(national_change["all"]["n_above"] == 9 and national_change["all"]["n_below"] == 6, "national change up/down 9/6")
check(national_change["unflagged"]["n"] == 12 and national_change["unflagged"]["median"] == 0.5 and national_change["unflagged"]["n_above"] == 6, "national unflagged change 12 / 0.50 / 6 up")
check(national_change["unflagged"]["n_below"] == 6, "national unflagged 6 down")
for (y, n, medv, nn, ab) in [(2014, "B", 7.96, 15, 14), (2024, "B", 11.1, 17, 14),
                              (2014, "I", -6.58, 18, 1), (2024, "I", -6.81, 18, 1),
                              (2014, "A", 7.73, 17, 15), (2024, "A", 6.59, 18, 14)]:
    rec = section_res[n][str(y)]["contrast"]
    check(rec["median"] == medv and rec["n"] == nn and rec["n_above"] == ab, "contrast %s %s median/n/above" % (n, y))
for (n, medv, nn, up, dn) in [("B", 1.56, 15, 9, 6), ("A", 0.26, 17, 9, 8), ("I", 1.28, 16, 10, 6), ("N", 2.79, 15, 12, 3), ("K", 3.82, 17, 11, 6)]:
    rec = section_res[n]["change"]["all"]
    check(rec["median"] == medv and rec["n"] == nn and rec["n_above"] == up and rec["n_below"] == dn, "change %s median/n/up/down" % n)
check(section_res["B"]["change"]["unflagged"]["n"] == 13 and section_res["B"]["change"]["unflagged"]["median"] == 1.56, "change B unflagged 13 / 1.56")
for (y, n, medv, nn) in [(2014, "B", 0.518, 15), (2024, "B", 0.593, 17), (2024, "A", 0.5473, 18), (2024, "I", 0.3853, 18),
                         (2014, "T", 0.5788, 8)]:
    rec = section_res[n][str(y)]
    check(rec["n_eligible"] == nn and rec["share21"]["median"] == medv, "section share %s %s median/n" % (n, y))
check(section_res["T"]["2014"]["reportable_n_ge10"] is False and section_res["T"]["2014"]["n_eligible"] == 8, "2014 T n=8 not reportable")
top5_24 = [[x, section_res[x]["2024"]["contrast"]["median"], section_res[x]["2024"]["contrast"]["n"], section_res[x]["2024"]["contrast"]["n_above"]]
           for x in sorted([n for n in sections if section_res[n]["2024"]["reportable_n_ge10"]],
                           key=lambda x: -section_res[x]["2024"]["contrast"]["median"])[:5]]
bot5_24 = [[x, section_res[x]["2024"]["contrast"]["median"], section_res[x]["2024"]["contrast"]["n"], section_res[x]["2024"]["contrast"]["n_above"]]
           for x in sorted([n for n in sections if section_res[n]["2024"]["reportable_n_ge10"]],
                           key=lambda x: section_res[x]["2024"]["contrast"]["median"])[:5]]
check(top5_24 == stage1["top5_contrast_2024"], "top5 contrast 2024 aligns stage1")
check(bot5_24 == stage1["bottom5_contrast_2024"], "bottom5 contrast 2024 aligns stage1")
for n in sections:
    for y in YEARS:
        sid = stage1["years"][str(y)]["industry"][n]
        check(section_res[n][str(y)]["n_eligible"] == sid["n_good_nat"], "n_good_nat aligns stage1 %s %s" % (n, y))
        check(section_res[n][str(y)]["share21"]["median"] == sid["median_share21"], "median aligns stage1 %s %s" % (n, y))
        # contrast median aligns stage1
        c1 = stage1["contrast"][n].get(str(y))
        c2 = section_res[n][str(y)]["contrast"]
        if c1 and c2:
            check(c2["median"] == c1["median_diff_pp"] and c2["n"] == c1["n"] and c2["n_above"] == c1["n_above"], "contrast aligns stage1 %s %s" % (n, y))

fails = [a for a in assertions if not a["pass"]]

results = {
    "meta": {
        "dataset": "hsw_n2_04", "title": "Accidents at work by days lost and NACE Rev. 2 activity",
        "doi": "10.2908/HSW_N2_04", "updated": "2026-09-25", "years": list(YEARS),
        "unit": "NR", "bands": BANDS, "long": LONG,
        "primary_denominator": "sum of seven duration bands (non-fatal accidents)",
        "sensitivity_denominator": "official reported TOTAL (includes fatal and other accidents, not interchangeable)",
        "share21_definition": "long4 / sum7 where long4 = D21-M1 + M1-3 + M3-6 + D_GE183_PI",
        "coverage_definition": "sum7 / D_GE4",
        "unspecified_definition": "2014 NSP and 2024 UNK merged as unspecified duration; residual_n / D_GE4",
        "thresholds": list(THRESHOLDS), "primary_threshold": 0.90,
        "min_section_count": 10, "seed": SEED, "bootstrap_B": B, "permutations": BP,
        "flag_b_2014_countries": FLAG_B_2014,
        "bootstrap_note": "country-cluster bootstrap resampling countries with replacement; quantiles from sorted bootstrap distribution at 0.025 and 0.975 by index",
        "test_note": "Wilcoxon signed-rank normal approximation with tie correction; sign-flip permutation on mean and median; exact two-sided sign test; BH q across 21 NACE sections",
    },
    "assertions": {"total": len(assertions), "failed": len(fails), "fails": fails, "checks": assertions},
    "national": national,
    "national_change": national_change,
    "sections": section_res,
    "threshold_sensitivity": thr_sens,
    "denominator_total_sensitivity": den_total,
    "unspecified_sensitivity": unspec,
    "flag_b_sensitivity": flag_sens,
    "small_counts": small,
    "twod_exploratory_2024": twod_expl,
    "patterns": patterns,
}
(S2 / "results_stage2.json").write_text(json.dumps(results, ensure_ascii=False, indent=1), encoding="utf-8")

print("ASSERTIONS", len(assertions), "FAILS", len(fails), fails[:5])
print("national 2014", national["2014"]["share21"])
print("national 2024", national["2024"]["share21"])
print("national change", {k: national_change["all"][k] for k in ["n", "median", "ci95", "n_above", "n_below", "wilcoxon", "sign_test"]})
print("unflagged", {k: national_change["unflagged"][k] for k in ["n", "median", "ci95", "n_above", "n_below", "wilcoxon", "sign_test"]})
print("patterns", patterns)
print("twod_expl", twod_expl["codes_reportable"], twod_expl["top5_median_share21"][:2], twod_expl["bottom5_median_share21"][-2:])
print("change sign flips", flag_sens["sign_flip_sections"])
for n in ["B", "A", "L", "F", "I", "G", "Q", "C", "N", "T", "U", "K"]:
    r24 = section_res[n]["2024"]
    c24 = r24["contrast"]
    r14 = section_res[n]["2014"]
    c14 = r14["contrast"]
    print(n, "2024 n", r24["n_eligible"], "sh", r24["share21"]["median"], "con", c24["median"], "ci", c24["ci95"], "qW", c24.get("q_wilcoxon_bh"),
          "| 2014 n", r14["n_eligible"], "sh", r14["share21"]["median"], "con", c14["median"] if c14 else None, "ci", c14["ci95"] if c14 else None,
          "| chg n", section_res[n]["change"]["all"]["n"] if section_res[n]["change"]["all"] else None, "med", section_res[n]["change"]["all"]["median"] if section_res[n]["change"]["all"] else None,
          "unfl", section_res[n]["change"]["unflagged"]["median"] if section_res[n]["change"]["unflagged"] else None)
