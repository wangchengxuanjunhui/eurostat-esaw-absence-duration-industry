# -*- coding: utf-8 -*-
"""退稿处理车道 R-01 · 内容升级 U4：汇总稳健性与敏感性分析（Injury Epidemiology 改投）。

只读冻结面板 阶段2-Eurostat缺勤时长行业/absence_industry_panel.csv，并以阶段 2
结果 results_stage2.json、results_v02_addendum.json 与阶段 3 的 U1、U2 结果
JSON 作对账锚点。不联网、不改原始数据、不改旧稿。汇总覆盖阈值、TOTAL 分母、
未指明残差阈值、2014 断序列旗标、极端国家、小计数、留一国家、U1 部分识别界
与 U2 天数换算假设的稳健性与敏感性分析。

输出 upgrade_U4_robustness.json，供英文升级稿、STROBE 清单与数字对账引用。
"""
import csv
import json
import statistics as st
from pathlib import Path

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
S2 = BASE / "阶段2-Eurostat缺勤时长行业"
S3 = BASE / "阶段3-Eurostat缺勤时长行业"
PANEL = S2 / "absence_industry_panel.csv"
OUT_JSON = S3 / "upgrade_U4_robustness.json"

YEARS = (2014, 2024)
THRESHOLDS = (0.80, 0.85, 0.90, 0.95)
FLAG_B_2014 = ["BE", "EL", "FR", "NL", "NO"]
MAIN_FLAG_2014 = ["BE", "FR", "NL"]
EXTREME = ["LV", "BG"]

NUM = ["dge4", "total", "fat", "nsp", "unk", "residual_n", "sum7", "long4", "cov",
       "share21", "unspecified_share", "share21_total", "country_cov",
       "country_share21", "contrast_pp_090"]
INT = ["year", "is_total", "flag_b_country", "flag_b_nace", "valid_share",
       "dge4_ge20", "elig_080", "elig_085", "elig_090", "elig_095", "ind_090"]

checks = []


def check(cond, name, value):
    rec = {"name": name, "value": value, "pass": bool(cond)}
    checks.append(rec)
    return bool(cond)


def r4(x):
    return None if x is None else round(x, 4)


def r2(x):
    return None if x is None else round(x, 2)


def med(xs):
    return st.median(xs) if xs else None


def q4r(xs):
    xs = sorted(xs)
    if not xs:
        return None, None, None
    if len(xs) == 1:
        return xs[0], xs[0], xs[0]
    q = st.quantiles(xs, n=4, method="inclusive")
    return xs and st.median(xs), q[0], q[2]


def spearman(x, y):
    n = len(x)
    if n < 2:
        return None

    def rank(v):
        order = sorted(range(n), key=lambda i: v[i])
        rk = [0.0] * n
        i = 0
        while i < n:
            j = i
            while j + 1 < n and v[order[j + 1]] == v[order[i]]:
                j += 1
            avg = (i + j) / 2.0 + 1.0
            for k in range(i, j + 1):
                rk[order[k]] = avg
            i = j + 1
        return rk

    rx, ry = rank(x), rank(y)
    mx, my = sum(rx) / n, sum(ry) / n
    num = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    den = (sum((a - mx) ** 2 for a in rx) * sum((b - my) ** 2 for b in ry)) ** 0.5
    return round(num / den, 4) if den > 0 else None


def flag_key(thr):
    return "elig_%03d" % int(round(thr * 100))


def load_panel():
    rows = []
    with open(PANEL, newline="", encoding="utf-8-sig") as fh:
        for r in csv.DictReader(fh):
            rr = dict(r)
            for k in NUM:
                rr[k] = float(rr[k]) if rr[k] not in ("", None) else None
            for k in INT:
                rr[k] = int(float(rr[k])) if rr[k] not in ("", None) else None
            rows.append(rr)
    return rows


rows = load_panel()
by = {(r["year"], r["nace"], r["geo"]): r for r in rows}
sections = sorted({r["nace"] for r in rows if r["nace"] != "TOTAL"})
GEOS = {y: sorted({r["geo"] for r in rows if r["year"] == y and r["nace"] == "TOTAL"})
        for y in YEARS}
BOTH_GEOS = sorted(set(GEOS[2014]) & set(GEOS[2024]))

s2 = json.loads((S2 / "results_stage2.json").read_text(encoding="utf-8"))
add = json.loads((S2 / "results_v02_addendum.json").read_text(encoding="utf-8"))
u1 = json.loads((S3 / "upgrade_U1_partial_bounds.json").read_text(encoding="utf-8"))
u2 = json.loads((S3 / "upgrade_U2_burden_conversion.json").read_text(encoding="utf-8"))


def section_totals(year):
    out = {}
    for g in GEOS[year]:
        s7 = sum(by[(year, n, g)]["sum7"] or 0.0 for n in sections)
        l4 = sum(by[(year, n, g)]["long4"] or 0.0 for n in sections)
        rn = sum(by[(year, n, g)]["residual_n"] or 0.0 for n in sections)
        out[g] = (s7, l4, rn)
    return out


def rest_contrasts(year, flag, exclude=()):
    """行业外对照：行业 share21 减同国同年其余 20 个一级行业合并 share21（百分点）。

    入选行为 r[flag] == 1 且 share21 非空且其余行业 sum7 大于 0。其余 20 个行业
    的 long4 与 sum7 取该年该国全部一级行业行（不按 eligible 过滤），与 v0.2
    补充分析口径一致。同时返回常规对照（行业减全国 TOTAL）中位数。
    """
    tot = section_totals(year)
    out = {}
    for n in sections:
        rest_vals, conv_vals = [], []
        for g in GEOS[year]:
            if g in exclude:
                continue
            r = by[(year, n, g)]
            if r[flag] != 1 or r["share21"] is None:
                continue
            s7, l4, _ = tot[g]
            os7 = s7 - (r["sum7"] or 0.0)
            ol4 = l4 - (r["long4"] or 0.0)
            if os7 <= 0:
                continue
            rest_vals.append(100.0 * (r["share21"] - ol4 / os7))
            if r["country_share21"] is not None:
                conv_vals.append(100.0 * (r["share21"] - r["country_share21"]))
        out[n] = {
            "n": len(rest_vals),
            "rest_median": med(rest_vals),
            "conv_median": med(conv_vals),
            "n_above": sum(1 for v in rest_vals if v > 0),
            "n_below": sum(1 for v in rest_vals if v < 0),
        }
    return out


def reportable_sections(rc):
    return [n for n in sections if rc[n]["n"] >= 10]


# ---------- A. primary anchors (frozen panel reproduces stage 2 / v0.2 primary) ----------
nat_main = {}
for y in YEARS:
    elig = [by[(y, "TOTAL", g)] for g in GEOS[y] if by[(y, "TOTAL", g)]["elig_090"] == 1]
    elig.sort(key=lambda r: r["geo"])
    vals = [r["share21"] for r in elig]
    m, q1, q3 = q4r(vals)
    nat_main[str(y)] = {
        "n": len(elig),
        "countries": [r["geo"] for r in elig],
        "median_share21": r4(m),
        "q1": r4(q1),
        "q3": r4(q3),
        "mean": r4(sum(vals) / len(vals)),
    }
common15 = [g for g in BOTH_GEOS
            if by[(2014, "TOTAL", g)]["elig_090"] == 1 and by[(2024, "TOTAL", g)]["elig_090"] == 1]
paired15 = [100.0 * (by[(2024, "TOTAL", g)]["share21"] - by[(2014, "TOTAL", g)]["share21"])
            for g in common15]
primary_paired = {
    "n": len(common15),
    "countries": common15,
    "median_change_pp": r2(med(paired15)),
    "n_up": sum(1 for d in paired15 if d > 0),
    "n_down": sum(1 for d in paired15 if d < 0),
}
check([nat_main["2014"]["n"], nat_main["2024"]["n"]] == [18, 18],
      "primary_national_n_18_2014_2024", [nat_main["2014"]["n"], nat_main["2024"]["n"]])
check([nat_main["2014"]["median_share21"], nat_main["2024"]["median_share21"]] == [0.4036, 0.4761],
      "primary_national_median_reproduced_0.4036_0.4761",
      [nat_main["2014"]["median_share21"], nat_main["2024"]["median_share21"]])
check(primary_paired["n"] == 15 and primary_paired["median_change_pp"] == 1.34
      and primary_paired["n_up"] == 9 and primary_paired["n_down"] == 6,
      "primary_paired_change_1.34_n15_9up_6down", primary_paired)

prim_rest = {}
for y in YEARS:
    rc = rest_contrasts(y, "elig_090")
    rep = reportable_sections(rc)
    prim_rest[str(y)] = {
        "n_reportable": len(rep),
        "reportable": rep,
        "nonreportable": [n for n in sections if n not in rep],
        "top5": [[n, r2(rc[n]["rest_median"]), rc[n]["n"]] for n in
                 sorted(rep, key=lambda n: -rc[n]["rest_median"])[:5]],
        "bottom5": [[n, r2(rc[n]["rest_median"]), rc[n]["n"]] for n in
                    sorted(rep, key=lambda n: rc[n]["rest_median"])[:5]],
        "per_section": {n: {"n": rc[n]["n"], "rest_median": r2(rc[n]["rest_median"]),
                            "conv_median": r2(rc[n]["conv_median"])} for n in sections},
    }
check([prim_rest["2014"]["n_reportable"], prim_rest["2024"]["n_reportable"]] == [20, 21],
      "primary_rest_sections_reportable_20_21",
      [prim_rest["2014"]["n_reportable"], prim_rest["2024"]["n_reportable"]])
check(prim_rest["2014"]["top5"][0][0] == "A" and prim_rest["2014"]["top5"][0][1] == 8.21
      and prim_rest["2024"]["top5"][0][0] == "B" and prim_rest["2024"]["top5"][0][1] == 11.18,
      "primary_rest_top5_anchor_A_8.21_and_B_11.18",
      {"2014_top": prim_rest["2014"]["top5"][:3], "2024_top": prim_rest["2024"]["top5"][:3]})

add_match = []
for y in YEARS:
    ysk = str(y)
    rc = rest_contrasts(y, "elig_090")
    for n in sections:
        if not add["rest_contrast"][ysk][n]["reportable_n_ge10"]:
            continue
        add_match.append(r2(rc[n]["rest_median"]) == add["rest_contrast"][ysk][n]["rest"]["median"])
check(len(add_match) == 41 and all(add_match),
      "primary_rest_contrast_matches_v02_addendum_41_sections",
      {"n": len(add_match), "all_match": all(add_match)})

# ---------- B. S1 coverage threshold sensitivity ----------
thr_out = {}
for thr in THRESHOLDS:
    key = flag_key(thr)
    ks = "%03d" % int(round(thr * 100))
    ent = {"threshold": thr}
    for y in YEARS:
        st_tot = [by[(y, "TOTAL", g)] for g in GEOS[y]]
        elig = [r["share21"] for r in st_tot if r[key] == 1]
        vals = sorted(elig)
        m, q1, q3 = q4r(vals)
        rc = rest_contrasts(y, key)
        rep = reportable_sections(rc)
        secs = {}
        for n in sections:
            secs[n] = {"n": rc[n]["n"],
                       "reportable": rc[n]["n"] >= 10,
                       "share21_median": r4(med([by[(y, n, g)]["share21"]
                                                 for g in GEOS[y]
                                                 if by[(y, n, g)][key] == 1
                                                 and by[(y, n, g)]["share21"] is not None])),
                       "rest_median": r2(rc[n]["rest_median"]),
                       "conv_median": r2(rc[n]["conv_median"])}
        ent[str(y)] = {
            "n_national": len(elig),
            "national_median_share21": r4(m),
            "national_q1": r4(q1),
            "national_q3": r4(q3),
            "n_reportable_sections_rest": len(rep),
            "reportable_sections_rest": rep,
            "median_of_section_rest_medians": r2(med([rc[n]["rest_median"] for n in rep])),
            "per_section": secs,
        }
    c = [g for g in BOTH_GEOS
         if by[(2014, "TOTAL", g)][key] == 1 and by[(2024, "TOTAL", g)][key] == 1]
    d = [100.0 * (by[(2024, "TOTAL", g)]["share21"] - by[(2014, "TOTAL", g)]["share21"])
         for g in c]
    cu = [g for g in c if g not in FLAG_B_2014]
    du = [100.0 * (by[(2024, "TOTAL", g)]["share21"] - by[(2014, "TOTAL", g)]["share21"])
          for g in cu]
    ent["change_national"] = {
        "n": len(c), "countries": c,
        "median_change_pp": r2(med(d)),
        "n_up": sum(1 for x in d if x > 0), "n_down": sum(1 for x in d if x < 0),
        "unflagged_n": len(cu),
        "median_change_unflagged_pp": r2(med(du)),
        "n_up_unflagged": sum(1 for x in du if x > 0),
        "n_down_unflagged": sum(1 for x in du if x < 0),
    }
    # rank correlation of section rest contrast medians vs the 0.90 primary, common reportable
    r090 = rest_contrasts(2014, "elig_090"), rest_contrasts(2024, "elig_090")
    ranks = {}
    conv_ranks = {}
    for i, y in enumerate(YEARS):
        rc = rest_contrasts(y, key)
        r0 = r090[i]
        common = [n for n in sections if rc[n]["n"] >= 10 and r0[n]["n"] >= 10]
        ranks[str(y)] = spearman([rc[n]["rest_median"] for n in common],
                                 [r0[n]["rest_median"] for n in common])
        conv_ranks[str(y)] = spearman([rc[n]["conv_median"] for n in common],
                                      [r0[n]["conv_median"] for n in common])
    ent["rest_rank_spearman_vs_090"] = ranks
    ent["conv_rank_spearman_vs_090"] = conv_ranks
    thr_out[ks] = ent

thrN = {k: [thr_out[k]["2014"]["n_national"], thr_out[k]["2024"]["n_national"]]
        for k in ("080", "085", "090", "095")}
thrM = {k: [thr_out[k]["2014"]["national_median_share21"],
            thr_out[k]["2024"]["national_median_share21"]]
        for k in ("080", "085", "090", "095")}
thrC = {k: thr_out[k]["change_national"]["median_change_pp"]
        for k in ("080", "085", "090", "095")}
thrU = {k: thr_out[k]["change_national"]["median_change_unflagged_pp"]
        for k in ("080", "085", "090", "095")}
thrR = {k: [thr_out[k]["2014"]["n_reportable_sections_rest"],
            thr_out[k]["2024"]["n_reportable_sections_rest"]]
        for k in ("080", "085", "090", "095")}
thrS = {k: [thr_out[k]["rest_rank_spearman_vs_090"]["2014"],
            thr_out[k]["rest_rank_spearman_vs_090"]["2024"]]
        for k in ("080", "085", "090", "095")}
check(thrN == {"080": [23, 23], "085": [23, 20], "090": [18, 18], "095": [15, 16]},
      "threshold_n_national_matches_23_23_20_15_16", thrN)
check(thrM == {"080": [0.4433, 0.4764], "085": [0.4433, 0.4761],
               "090": [0.4036, 0.4761], "095": [0.4075, 0.4825]},
      "threshold_medians_match_table", thrM)
check(thrC == {"080": 1.21, "085": 1.38, "090": 1.34, "095": 1.28},
      "threshold_paired_median_pp_matches_1.21_1.38_1.34_1.28", thrC)
check(thrU == {"080": -1.66, "085": 0.5, "090": 0.5, "095": -0.22},
      "threshold_unflagged_median_pp_matches", thrU)
check(thrR == {"080": [21, 21], "085": [21, 21], "090": [20, 21], "095": [20, 21]},
      "threshold_section_reportable_rest_counts", thrR)
check(thrS == {"080": [0.9865, 0.9714], "085": [0.9895, 0.9701],
               "090": [1.0, 1.0], "095": [0.9805, 0.9403]},
      "threshold_rest_rank_spearman_common_reportable", thrS)
ci_cross = {}
for k in ("080", "085", "090", "095"):
    ci = s2["threshold_sensitivity"][k]["change_national"]["ci95"]
    ci_cross[k] = {"ci95": ci, "crosses_zero": ci[0] < 0 < ci[1]}
check(all(v["crosses_zero"] for v in ci_cross.values()) and all(v > 0 for v in thrC.values()),
      "threshold_all_paired_medians_positive_and_stage2_ci_cross_zero", ci_cross)

# ---------- C. S2 denominator TOTAL sensitivity ----------
den_out = {"national": {}, "sections": {}}
for y in YEARS:
    el = [by[(y, "TOTAL", g)] for g in GEOS[y] if by[(y, "TOTAL", g)]["elig_090"] == 1]
    vals = sorted(r["share21_total"] for r in el)
    m, q1, q3 = q4r(vals)
    den_out["national"][str(y)] = {"n": len(el), "median_share21_total": r4(m),
                                   "q1": r4(q1), "q3": r4(q3)}
d_total = [100.0 * (by[(2024, "TOTAL", g)]["share21_total"]
                    - by[(2014, "TOTAL", g)]["share21_total"]) for g in common15]
den_out["change_national"] = {"n": len(common15),
                              "median_change_pp": r2(med(d_total)),
                              "n_up": sum(1 for x in d_total if x > 0),
                              "n_down": sum(1 for x in d_total if x < 0)}
for y in YEARS:
    rep = prim_rest[str(y)]["reportable"]
    prim, tot_c = [], []
    for n in rep:
        rs = [by[(y, n, g)] for g in GEOS[y] if by[(y, n, g)]["elig_090"] == 1]
        prim.append(med([100.0 * (r["share21"] - by[(y, "TOTAL", r["geo"])]["share21"])
                         for r in rs]))
        tot_c.append(med([100.0 * (r["share21_total"]
                                   - by[(y, "TOTAL", r["geo"])]["share21_total"])
                          for r in rs]))
    den_out["sections"][str(y)] = {
        "n_reportable": len(rep),
        "conv_rank_spearman_vs_primary": spearman(prim, tot_c),
        "median_conv_contrast_primary": r2(med(prim)),
        "median_conv_contrast_total_denom": r2(med(tot_c)),
    }
check([den_out["national"]["2014"]["median_share21_total"],
       den_out["national"]["2024"]["median_share21_total"]] == [0.4005, 0.4742],
      "denominator_total_medians_0.4005_0.4742",
      [den_out["national"]["2014"]["median_share21_total"],
       den_out["national"]["2024"]["median_share21_total"]])
check(den_out["change_national"]["n"] == 15
      and den_out["change_national"]["median_change_pp"] == 1.35
      and den_out["change_national"]["n_up"] == 9
      and den_out["change_national"]["n_down"] == 6,
      "denominator_total_paired_change_1.35_n15_9up_6down", den_out["change_national"])
check([den_out["sections"]["2014"]["conv_rank_spearman_vs_primary"],
       den_out["sections"]["2024"]["conv_rank_spearman_vs_primary"]] == [0.9925, 0.9883],
      "denominator_total_section_conv_rank_0.9925_0.9883",
      [den_out["sections"]["2014"]["conv_rank_spearman_vs_primary"],
       den_out["sections"]["2024"]["conv_rank_spearman_vs_primary"]])

# ---------- D. S3 residual threshold 10 / 20 / 25% ----------
unspec_out = {"main_sample_max": {}, "all_country": {}, "thresholds": {}}
for y in YEARS:
    el = [by[(y, "TOTAL", g)] for g in GEOS[y] if by[(y, "TOTAL", g)]["elig_090"] == 1]
    mx = max(el, key=lambda r: r["unspecified_share"])
    unspec_out["main_sample_max"][str(y)] = {
        "geo": mx["geo"], "unspecified_share": r4(mx["unspecified_share"])}
    t = [by[(y, "TOTAL", g)] for g in GEOS[y]]
    av = [r["unspecified_share"] for r in t]
    m, q1, q3 = q4r(av)
    unspec_out["all_country"][str(y)] = {
        "n": len(t), "median": r4(m), "q3": r4(q3), "max": r4(max(av))}
for thr in (0.10, 0.20, 0.25):
    tk = "le_%d" % int(round(thr * 100))
    ent = {}
    for y in YEARS:
        el = [by[(y, "TOTAL", g)] for g in GEOS[y]
              if by[(y, "TOTAL", g)]["elig_090"] == 1
              and by[(y, "TOTAL", g)]["unspecified_share"] <= thr + 1e-12]
        ent[str(y)] = {"n": len(el), "median_share21": r4(med([r["share21"] for r in el]))}
    unspec_out["thresholds"][tk] = ent
check(unspec_out["main_sample_max"]["2014"] == {"geo": "LV", "unspecified_share": 0.0933}
      and unspec_out["main_sample_max"]["2024"] == {"geo": "DK", "unspecified_share": 0.0702},
      "residual_main_sample_max_LV_0.0933_DK_0.0702", unspec_out["main_sample_max"])
check(all(unspec_out["thresholds"][tk][str(y)]["n"] == 18
          and unspec_out["thresholds"][tk][str(y)]["median_share21"] == (0.4036 if y == 2014 else 0.4761)
          for tk in ("le_10", "le_20", "le_25") for y in YEARS),
      "residual_thresholds_10_20_25_retain_all_18_medians_unchanged",
      {tk: unspec_out["thresholds"][tk] for tk in ("le_10", "le_20", "le_25")})
check([unspec_out["all_country"]["2014"]["median"], unspec_out["all_country"]["2024"]["median"]]
      == [0.0621, 0.0084]
      and unspec_out["all_country"]["2014"]["max"] == 1.0
      and unspec_out["all_country"]["2024"]["max"] == 1.0,
      "residual_all_country_median_6.21pct_0.84pct_max_100pct", unspec_out["all_country"])

# ---------- E. S4 2014 break-flag exclusion ----------
el14 = [by[(2014, "TOTAL", g)] for g in GEOS[2014] if by[(2014, "TOTAL", g)]["elig_090"] == 1]
flag_in = sorted(r["geo"] for r in el14 if r["flag_b_country"] == 1)
no_flag = [r["share21"] for r in el14 if r["flag_b_country"] == 0]
cu = [g for g in common15 if g not in FLAG_B_2014]
du = [100.0 * (by[(2024, "TOTAL", g)]["share21"] - by[(2014, "TOTAL", g)]["share21"])
      for g in cu]
flag_out = {
    "main_2014_flagged": flag_in,
    "median_2014_excl_flag": r4(med(no_flag)),
    "n_excl_flag": len(no_flag),
    "unflagged_change": {"n": len(cu), "countries": cu,
                         "median_change_pp": r2(med(du)),
                         "n_up": sum(1 for x in du if x > 0),
                         "n_down": sum(1 for x in du if x < 0)},
}
# unified sector-change sample (country TOTAL + sector coverage >=0.90 both years)
unified = {}
for n in sections:
    cs = [g for g in common15
          if by[(2014, n, g)]["elig_090"] == 1 and by[(2024, n, g)]["elig_090"] == 1]
    if len(cs) < 10:
        continue
    da = [100.0 * (by[(2024, n, g)]["share21"] - by[(2014, n, g)]["share21"]) for g in cs]
    csu = [g for g in cs if g not in FLAG_B_2014]
    duu = [100.0 * (by[(2024, n, g)]["share21"] - by[(2014, n, g)]["share21"])
           for g in csu]
    unified[n] = {
        "n": len(cs), "median_change_pp": r2(med(da)),
        "n_unflagged": len(csu), "median_change_unflagged_pp": r2(med(duu)),
        "sign_flip": bool(med(da) * med(duu) < 0),
    }
unified_flips = sorted([n for n, v in unified.items() if v["sign_flip"]])
flag_out["unified_change"] = {"n_reportable_sections": len(unified),
                              "sign_flip_sections": unified_flips,
                              "per_section": unified}
flag_out["old_rule_sign_flip_sections_stage2"] = s2["flag_b_sensitivity"]["sign_flip_sections"]
check(flag_in == ["BE", "FR", "NL"], "flag_b_2014_main_flagged_BE_FR_NL", flag_in)
check(flag_out["median_2014_excl_flag"] == 0.3997 and flag_out["n_excl_flag"] == 15,
      "flag_b_excluded_2014_median_0.3997_n15",
      [flag_out["median_2014_excl_flag"], flag_out["n_excl_flag"]])
check(flag_out["unflagged_change"]["median_change_pp"] == 0.5
      and flag_out["unflagged_change"]["n"] == 12
      and flag_out["unflagged_change"]["n_up"] == 6 and flag_out["unflagged_change"]["n_down"] == 6,
      "flag_b_unflagged_change_0.50_n12_6up_6down", flag_out["unflagged_change"])
check(len(unified) == 19 and unified_flips == ["A", "H"],
      "flag_b_unified_rule_19_sections_sign_flips_A_H",
      {"n_reportable": len(unified), "flips": unified_flips})

# ---------- F. S5 extreme country sensitivity (LV, BG) ----------
ext_out = {"medians": {}, "paired_change": {}, "rest_rank": {}}
for y in YEARS:
    el = [by[(y, "TOTAL", g)] for g in GEOS[y] if by[(y, "TOTAL", g)]["elig_090"] == 1]
    cases = {}
    for label, ex in (("all", []), ("excl_LV", ["LV"]), ("excl_LV_BG", ["LV", "BG"])):
        s = [r["share21"] for r in el if r["geo"] not in ex]
        cases[label] = {"n": len(s), "median": r4(med(s))}
    ext_out["medians"][str(y)] = cases
for label, ex in (("all", []), ("excl_BG", ["BG"])):
    cs = [g for g in common15 if g not in ex]
    d = [100.0 * (by[(2024, "TOTAL", g)]["share21"] - by[(2014, "TOTAL", g)]["share21"])
         for g in cs]
    ext_out["paired_change"][label] = {
        "n": len(cs), "median_change_pp": r2(med(d)),
        "n_up": sum(1 for x in d if x > 0), "n_down": sum(1 for x in d if x < 0)}
for y in YEARS:
    r0 = rest_contrasts(y, "elig_090")
    ro = rest_contrasts(y, "elig_090", exclude=EXTREME)
    common_rep = [n for n in sections if r0[n]["n"] >= 10 and ro[n]["n"] >= 10]
    ext_out["rest_rank"][str(y)] = {
        "n_common_reportable": len(common_rep),
        "spearman_vs_primary": spearman([r0[n]["rest_median"] for n in common_rep],
                                        [ro[n]["rest_median"] for n in common_rep]),
    }
check(ext_out["medians"]["2014"]["excl_LV"] == {"n": 17, "median": 0.4075}
      and ext_out["medians"]["2014"]["excl_LV_BG"] == {"n": 16, "median": 0.4036}
      and ext_out["medians"]["2024"]["excl_LV"] == {"n": 18, "median": 0.4761}
      and ext_out["medians"]["2024"]["excl_LV_BG"] == {"n": 17, "median": 0.4699},
      "outlier_exclusion_medians_match", ext_out["medians"])
check(ext_out["paired_change"]["excl_BG"] == {"n": 14, "median_change_pp": 1.45,
                                              "n_up": 9, "n_down": 5},
      "outlier_paired_change_excl_BG_1.45_n14", ext_out["paired_change"]["excl_BG"])
check([ext_out["rest_rank"]["2014"]["spearman_vs_primary"],
       ext_out["rest_rank"]["2024"]["spearman_vs_primary"]] == [0.9895, 0.9753],
      "outlier_rest_rank_0.9895_0.9753",
      [ext_out["rest_rank"]["2014"]["spearman_vs_primary"],
       ext_out["rest_rank"]["2024"]["spearman_vs_primary"]])

# ---------- G. S6 small-count diagnostics ----------
small_out = {"sections_median_dge4_below_20": {}, "section_medians_low": {},
             "eligible_rows_dge4": {}}
for y in YEARS:
    ent = {}
    lows = {}
    for n in prim_rest[str(y)]["reportable"]:
        rs = [by[(y, n, g)] for g in GEOS[y] if by[(y, n, g)]["elig_090"] == 1]
        md = med([r["dge4"] for r in rs])
        if md < 20:
            lows[n] = {"n": len(rs), "median_dge4": md}
        if md < 10:
            ent[n] = {"n": len(rs), "median_dge4": md}
    small_out["sections_median_dge4_below_20"][str(y)] = sorted(lows.keys())
    small_out["section_medians_low"][str(y)] = lows
    rs = [r for r in rows if r["year"] == y and r["nace"] != "TOTAL" and r["elig_090"] == 1]
    small_out["eligible_rows_dge4"][str(y)] = {
        "n_rows": len(rs),
        "lt20": sum(1 for r in rs if r["dge4"] < 20),
        "lt10": sum(1 for r in rs if r["dge4"] < 10),
    }
check(small_out["section_medians_low"]["2014"] == {"U": {"n": 12, "median_dge4": 4.5}}
      and small_out["section_medians_low"]["2024"] == {"U": {"n": 11, "median_dge4": 4.0}},
      "small_count_only_section_U_2014_4.5_2024_4.0", small_out["section_medians_low"])
check(small_out["eligible_rows_dge4"]["2014"] == {"n_rows": 344, "lt20": 24, "lt10": 12}
      and small_out["eligible_rows_dge4"]["2024"] == {"n_rows": 352, "lt20": 31, "lt10": 14},
      "small_count_rows_dge4_lt20_24_31_lt10_12_14", small_out["eligible_rows_dge4"])
check(len(small_out["sections_median_dge4_below_20"]["2014"]) == 1
      and len(small_out["sections_median_dge4_below_20"]["2024"]) == 1,
      "small_count_single_section_below_median_20_each_year", small_out["sections_median_dge4_below_20"])

# ---------- H. S7 leave-one-country-out ----------
loo_out = {}
for y in YEARS:
    el = sorted([by[(y, "TOTAL", g)] for g in GEOS[y]
                 if by[(y, "TOTAL", g)]["elig_090"] == 1], key=lambda r: r["geo"])
    vals = [r["share21"] for r in el]
    per = []
    for i, r in enumerate(el):
        per.append({"dropped": r["geo"], "median": r4(med([v for j, v in enumerate(vals) if j != i]))})
    lo = min(per, key=lambda x: x["median"])
    hi = max(per, key=lambda x: x["median"])
    loo_out[str(y)] = {"base_median": r4(med(vals)), "n": len(vals),
                       "min": [lo["dropped"], lo["median"]],
                       "max": [hi["dropped"], hi["median"]], "per_country": per}
per_ch = []
for x in common15:
    d = [100.0 * (by[(2024, "TOTAL", g)]["share21"] - by[(2014, "TOTAL", g)]["share21"])
         for g in common15 if g != x]
    per_ch.append({"dropped": x, "median_change_pp": r2(med(d))})
lo = min(per_ch, key=lambda x: x["median_change_pp"])
hi = max(per_ch, key=lambda x: x["median_change_pp"])
loo_out["paired_change"] = {"base_median_change_pp": r2(med(paired15)),
                            "min": [lo["dropped"], lo["median_change_pp"]],
                            "max": [hi["dropped"], hi["median_change_pp"]],
                            "per_country": per_ch}
check(loo_out["2014"]["min"] == ["BG", 0.3997] and loo_out["2014"]["max"] == ["BE", 0.4075],
      "loo_2014_median_range_BG_0.3997_BE_0.4075",
      {"min": loo_out["2014"]["min"], "max": loo_out["2014"]["max"]})
check(loo_out["2024"]["min"] == ["BG", 0.4699] and loo_out["2024"]["max"] == ["BE", 0.4824],
      "loo_2024_median_range_BG_0.4699_BE_0.4824",
      {"min": loo_out["2024"]["min"], "max": loo_out["2024"]["max"]})
check(loo_out["paired_change"]["min"] == ["BE", 1.28]
      and loo_out["paired_change"]["max"] == ["BG", 1.45],
      "loo_paired_change_range_BE_1.28_BG_1.45",
      {"min": loo_out["paired_change"]["min"], "max": loo_out["paired_change"]["max"]})

# ---------- I. S8 U1 partial identification bounds integration ----------
u1_out = {"national": {}, "pooled": {}, "rest_contrast_bounds": {}, "section_bounds": {}}
for y in YEARS:
    el = [by[(y, "TOTAL", g)] for g in GEOS[y] if by[(y, "TOTAL", g)]["elig_090"] == 1]
    lbs, ubs = [], []
    for r in el:
        den = r["sum7"] + (r["residual_n"] or 0.0)
        lb = r["long4"] / den
        ub = (r["long4"] + (r["residual_n"] or 0.0)) / den
        lbs.append(lb)
        ubs.append(ub)
    u1_out["national"][str(y)] = {
        "n": len(el),
        "share21_median": r4(med([r["share21"] for r in el])),
        "lb_median": r4(med(lbs)),
        "ub_median": r4(med(ubs)),
        "width_positive_countries": sum(1 for a, b in zip(lbs, ubs) if b > a),
    }
    s7 = sum(r["sum7"] for r in el)
    l4 = sum(r["long4"] for r in el)
    rn = sum(r["residual_n"] or 0.0 for r in el)
    u1_out["pooled"][str(y)] = {
        "point": r4(l4 / s7),
        "lb": r4(l4 / (s7 + rn)),
        "ub": r4((l4 + rn) / (s7 + rn)),
        "sum_sum7": s7, "sum_long4": l4, "sum_residual_n": rn,
    }
# rest contrast partial bounds per eligible industry-country pair (reportable sections)
for y in YEARS:
    tot = section_totals(y)
    rep = prim_rest[str(y)]["reportable"]
    pos = neg = cross = 0
    violations = 0
    sec_bounds = {}
    for n in rep:
        rs = [by[(y, n, g)] for g in GEOS[y]
              if by[(y, n, g)]["elig_090"] == 1 and by[(y, n, g)]["share21"] is not None]
        cl, cu_b, pts = [], [], []
        for r in rs:
            g = r["geo"]
            s7, l4, rn = tot[g]
            os7 = s7 - (r["sum7"] or 0.0)
            ol4 = l4 - (r["long4"] or 0.0)
            orn = rn - (r["residual_n"] or 0.0)
            if os7 <= 0:
                continue
            s_den = r["sum7"] + (r["residual_n"] or 0.0)
            slb = r["long4"] / s_den
            sub = (r["long4"] + (r["residual_n"] or 0.0)) / s_den
            rlb = ol4 / (os7 + orn)
            rub = (ol4 + orn) / (os7 + orn)
            lo_c = 100.0 * (slb - rub)
            hi_c = 100.0 * (sub - rlb)
            pt = 100.0 * (r["share21"] - ol4 / os7)
            if not (lo_c - 1e-6 <= pt <= hi_c + 1e-6):
                violations += 1
            if lo_c > 0:
                pos += 1
            elif hi_c < 0:
                neg += 1
            else:
                cross += 1
            cl.append(lo_c)
            cu_b.append(hi_c)
            pts.append(pt)
        lbm, ubm = med(cl), med(cu_b)
        if lbm > 0:
            sign = "definite_positive"
        elif ubm < 0:
            sign = "definite_negative"
        else:
            sign = "cross_zero"
        sec_bounds[n] = {"n": len(rs), "median_contrast_pp": r2(med(pts)),
                         "median_lower_pp": r2(lbm), "median_upper_pp": r2(ubm),
                         "bound_sign": sign}
    tot_pairs = pos + neg + cross
    u1_out["rest_contrast_bounds"][str(y)] = {
        "n_pairs": tot_pairs,
        "strictly_positive": pos, "strictly_negative": neg, "cross_zero": cross,
        "point_inside_bounds_violations": violations,
    }
    from collections import Counter
    cnt = Counter(v["bound_sign"] for v in sec_bounds.values())
    u1_out["section_bounds"][str(y)] = {
        "n_sections": len(sec_bounds),
        "definite_positive": cnt.get("definite_positive", 0),
        "definite_negative": cnt.get("definite_negative", 0),
        "cross_zero": cnt.get("cross_zero", 0),
        "cross_zero_sections": sorted([n for n, v in sec_bounds.items()
                                       if v["bound_sign"] == "cross_zero"]),
        "per_section": sec_bounds,
    }
for y in YEARS:
    um = u1["national_main"][str(y)]
    own = u1_out["national"][str(y)]
    check(own["share21_median"] == um["share21_median"] and own["lb_median"] == um["lb_median"]
          and own["ub_median"] == um["ub_median"],
          "u1_national_bounds_match_U1_json_%d" % y,
          {"own": own, "u1": {"share21_median": um["share21_median"],
                              "lb_median": um["lb_median"], "ub_median": um["ub_median"]}})
check((u1_out["pooled"]["2014"]["point"], u1_out["pooled"]["2014"]["lb"], u1_out["pooled"]["2014"]["ub"])
      == (0.4264, 0.4243, 0.4294),
      "u1_pooled_bounds_2014_0.4264_0.4243_0.4294", u1_out["pooled"]["2014"])
check((u1_out["pooled"]["2024"]["point"], u1_out["pooled"]["2024"]["lb"], u1_out["pooled"]["2024"]["ub"])
      == (0.4186, 0.4102, 0.4303),
      "u1_pooled_bounds_2024_0.4186_0.4102_0.4303", u1_out["pooled"]["2024"])
check(u1_out["rest_contrast_bounds"]["2014"] == {"n_pairs": 336, "strictly_positive": 163,
                                                  "strictly_negative": 135, "cross_zero": 38,
                                                  "point_inside_bounds_violations": 0}
      and u1_out["rest_contrast_bounds"]["2024"] == {"n_pairs": 352, "strictly_positive": 194,
                                                      "strictly_negative": 141, "cross_zero": 17,
                                                      "point_inside_bounds_violations": 0},
      "u1_rest_contrast_bounds_counts_163_135_38_and_194_141_17",
      u1_out["rest_contrast_bounds"])
check(u1_out["section_bounds"]["2014"]["definite_positive"] == 10
      and u1_out["section_bounds"]["2014"]["definite_negative"] == 7
      and u1_out["section_bounds"]["2014"]["cross_zero_sections"] == ["J", "M", "P"]
      and u1_out["section_bounds"]["2024"]["definite_positive"] == 11
      and u1_out["section_bounds"]["2024"]["definite_negative"] == 7
      and u1_out["section_bounds"]["2024"]["cross_zero_sections"] == ["M", "O", "P"],
      "u1_section_median_bound_signs_2014_10p7n3c_2024_11p7n3c",
      {str(y): {k: u1_out["section_bounds"][str(y)][k] for k in ("definite_positive", "definite_negative", "cross_zero_sections")}
       for y in YEARS})

# ---------- J. S9 U2 day-conversion sensitivity integration ----------
day = {"national_summary": {}, "count_vs_day": {}, "paired_change": {},
       "scheme_rank": {}, "alt_midpoint": {}}
for y in YEARS:
    sm = u2["national"][str(y)]["summary"]
    day["national_summary"][str(y)] = {
        "lower_median_long_share_days": sm["lower"]["long_share_days"][0],
        "midpoint_median_long_share_days": sm["midpoint"]["long_share_days"][0],
        "lower_median_days_per_100": sm["lower"]["days_per_100_sum7"][0],
        "midpoint_median_days_per_100": sm["midpoint"]["days_per_100_sum7"][0],
        "n": sm["n"],
    }
    cv = u2["count_vs_day_share"][str(y)]
    day["count_vs_day"][str(y)] = {
        "median_share21_count": cv["median_share21_count"],
        "median_lower_long_share_days": cv["median_lower_long_share_days"],
        "median_midpoint_long_share_days": cv["median_midpoint_long_share_days"],
        "median_difference_midpoint_minus_count_pp": cv["median_difference_midpoint_minus_count_pp"],
    }
c2_14 = {x["geo"]: x for x in u2["national"]["2014"]["countries"]}
c2_24 = {x["geo"]: x for x in u2["national"]["2024"]["countries"]}
c2_common = sorted(set(c2_14) & set(c2_24))
for scheme, label in (("lower_long_share_days", "lower"), ("midpoint_long_share_days", "midpoint")):
    dv = [100.0 * (c2_24[g][scheme] - c2_14[g][scheme]) for g in c2_common]
    day["paired_change"][label] = {"n": len(c2_common),
                                   "median_change_pp": r2(med(dv)),
                                   "n_up": sum(1 for x in dv if x > 0),
                                   "n_down": sum(1 for x in dv if x < 0)}
day["paired_change"]["count_share21"] = {"n": primary_paired["n"],
                                         "median_change_pp": primary_paired["median_change_pp"],
                                         "n_up": primary_paired["n_up"],
                                         "n_down": primary_paired["n_down"]}
for y in YEARS:
    ss = u2["scheme_sensitivity"]["national"][str(y)]
    day["scheme_rank"][str(y)] = {
        "spearman_days_per_100": ss["spearman_days_per_100"],
        "spearman_long_share_days": ss["spearman_long_share_days"],
        "mid_over_lower_days_per_100_median": ss["mid_over_lower_days_per_100"]["median"],
    }
    alt = u2["alternative_arithmetic_midpoint"][str(y)]
    day["alt_midpoint"][str(y)] = {
        "national_alt_over_preset_median": alt["national"]["alt_over_preset_days_ratio"]["median"],
        "national_alt_minus_preset_long_share_pp": alt["national"]["alt_minus_preset_long_share_pp"],
    }
check(day["national_summary"]["2014"]["lower_median_long_share_days"] == 0.8289
      and day["national_summary"]["2014"]["midpoint_median_long_share_days"] == 0.8419
      and day["national_summary"]["2024"]["lower_median_long_share_days"] == 0.8505
      and day["national_summary"]["2024"]["midpoint_median_long_share_days"] == 0.8665,
      "u2_day_share_medians_82.89_84.19_85.05_86.65", day["national_summary"])
check(day["count_vs_day"]["2014"]["median_difference_midpoint_minus_count_pp"] == 43.84
      and day["count_vs_day"]["2024"]["median_difference_midpoint_minus_count_pp"] == 39.03,
      "u2_count_vs_day_gap_43.84_39.03",
      {y: day["count_vs_day"][y]["median_difference_midpoint_minus_count_pp"] for y in ("2014", "2024")})
check(day["paired_change"]["lower"]["median_change_pp"] == 1.12
      and day["paired_change"]["midpoint"]["median_change_pp"] == 1.11
      and day["paired_change"]["count_share21"]["median_change_pp"] == 1.34
      and day["paired_change"]["lower"]["n_up"] == 9 and day["paired_change"]["lower"]["n_down"] == 6
      and day["paired_change"]["midpoint"]["n_up"] == 9 and day["paired_change"]["midpoint"]["n_down"] == 6,
      "u2_paired_day_share_change_1.12_1.11_vs_count_1.34", day["paired_change"])
check(day["scheme_rank"]["2014"]["spearman_days_per_100"] == 0.969
      and day["scheme_rank"]["2024"]["spearman_days_per_100"] == 0.9856
      and day["scheme_rank"]["2014"]["spearman_long_share_days"] == 0.9835
      and day["scheme_rank"]["2024"]["spearman_long_share_days"] == 0.9959,
      "u2_scheme_rank_spearman_0.969_0.9856_0.9835_0.9959", day["scheme_rank"])
check(day["alt_midpoint"]["2014"]["national_alt_over_preset_median"] == 0.9932
      and day["alt_midpoint"]["2024"]["national_alt_over_preset_median"] == 0.9933
      and max(abs(v) for y in ("2014", "2024")
              for v in day["alt_midpoint"][y]["national_alt_minus_preset_long_share_pp"]) <= 0.15,
      "u2_alt_arithmetic_midpoint_ratio_0.9932_0.9933_diff_le_0.15pp", day["alt_midpoint"])

# ---------- assemble ----------
fails = [c for c in checks if not c["pass"]]
out = {
    "meta": {
        "task": "退稿处理车道 R-01 · 内容升级 U4 汇总稳健性与敏感性分析",
        "date": "2026-12-28",
        "target_journal": "Injury Epidemiology",
        "data": {
            "panel": str(PANEL),
            "stage2_results": str(S2 / "results_stage2.json"),
            "stage2_addendum_results": str(S2 / "results_v02_addendum.json"),
            "u1_partial_bounds": str(S3 / "upgrade_U1_partial_bounds.json"),
            "u2_burden_conversion": str(S3 / "upgrade_U2_burden_conversion.json"),
        },
        "definitions": {
            "share21": "long4 / sum7; long4 = D21-M1 + M1-3 + M3-6 + D_GE183_PI",
            "share21_total": "long4 / TOTAL (sensitivity denominator, not interchangeable with sum7)",
            "rest_contrast": "100 * (section share21 - pooled share21 of the remaining 20 sections in the same country-year)",
            "conventional_contrast": "100 * (section share21 - same country-year national share21)",
            "elig_090": "industry row requires country TOTAL cov >= 0.90 and section cov >= 0.90; TOTAL row requires cov >= 0.90",
            "partial_bounds": "lb = long4/(sum7+residual_n); ub = (long4+residual_n)/(sum7+residual_n)",
            "thresholds": list(THRESHOLDS),
            "flag_b_2014": FLAG_B_2014,
            "main_flagged_2014": MAIN_FLAG_2014,
            "extreme_countries": EXTREME,
        },
    },
    "primary_anchors": {
        "national_main": nat_main,
        "paired_change_common15": primary_paired,
        "rest_contrast_primary": prim_rest,
    },
    "threshold_sensitivity": thr_out,
    "denominator_total_sensitivity": den_out,
    "residual_threshold_sensitivity": unspec_out,
    "flag_b_sensitivity": flag_out,
    "extreme_country_sensitivity": ext_out,
    "small_counts": small_out,
    "leave_one_country_out": loo_out,
    "partial_bounds_integration": u1_out,
    "burden_days_integration": day,
    "assertions": checks,
    "checks_total": len(checks),
    "checks_failed": len(fails),
    "fails": fails,
}
OUT_JSON.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")

print("CHECKS", len(checks), "FAILS", len(fails), [c["name"] for c in fails])
print("PRIMARY nat", {ys: nat_main[ys]["median_share21"] for ys in ("2014", "2024")},
      "paired", primary_paired["median_change_pp"], "n", primary_paired["n"])
print("THR N", thrN)
print("THR MED", thrM)
print("THR CHANGE", thrC, "unflagged", thrU)
print("THR RANK", thrS)
print("DENOM", {ys: den_out["national"][ys]["median_share21_total"] for ys in ("2014", "2024")},
      den_out["change_national"], "rank", {ys: den_out["sections"][ys]["conv_rank_spearman_vs_primary"] for ys in ("2014", "2024")})
print("UNSPEC", unspec_out["thresholds"])
print("FLAG", flag_in, flag_out["median_2014_excl_flag"], flag_out["unflagged_change"]["median_change_pp"],
      "unified flips", unified_flips, "n", len(unified))
print("OUTLIER", ext_out["medians"], ext_out["paired_change"]["excl_BG"], ext_out["rest_rank"])
print("SMALL", small_out["section_medians_low"], small_out["eligible_rows_dge4"])
print("LOO", {ys: {k: loo_out[ys][k] for k in ("base_median", "min", "max")} for ys in ("2014", "2024")},
      loo_out["paired_change"]["min"], loo_out["paired_change"]["max"])
print("U1 pooled", {ys: u1_out["pooled"][ys] for ys in ("2014", "2024")})
print("U1 rest bounds", u1_out["rest_contrast_bounds"])
print("U1 section bounds", {ys: {k: u1_out["section_bounds"][ys][k] for k in ("definite_positive", "definite_negative", "cross_zero_sections")} for ys in ("2014", "2024")})
print("U2 day", day["national_summary"], day["paired_change"], day["scheme_rank"])
