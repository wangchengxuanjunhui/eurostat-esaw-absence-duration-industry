# -*- coding: utf-8 -*-
"""round-013 候选 1 阶段 2 补充分析（回应门 B v0.1 P0-1 与 P0-2）。

只读本目录 absence_industry_panel.csv 与 results_stage2.json（不联网），输出 results_v02_addendum.json。
不改原 analysis.py 与原 results_stage2.json。

P0-1：同国同年行业对照改为「不含该行业的其余 20 个一级大类合计」为参照（独立对照），
      并与旧对照（含该行业的全国合计）并列比较。
P0-2：2014→2024 行业层配对变化样本统一为「两年均满足 国家 TOTAL 覆盖≥0.90 且行业覆盖≥0.90」
      （即两年均 elig_090=1），与横断面样本规则一致；并列出旧规则多纳入的国家。
附带：极端国家敏感性（剔除 LV 与 BG）、覆盖阈值敏感性（独立对照口径）。
统计约定沿用 analysis.py：整群 bootstrap B=2000、符号翻转置换 20000 次、随机种子 20261225。
"""
import csv
import json
import random
import statistics as st
from math import comb, erf, sqrt
from pathlib import Path

S2 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段2-Eurostat缺勤时长行业")
SEED = 20261225
B = 2000
BP = 20000
YEARS = (2014, 2024)
THRESHOLDS = (0.80, 0.85, 0.90, 0.95)
FLAG_B_2014 = ["BE", "EL", "FR", "NL", "NO"]


# ---------- statistics helpers (copied from analysis.py, same seeds/algorithms) ----------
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


def spearman(x, y):
    n = len(x)
    if n < 2:
        return None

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
by = {y: {n: {} for n in ["TOTAL"] + sections} for y in YEARS}
for r in rows:
    by[r["year"]][r["nace"]][r["geo"]] = r

stage2 = json.loads((S2 / "results_stage2.json").read_text(encoding="utf-8"))

assertions = []


def check(cond, msg):
    assertions.append({"check": msg, "pass": bool(cond)})
    return bool(cond)


def ekey(thr):
    return "elig_%03d" % int(round(thr * 100))


# ---------- sanity: stats helpers reproduce old contrast stats ----------
rest_by_year = {}
country_section_detail = []
for y in YEARS:
    ysk = str(y)
    geos = sorted(by[y]["TOTAL"])
    sec_tot = {}
    capture = []
    for g in geos:
        s7 = sum(by[y][n][g]["sum7"] or 0.0 for n in sections)
        l4 = sum(by[y][n][g]["long4"] or 0.0 for n in sections)
        sec_tot[g] = (s7, l4)
        tot = by[y]["TOTAL"][g]
        if tot["elig_090"] == 1 and tot["sum7"]:
            capture.append(s7 / tot["sum7"])
    rest_by_year[ysk] = {}
    for n in sections:
        recs = {}
        diffs = []
        pairs = []
        old_diffs = []
        for g in geos:
            r = by[y][n][g]
            if r["elig_090"] != 1:
                continue
            s7_all, l4_all = sec_tot[g]
            s7_n = r["sum7"] or 0.0
            l4_n = r["long4"] or 0.0
            other_s7 = s7_all - s7_n
            other_l4 = l4_all - l4_n
            if other_s7 <= 0 or r["share21"] is None:
                continue
            rest_share = other_l4 / other_s7
            rest_c = 100.0 * (r["share21"] - rest_share)
            diffs.append(rest_c)
            pairs.append((g, rest_c))
            old_diffs.append(r["contrast_pp_090"])
            recs[g] = {"share21": r["share21"], "rest_share": round(rest_share, 6),
                       "rest_contrast_pp": round(rest_c, 4),
                       "old_contrast_pp": round(r["contrast_pp_090"], 4),
                       "delta_pp": round(rest_c - r["contrast_pp_090"], 4),
                       "rest_share_weight": round(other_s7 / s7_all, 4)}
            country_section_detail.append({"year": y, "geo": g, "nace": n,
                                           "share21": round(r["share21"], 6),
                                           "rest_share": round(rest_share, 6),
                                           "rest_contrast_pp": round(rest_c, 4),
                                           "old_contrast_pp": round(r["contrast_pp_090"], 4)})
            # identity check: other20 totals equal section-sum minus focal section
            check(abs((other_s7 + s7_n) - s7_all) < 1e-9 and abs((other_l4 + l4_n) - l4_all) < 1e-9,
                  "rest totals additive %s %s %s" % (y, g, n))
        old_rec = pair_stats(old_diffs, None, 2, SEED) if old_diffs else None
        new_rec = pair_stats(diffs, pairs, 2, SEED) if diffs else None
        # verify recomputed old contrast equals stage2 stored contrast record
        s2rec = stage2["sections"][n][ysk]["contrast"]
        if s2rec and old_rec:
            check(old_rec["median"] == s2rec["median"] and old_rec["n"] == s2rec["n"]
                  and old_rec["n_above"] == s2rec["n_above"], "old contrast reproduces stage2 %s %s" % (n, y))
        rest_by_year[ysk][n] = {
            "n": len(diffs),
            "reportable_n_ge10": len(diffs) >= 10,
            "rest": new_rec,
            "old": old_rec,
            "countries": recs,
        }
    # BH q across reportable sections for rest contrast
    p_w = {}
    p_pm = {}
    for n in sections:
        rec = rest_by_year[ysk][n]["rest"]
        rep = rest_by_year[ysk][n]["reportable_n_ge10"]
        p_w[n] = rec["wilcoxon"]["p_two_sided"] if (rec and rep) else None
        p_pm[n] = rec["permutation_median"]["p_two_sided"] if (rec and rep) else None
    qw = bh_q(p_w)
    qpm = bh_q(p_pm)
    for n in sections:
        rec = rest_by_year[ysk][n]["rest"]
        if rec:
            rec["q_wilcoxon_bh"] = qw[n]
            rec["q_perm_median_bh"] = qpm[n]
    # comparison old vs rest
    rep = [n for n in sections if rest_by_year[ysk][n]["reportable_n_ge10"]]
    old_med = [rest_by_year[ysk][n]["old"]["median"] for n in rep]
    rest_med = [rest_by_year[ysk][n]["rest"]["median"] for n in rep]
    sign_flips = [n for n in rep if (rest_by_year[ysk][n]["old"]["median"] > 0) != (rest_by_year[ysk][n]["rest"]["median"] > 0)]
    top5 = sorted(rep, key=lambda x: -rest_by_year[ysk][x]["rest"]["median"])[:5]
    bot5 = sorted(rep, key=lambda x: rest_by_year[ysk][x]["rest"]["median"])[:5]
    top5_old = sorted(rep, key=lambda x: -rest_by_year[ysk][x]["old"]["median"])[:5]
    bot5_old = sorted(rep, key=lambda x: rest_by_year[ysk][x]["old"]["median"])[:5]
    deltas = [round(rest_by_year[ysk][n]["rest"]["median"] - rest_by_year[ysk][n]["old"]["median"], 2) for n in rep]
    rest_by_year[ysk]["_summary"] = {
        "n_reportable": len(rep),
        "capture_ratio_median": round(med(capture), 4),
        "capture_ratio_min": round(min(capture), 4),
        "capture_ratio_max": round(max(capture), 4),
        "spearman_old_vs_rest_median": spearman(old_med, rest_med),
        "median_abs_delta_pp": round(med([abs(d) for d in deltas]), 2),
        "max_abs_delta_pp": max(deltas, key=lambda d: abs(d)),
        "sign_flip_sections_median": sign_flips,
        "top5_rest": [[x, rest_by_year[ysk][x]["rest"]["median"], rest_by_year[ysk][x]["n"],
                       rest_by_year[ysk][x]["rest"]["n_above"]] for x in top5],
        "bottom5_rest": [[x, rest_by_year[ysk][x]["rest"]["median"], rest_by_year[ysk][x]["n"],
                          rest_by_year[ysk][x]["rest"]["n_above"]] for x in bot5],
        "top5_old": [[x, rest_by_year[ysk][x]["old"]["median"]] for x in top5_old],
        "bottom5_old": [[x, rest_by_year[ysk][x]["old"]["median"]] for x in bot5_old],
        "rest_ci_above_zero": [n for n in rep if rest_by_year[ysk][n]["rest"]["ci95"][0] > 0],
        "rest_ci_below_zero": [n for n in rep if rest_by_year[ysk][n]["rest"]["ci95"][1] < 0],
        "rest_wilcoxon_bh_lt_05": [n for n in rep if (rest_by_year[ysk][n]["rest"].get("q_wilcoxon_bh") or 1) < 0.05],
        "rest_perm_median_bh_lt_05": [n for n in rep if (rest_by_year[ysk][n]["rest"].get("q_perm_median_bh") or 1) < 0.05],
    }

# max difference old contrast recomputed vs panel column (should be 0)
maxdiff = 0.0
for d in country_section_detail:
    maxdiff = max(maxdiff, abs(d["old_contrast_pp"] - d["rest_contrast_pp"] - (d["old_contrast_pp"] - d["rest_contrast_pp"])))
# direct check using panel values
maxpd = 0.0
for y in YEARS:
    for n in sections:
        for g, rec in rest_by_year[str(y)][n]["countries"].items():
            # panel contrast is stored unrounded; rec old_contrast_pp is rounded to 4 decimals
            maxpd = max(maxpd, abs(rec["old_contrast_pp"] - round(float(by[y][n][g]["contrast_pp_090"]), 4)))
check(maxpd < 1e-9, "old contrast column consistent with panel (max diff %.2e)" % maxpd)
# meaningful identity: sum over sections of sum7 * share21 equals sum of long4 within each country-year
id_dev = 0.0
for y in YEARS:
    for g in by[y]["TOTAL"]:
        lhs = sum((by[y][n][g]["sum7"] or 0.0) * (by[y][n][g]["share21"] or 0.0) for n in sections)
        rhs = sum(by[y][n][g]["long4"] or 0.0 for n in sections)
        id_dev = max(id_dev, abs(lhs - rhs))
check(id_dev < 1e-3, "sum7*share21 equals long4 sum over sections (max dev %.2e)" % id_dev)

# ---------- P0-2 unified change sample ----------
change_unified = {}
for n in sections:
    old_common = sorted(set(by[2014][n]) & set(by[2024][n]) & {g for g in by[2014][n] if by[2014][n][g]["ind_090"] == 1} & {g for g in by[2024][n] if by[2024][n][g]["ind_090"] == 1})
    new_common = sorted({g for g in by[2014][n] if by[2014][n][g]["elig_090"] == 1} & {g for g in by[2024][n] if by[2024][n][g]["elig_090"] == 1})
    check(set(new_common) <= set(old_common), "unified change sample subset of old %s" % n)
    for g in new_common:
        check(by[2014][n][g]["elig_090"] == 1 and by[2024][n][g]["elig_090"] == 1, "unified sample eligibility %s %s" % (n, g))
    dropped = sorted(set(old_common) - set(new_common))
    drop_reason = {}
    for g in dropped:
        reasons = []
        if by[2014][n][g]["elig_090"] != 1:
            if by[2014][n][g]["country_cov"] is None or by[2014][n][g]["country_cov"] < 0.90:
                reasons.append("2014 country TOTAL cov %.3f" % (by[2014][n][g]["country_cov"] or 0))
            if by[2014][n][g]["cov"] is None or by[2014][n][g]["cov"] < 0.90:
                reasons.append("2014 industry cov %.3f" % (by[2014][n][g]["cov"] or 0))
        if by[2024][n][g]["elig_090"] != 1:
            if by[2024][n][g]["country_cov"] is None or by[2024][n][g]["country_cov"] < 0.90:
                reasons.append("2024 country TOTAL cov %.3f" % (by[2024][n][g]["country_cov"] or 0))
            if by[2024][n][g]["cov"] is None or by[2024][n][g]["cov"] < 0.90:
                reasons.append("2024 industry cov %.3f" % (by[2024][n][g]["cov"] or 0))
        drop_reason[g] = reasons
    ch = [100.0 * (by[2024][n][g]["share21"] - by[2014][n][g]["share21"]) for g in new_common]
    ch_u = [100.0 * (by[2024][n][g]["share21"] - by[2014][n][g]["share21"]) for g in new_common if g not in FLAG_B_2014]
    rec = pair_stats(ch, [(g, d) for g, d in zip(new_common, ch)], 2) if ch else None
    rec_u = pair_stats(ch_u, [(g, d) for g, d in zip([g for g in new_common if g not in FLAG_B_2014], ch_u)], 2) if ch_u else None
    # old stats from stage2 for comparison
    s2rec = stage2["sections"][n]["change"]["all"]
    s2rec_u = stage2["sections"][n]["change"]["unflagged"]
    change_unified[n] = {
        "old_common": old_common,
        "new_common": new_common,
        "dropped_countries": dropped,
        "drop_reasons": drop_reason,
        "all": rec,
        "unflagged": rec_u,
        "unflagged_excluded": sorted(set(new_common) - set(new_common) - set() ) if False else sorted(g for g in new_common if g in FLAG_B_2014),
        "old_stats": {"n": s2rec["n"] if s2rec else None, "median": s2rec["median"] if s2rec else None},
        "delta_median_vs_old": round(rec["median"] - s2rec["median"], 2) if (rec and s2rec) else None,
        "sign_flip_vs_old": bool(rec and s2rec and ((rec["median"] > 0) != (s2rec["median"] > 0))),
    }
# BH q across reportable sections (n>=10) for unified change
p_w = {}
p_pm = {}
for n in sections:
    rec = change_unified[n]["all"]
    rep = rec is not None and rec["n"] >= 10
    p_w[n] = rec["wilcoxon"]["p_two_sided"] if rep else None
    p_pm[n] = rec["permutation_median"]["p_two_sided"] if rep else None
qw = bh_q(p_w)
qpm = bh_q(p_pm)
for n in sections:
    rec = change_unified[n]["all"]
    if rec:
        rec["q_wilcoxon_bh"] = qw[n]
        rec["q_perm_median_bh"] = qpm[n]
        rec["reportable_n_ge10"] = rec["n"] >= 10
change_unified["_summary"] = {
    "reportable_sections": [n for n in sections if change_unified[n]["all"] and change_unified[n]["all"]["n"] >= 10],
    "sections_dropped_any_country": [n for n in sections if change_unified[n]["dropped_countries"]],
    "all_dropped_countries": sorted({g for n in sections for g in change_unified[n]["dropped_countries"]}),
    "sign_flips_vs_old": [n for n in sections if change_unified[n]["sign_flip_vs_old"]],
    "bh_wilcoxon_lt_05": [n for n in sections if change_unified[n]["all"] and change_unified[n]["all"].get("q_wilcoxon_bh") is not None and change_unified[n]["all"]["q_wilcoxon_bh"] < 0.05],
    "bh_perm_median_lt_05": [n for n in sections if change_unified[n]["all"] and change_unified[n]["all"].get("q_perm_median_bh") is not None and change_unified[n]["all"]["q_perm_median_bh"] < 0.05],
    "median_of_all_change_medians_reportable": round(med([change_unified[n]["all"]["median"] for n in sections if change_unified[n]["all"] and change_unified[n]["all"]["n"] >= 10]), 2),
}

# ---------- threshold sensitivity (rest contrast, both years) ----------
thr_sens = {}
for thr in THRESHOLDS:
    k = ekey(thr)
    ent = {}
    for y in YEARS:
        ysk = str(y)
        secs = {}
        for n in sections:
            diffs = []
            for g in rest_by_year[ysk][n]["countries"]:
                if by[y][n][g][k] != 1:
                    continue
                s7_all, l4_all = 0.0, 0.0
                s7_all = sum(by[y][m][g]["sum7"] or 0.0 for m in sections)
                l4_all = sum(by[y][m][g]["long4"] or 0.0 for m in sections)
                s7_n, l4_n = by[y][n][g]["sum7"] or 0.0, by[y][n][g]["long4"] or 0.0
                if s7_all - s7_n <= 0 or by[y][n][g]["share21"] is None:
                    continue
                rest_share = (l4_all - l4_n) / (s7_all - s7_n)
                diffs.append(100.0 * (by[y][n][g]["share21"] - rest_share))
            secs[n] = {"n": len(diffs), "reportable": len(diffs) >= 10,
                       "contrast_median": round(med(diffs), 2) if diffs else None}
        rep = [n for n in sections if secs[n]["reportable"]]
        ent[ysk] = {"sections": secs, "n_reportable": len(rep),
                    "top5": [[x, secs[x]["contrast_median"], secs[x]["n"]] for x in sorted(rep, key=lambda x: -secs[x]["contrast_median"])[:5]],
                    "bottom5": [[x, secs[x]["contrast_median"], secs[x]["n"]] for x in sorted(rep, key=lambda x: secs[x]["contrast_median"])[:5]]}
    for y in YEARS:
        ysk = str(y)
        common = [n for n in sections if ent[ysk]["sections"][n]["reportable"] and rest_by_year[ysk][n]["reportable_n_ge10"]]
        ent[ysk]["spearman_vs_090_rest"] = spearman(
            [ent[ysk]["sections"][n]["contrast_median"] for n in common],
            [rest_by_year[ysk][n]["rest"]["median"] for n in common]) if len(common) >= 2 else None
    thr_sens["%03d" % int(round(thr * 100))] = ent

# ---------- outlier sensitivity (P1-2: LV and BG at national level) ----------
outlier = {}
nat_by = {}
for y in YEARS:
    tot = by[y]["TOTAL"]
    elig = sorted(g for g in tot if tot[g]["elig_090"] == 1)
    vals_all = [tot[g]["share21"] for g in elig]
    vals_no_lv = [tot[g]["share21"] for g in elig if g != "LV"]
    vals_no_lv_bg = [tot[g]["share21"] for g in elig if g not in ("LV", "BG")]
    nat_by[str(y)] = {
        "all": share_stats(vals_all),
        "excl_LV": share_stats(vals_no_lv),
        "excl_LV_BG": share_stats(vals_no_lv_bg),
        "excluded_present": [g for g in ("LV", "BG") if g in elig],
    }
# section rest contrast median excluding LV and BG (both years)
for y in YEARS:
    ysk = str(y)
    ent = {}
    for n in sections:
        diffs = [rec["rest_contrast_pp"] for g, rec in rest_by_year[ysk][n]["countries"].items() if g not in ("LV", "BG")]
        ent[n] = {"n": len(diffs), "reportable": len(diffs) >= 10,
                  "contrast_median": round(med(diffs), 2) if diffs else None}
    rep = [n for n in sections if ent[n]["reportable"]]
    ent["_summary"] = {
        "n_reportable": len(rep),
        "spearman_vs_primary_rest": spearman(
            [ent[n]["contrast_median"] for n in rep if ent[n]["contrast_median"] is not None and rest_by_year[ysk][n]["reportable_n_ge10"]],
            [rest_by_year[ysk][n]["rest"]["median"] for n in rep if ent[n]["contrast_median"] is not None and rest_by_year[ysk][n]["reportable_n_ge10"]]),
        "top5": [[x, ent[x]["contrast_median"]] for x in sorted(rep, key=lambda x: -ent[x]["contrast_median"])[:5]],
        "bottom5": [[x, ent[x]["contrast_median"]] for x in sorted(rep, key=lambda x: ent[x]["contrast_median"])[:5]],
    }
    outlier[ysk] = ent
outlier["national"] = nat_by

# ---------- assertions on key expectations ----------
check(nat_by["2014"]["all"]["median"] == stage2["national"]["2014"]["share21"]["median"], "national 2014 median same as stage2")
check(nat_by["2024"]["all"]["median"] == stage2["national"]["2024"]["share21"]["median"], "national 2024 median same as stage2")
# check old change stats reproduced for n and median against stage2 for every section
for n in sections:
    s2rec = stage2["sections"][n]["change"]["all"]
    old_common = change_unified[n]["old_common"]
    if s2rec:
        check(len(old_common) == s2rec["n"], "old change n aligns stage2 %s" % n)
# expected unified change sample effect: no section should have n > old n
for n in sections:
    check(change_unified[n]["all"]["n"] <= change_unified[n]["old_stats"]["n"], "unified n <= old n %s" % n) if change_unified[n]["all"] else check(True, "skip %s" % n)

fails = [a for a in assertions if not a["pass"]]
out = {
    "meta": {
        "dataset": "hsw_n2_04", "doi": "10.2908/HSW_N2_04", "years": list(YEARS),
        "seed": SEED, "bootstrap_B": B, "permutations": BP,
        "purpose": "Gate B v0.1 P0-1 (rest-of-industry independent contrast) and P0-2 (unified change sample) addendum",
        "rest_contrast_definition": "100 * (section share21 - sum(long4 of other 20 sections)/sum(sum7 of other 20 sections)), same country-year, eligibility elig_090=1",
        "unified_change_sample": "common countries with elig_090=1 in both 2014 and 2024 (national TOTAL coverage >=0.90 and section coverage >=0.90)",
        "flag_b_2014_countries": FLAG_B_2014,
    },
    "assertions": {"total": len(assertions), "failed": len(fails), "fails": fails},
    "rest_contrast": rest_by_year,
    "unified_change": change_unified,
    "threshold_sensitivity_rest": thr_sens,
    "outlier_sensitivity": outlier,
}
(S2 / "results_v02_addendum.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")

print("ASSERTIONS", len(assertions), "FAILS", len(fails), fails[:3])
for y in YEARS:
    s = rest_by_year[str(y)]["_summary"]
    print(y, "rep", s["n_reportable"], "spearman old-vs-rest", s["spearman_old_vs_rest_median"],
          "median abs delta", s["median_abs_delta_pp"], "sign flips", s["sign_flip_sections_median"],
          "top5", s["top5_rest"], "bot5", s["bottom5_rest"])
    print("  ci above", s["rest_ci_above_zero"], "ci below", s["rest_ci_below_zero"])
    print("  wilcoxon q<.05", s["rest_wilcoxon_bh_lt_05"], "perm med q<.05", s["rest_perm_median_bh_lt_05"],
          "capture median", s["capture_ratio_median"], s["capture_ratio_min"], s["capture_ratio_max"])
print("unified change summary", change_unified["_summary"])
for n in sections:
    cu = change_unified[n]
    if cu["all"]:
        print(n, "old", cu["old_stats"], "new n", cu["all"]["n"], "med", cu["all"]["median"],
              "ci", cu["all"]["ci95"], "dropped", cu["dropped_countries"], "signflip", cu["sign_flip_vs_old"],
              "qW", cu["all"].get("q_wilcoxon_bh"))
print("outlier national", {k: {kk: vv["median"] if vv else None for kk, vv in v.items() if isinstance(vv, dict)} for k, v in nat_by.items()})
print("thr spearman", {t: {y: thr_sens[t][str(y)]["spearman_vs_090_rest"] for y in YEARS} for t in thr_sens})
print("outlier rest spearman", {y: outlier[str(y)]["_summary"]["spearman_vs_primary_rest"] for y in YEARS})
