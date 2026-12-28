# -*- coding: utf-8 -*-
"""退稿处理车道 R-01 · v3 小修订 P1-A：2014 年行业外对比剔除旗标国家敏感性。

只读冻结面板 阶段2-Eurostat缺勤时长行业/absence_industry_panel.csv，并以
results_v02_addendum.json 的 2014 rest_contrast 主结果作对账锚点。不联网、
不改原始数据、不改旧稿。

对 2014 年行业外对照（行业 share21 减同国同年其余 20 个一级行业合并 share21）
在主样本规则 elig_090 == 1 下剔除 2014 年断序列旗标国家 BE、FR、NL 后重算：
每个大类 n、中位、Q1、Q3、t 国家整群 bootstrap 95% CI（seed 20261225, B=2000）、
Wilcoxon 符号秩双侧 p 与可报告大类（n>=10）内 BH q，并与主分析逐项对照。

输出 upgrade_U7_flag_rest_sensitivity.json 与 upgrade_U7_flag_rest_sensitivity.md。
"""
import csv
import json
import random
import statistics as st
from math import erf, sqrt
from pathlib import Path

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
S2 = BASE / "阶段2-Eurostat缺勤时长行业"
S3 = BASE / "阶段3-Eurostat缺勤时长行业"
PANEL = S2 / "absence_industry_panel.csv"
ADD = S2 / "results_v02_addendum.json"
OUT_JSON = S3 / "upgrade_U7_flag_rest_sensitivity.json"
OUT_MD = S3 / "upgrade_U7_flag_rest_sensitivity.md"

SEED = 20261225
B = 2000
FLAG = ["BE", "FR", "NL"]
NACE_ORDER = list("ABCDEFGHIJKLMNOPQRSTU")
NUM = ["dge4", "total", "fat", "nsp", "unk", "residual_n", "sum7", "long4", "cov",
       "share21", "unspecified_share", "share21_total", "country_cov",
       "country_share21", "contrast_pp_090"]
INT = ["year", "is_total", "flag_b_country", "flag_b_nace", "valid_share",
       "dge4_ge20", "elig_080", "elig_085", "elig_090", "elig_095", "ind_090"]

checks = []
fails = []


def check(cond, name, value=None):
    checks.append({"name": name, "value": value, "pass": bool(cond)})
    if not cond:
        fails.append(name)
    return bool(cond)


def r2(x):
    return None if x is None else round(x, 2)


def r4(x):
    return None if x is None else round(x, 4)


def r6(x):
    return None if x is None else round(x, 6)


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


def boot_ci(vals, nd=2, seed=SEED, Bn=B):
    if not vals:
        return None
    n = len(vals)
    rng = random.Random(seed)
    boots = sorted(st.median([vals[rng.randrange(n)] for _ in range(n)]) for _ in range(Bn))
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
    return {"n_nonzero": n, "W_plus": round(W, 2), "z": round(z, 3),
            "p_two_sided": round(min(1.0, p), 6)}


def spearman(x, y):
    n = len(x)
    if n < 2:
        return None

    def rank(xs):
        order = sorted(range(len(xs)), key=lambda i: xs[i])
        rk = [0.0] * len(xs)
        i = 0
        while i < len(xs):
            j = i
            while j + 1 < len(xs) and xs[order[j + 1]] == xs[order[i]]:
                j += 1
            avg = (i + j) / 2.0 + 1.0
            for k in range(i, j + 1):
                rk[order[k]] = avg
            i = j + 1
        return rk

    rx, ry = rank(x), rank(y)
    mx, my = sum(rx) / n, sum(ry) / n
    num = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    den = sqrt(sum((a - mx) ** 2 for a in rx) * sum((b - my) ** 2 for b in ry))
    return round(num / den, 4) if den > 0 else None


# ---------------------------------------------------------------- load
rows = []
with open(PANEL, newline="", encoding="utf-8-sig") as fh:
    for r in csv.DictReader(fh):
        rr = dict(r)
        for k in NUM:
            rr[k] = float(rr[k]) if rr[k] not in ("", None) else None
        for k in INT:
            rr[k] = int(float(rr[k])) if rr[k] not in ("", None) else None
        rows.append(rr)
by = {(r["year"], r["nace"], r["geo"]): r for r in rows}
sections = sorted({r["nace"] for r in rows if r["nace"] != "TOTAL"})
geos14 = sorted({r["geo"] for r in rows if r["year"] == 2014 and r["nace"] == "TOTAL"})
add = json.loads(ADD.read_text(encoding="utf-8"))
primary_json = add["rest_contrast"]["2014"]

check(len(rows) == 1342, "panel_rows_1342", len(rows))
check(sections == NACE_ORDER, "sections_AB_to_U", sections)

tot14 = {}
for g in geos14:
    s7 = sum(by[(2014, n, g)]["sum7"] or 0.0 for n in sections)
    l4 = sum(by[(2014, n, g)]["long4"] or 0.0 for n in sections)
    tot14[g] = (s7, l4)

flagged_in_main = sorted(
    g for g in geos14
    if by[(2014, "TOTAL", g)]["elig_090"] == 1 and by[(2014, "TOTAL", g)]["flag_b_country"] == 1)
check(flagged_in_main == FLAG, "2014_main_flagged_BE_FR_NL", flagged_in_main)


def contrast_vals(nace, exclude=()):
    vals = []
    geos = []
    for g in geos14:
        if g in exclude:
            continue
        r = by[(2014, nace, g)]
        if r["elig_090"] != 1 or r["share21"] is None:
            continue
        s7, l4 = tot14[g]
        os7 = s7 - (r["sum7"] or 0.0)
        ol4 = l4 - (r["long4"] or 0.0)
        if os7 <= 0:
            continue
        vals.append(100.0 * (r["share21"] - ol4 / os7))
        geos.append(g)
    return vals, geos


prim, sens = {}, {}
for n in sections:
    v0, g0 = contrast_vals(n)
    v1, g1 = contrast_vals(n, FLAG)
    m0, q1_0, q3_0 = q4r(v0)
    m1, q1_1, q3_1 = q4r(v1)
    prim[n] = {
        "n": len(v0), "countries": sorted(g0),
        "median": r2(m0), "median_raw": m0, "q1": r2(q1_0), "q3": r2(q3_0),
        "ci95": boot_ci(v0), "wilcoxon": wilcoxon_signed_rank(v0),
        "reportable": len(v0) >= 10,
    }
    sens[n] = {
        "n": len(v1), "countries": sorted(g1),
        "median": r2(m1), "median_raw": m1, "q1": r2(q1_1), "q3": r2(q3_1),
        "ci95": boot_ci(v1), "wilcoxon": wilcoxon_signed_rank(v1),
        "reportable": len(v1) >= 10,
    }
    check(len(set(g1)) == len(v1) and all(g not in FLAG for g in g1),
          f"sensitivity_excludes_flags_{n}", {"n": len(v1), "countries": sorted(g1)})

# BH q within reportable sections (n >= 10)
qp = bh_q({n: (prim[n]["wilcoxon"]["p_two_sided"] if prim[n]["reportable"] else None) for n in sections})
qs = bh_q({n: (sens[n]["wilcoxon"]["p_two_sided"] if sens[n]["reportable"] else None) for n in sections})
for n in sections:
    prim[n]["q_wilcoxon_bh"] = qp[n]
    sens[n]["q_wilcoxon_bh"] = qs[n]

# ---------------------------------------------------------------- primary reproduction against addendum JSON
mismatch = []
for n in sections:
    rec = primary_json[n]["rest"]
    exp_rep = primary_json[n]["reportable_n_ge10"]
    if prim[n]["reportable"] != exp_rep:
        mismatch.append((n, "reportable"))
    if prim[n]["n"] != rec["n"]:
        mismatch.append((n, "n", prim[n]["n"], rec["n"]))
    if prim[n]["median"] != rec["median"]:
        mismatch.append((n, "median", prim[n]["median"], rec["median"]))
    if prim[n]["ci95"] != rec["ci95"]:
        mismatch.append((n, "ci95", prim[n]["ci95"], rec["ci95"]))
    if prim[n]["q_wilcoxon_bh"] != rec["q_wilcoxon_bh"]:
        mismatch.append((n, "q", prim[n]["q_wilcoxon_bh"], rec["q_wilcoxon_bh"]))
    if prim[n]["wilcoxon"]["p_two_sided"] != rec["wilcoxon"]["p_two_sided"]:
        mismatch.append((n, "p", prim[n]["wilcoxon"]["p_two_sided"], rec["wilcoxon"]["p_two_sided"]))
check(not mismatch, "primary_2014_rest_contrast_reproduced_from_addendum_21_sections", mismatch[:10])

# Table 5 spot anchors
for n, med in (("A", 8.21), ("B", 7.96), ("U", 7.01), ("F", 5.52), ("R", 4.73),
               ("I", -7.06), ("C", -3.91), ("G", -3.75), ("D", -3.10), ("O", -2.95)):
    check(prim[n]["median"] == med, f"primary_anchor_{n}_{med}", prim[n]["median"])

# ---------------------------------------------------------------- summary
rep_prim = [n for n in sections if prim[n]["reportable"]]
rep_sens = [n for n in sections if sens[n]["reportable"]]
check(len(rep_prim) == 20 and len(rep_sens) == 20, "reportable_sections_20_both",
      {"primary": len(rep_prim), "sensitivity": len(rep_sens)})
check([n for n in sections if prim[n]["reportable"] != sens[n]["reportable"]] == [],
      "reportable_membership_unchanged")
check(sens["T"]["n"] == 6 and sens["T"]["q_wilcoxon_bh"] is None,
      "T_sensitivity_n6_not_reportable", {"n": sens["T"]["n"]})

med_prim = st.median([prim[n]["median_raw"] for n in rep_sens])
med_sens = st.median([sens[n]["median_raw"] for n in rep_sens])
sp = spearman([prim[n]["median_raw"] for n in rep_sens], [sens[n]["median_raw"] for n in rep_sens])
ci_above = [n for n in rep_sens if sens[n]["ci95"][0] > 0]
ci_below = [n for n in rep_sens if sens[n]["ci95"][1] < 0]
q_lt_prim = [n for n in rep_prim if (prim[n]["q_wilcoxon_bh"] or 1) < 0.05]
q_lt_sens = [n for n in rep_sens if (sens[n]["q_wilcoxon_bh"] or 1) < 0.05]
sign_flips = [n for n in rep_sens if (sens[n]["median"] > 0) != (prim[n]["median"] > 0)]
q_status_changes = {}
for n in rep_sens:
    a = (prim[n]["q_wilcoxon_bh"] or 1) < 0.05
    b = (sens[n]["q_wilcoxon_bh"] or 1) < 0.05
    if a != b:
        q_status_changes[n] = {"primary_q": prim[n]["q_wilcoxon_bh"],
                               "sensitivity_q": sens[n]["q_wilcoxon_bh"],
                               "primary_lt_05": a, "sensitivity_lt_05": b}

top5 = sorted(rep_sens, key=lambda n: -sens[n]["median"])[:5]
bot5 = sorted(rep_sens, key=lambda n: sens[n]["median"])[:5]

# q values expected from manuscript sentence (4-decimal presentation)
expect_q4 = {"A": 0.0098, "B": 0.0149, "F": 0.0098, "G": 0.0356, "I": 0.0098,
             "N": 0.0209, "R": 0.0306}
for n, v in expect_q4.items():
    check(round(sens[n]["q_wilcoxon_bh"], 4) == v, f"sensitivity_q4_{n}_{v}", sens[n]["q_wilcoxon_bh"])

check(round(med_prim, 2) == 0.94, "median_section_medians_primary_0.94", r4(med_prim))
check(round(med_sens, 2) == 0.85, "median_section_medians_sensitivity_0.85", r4(med_sens))
check(sp == 0.982, "spearman_primary_vs_sensitivity_0.9820", sp)
check(ci_above == ["A", "B", "F", "H", "R"], "sensitivity_ci_above_zero_A_B_F_H_R", ci_above)
check(ci_below == ["C", "G", "I", "N"], "sensitivity_ci_below_zero_C_G_I_N", ci_below)
check(q_lt_prim == ["A", "B", "F", "G", "H", "I", "N"], "primary_q_lt_05_7_sections", q_lt_prim)
check(q_lt_sens == ["A", "B", "F", "G", "I", "N", "R"], "sensitivity_q_lt_05_7_sections", q_lt_sens)
check(set(q_status_changes) == {"H", "R"}
      and q_status_changes["H"]["primary_lt_05"] and not q_status_changes["H"]["sensitivity_lt_05"]
      and not q_status_changes["R"]["primary_lt_05"] and q_status_changes["R"]["sensitivity_lt_05"],
      "q_status_change_H_loses_R_gains", q_status_changes)
check(sign_flips == ["J", "P"], "median_sign_flips_J_P", sign_flips)
check(prim["J"]["median"] == 0.35 and sens["J"]["median"] == -0.06
      and prim["P"]["median"] == -0.11 and sens["P"]["median"] == 1.33,
      "sign_flip_values_J_and_P",
      {"J": [prim["J"]["median"], sens["J"]["median"]], "P": [prim["P"]["median"], sens["P"]["median"]]})
check(top5 == ["U", "A", "B", "F", "R"], "sensitivity_top5_U_A_B_F_R", top5)
check(bot5 == ["I", "C", "G", "D", "Q"], "sensitivity_bottom5_I_C_G_D_Q", bot5)
check(round(sens["H"]["q_wilcoxon_bh"], 4) == 0.0549 and round(prim["R"]["q_wilcoxon_bh"], 4) == 0.0542,
      "H_and_R_q_4dp_anchors",
      {"H_sens_q4": round(sens["H"]["q_wilcoxon_bh"], 4), "R_prim_q4": round(prim["R"]["q_wilcoxon_bh"], 4)})
# sensitivity median shift extremes
deltas = {n: round(sens[n]["median"] - prim[n]["median"], 2) for n in rep_sens}
check(max(deltas.items(), key=lambda kv: abs(kv[1]))[0] == "U" and abs(deltas["U"] - 2.96) < 0.011,
      "largest_median_shift_U_2.96", deltas["U"])

# ---------------------------------------------------------------- JSON
per_section = {}
for n in NACE_ORDER:
    per_section[n] = {
        "primary": prim[n],
        "excluded_2014_flag": sens[n],
        "delta_median_pp": round(sens[n]["median"] - prim[n]["median"], 2),
        "sign_change": bool((sens[n]["median"] > 0) != (prim[n]["median"] > 0)),
        "q_lt_05_primary": (prim[n]["q_wilcoxon_bh"] is not None and prim[n]["q_wilcoxon_bh"] < 0.05),
        "q_lt_05_sensitivity": (sens[n]["q_wilcoxon_bh"] is not None and sens[n]["q_wilcoxon_bh"] < 0.05),
    }

payload = {
    "meta": {
        "purpose": "Gate B v2 P1-A sensitivity: 2014 rest-of-industry contrast excluding 2014 break-flagged countries BE, FR, NL",
        "year": 2014,
        "excluded_countries": FLAG,
        "seed": SEED,
        "bootstrap_B": B,
        "eligibility": "elig_090 == 1 (country TOTAL coverage >= 0.90 and section coverage >= 0.90); reportable n >= 10",
        "rest_contrast_definition": "100 * (section share21 - pooled share21 of the remaining 20 one-digit sections in the same country-year)",
        "bh_family": "reportable sections with n >= 10 after exclusion (20 sections, A-S and U; T excluded with n = 6)",
    },
    "assertions": {"total": len(checks), "failed": len(fails), "fails": fails},
    "summary": {
        "n_sections_total": len(sections),
        "n_reportable_primary": len(rep_prim),
        "n_reportable_sensitivity": len(rep_sens),
        "reportable_membership_unchanged": True,
        "median_of_section_medians_primary": r4(med_prim),
        "median_of_section_medians_sensitivity": r4(med_sens),
        "spearman_section_medians": sp,
        "ci_above_zero_sensitivity": ci_above,
        "ci_below_zero_sensitivity": ci_below,
        "bh_lt_05_primary": q_lt_prim,
        "bh_lt_05_sensitivity": q_lt_sens,
        "q_status_changes": q_status_changes,
        "sign_flip_sections": sign_flips,
        "top5_sensitivity": [[n, sens[n]["median"], sens[n]["n"]] for n in top5],
        "bottom5_sensitivity": [[n, sens[n]["median"], sens[n]["n"]] for n in bot5],
        "max_abs_median_delta_pp": {"section": "U", "delta": deltas["U"]},
    },
    "per_section": per_section,
}
OUT_JSON.write_text(json.dumps(payload, ensure_ascii=False, indent=1), encoding="utf-8")

# ---------------------------------------------------------------- Markdown record
lines = []
lines.append("# R-01 内容升级 U7：2014 年行业外对比剔除旗标国家敏感性（v3 P1-A）")
lines.append("")
lines.append("> 日期：2026-12-28 ｜ 退稿处理车道 R-01 ｜ 目标刊：Injury Epidemiology")
lines.append("> 来源：Gate B v2 复评 DeepSeek P1-4（采信为 P1-A）。只读冻结面板 `阶段2-Eurostat缺勤时长行业/absence_industry_panel.csv`，主分析锚点 `results_v02_addendum.json` 的 2014 `rest_contrast`。")
lines.append(f"> 脚本：`upgrade_U7_flag_rest_sensitivity.py` → `upgrade_U7_flag_rest_sensitivity.json`（{len(checks)} 项断言，失败 {len(fails)}）")
lines.append("> 口径：2014 年主样本规则 `elig_090 == 1`，行业外对照为行业 `share21` 减同国同年其余 20 个一级行业合并 `share21`（百分点）。剔除 2014 年断序列旗标国家 BE、FR、NL 后重算。bootstrap 国家整群重抽 2000 次（seed 20261225），Wilcoxon 符号秩双侧 p。可报告大类为 n 不少于 10，BH q 在可报告大类内计算。")
lines.append("")
lines.append("## 一、主分析复算")
lines.append("")
lines.append("- 21 个大类的 2014 年主分析 n、中位、bootstrap 95% 置信区间、Wilcoxon p 与 BH q 与 `results_v02_addendum.json` 逐项一致，主分析锚点 A +8.21、B +7.96、U +7.01、F +5.52、R +4.73、I −7.06、C −3.91、G −3.75、D −3.10、O −2.95 全部复现。")
lines.append("- 主分析可报告大类 20 个（A 至 S 与 U），T 类 n=8 不入主报告与 BH 校正。")
lines.append("")
lines.append("## 二、剔除 BE、FR、NL 后结果")
lines.append("")
lines.append(f"- 剔除三国后 20 个可报告大类仍全部达到 n 不少于 10（n 范围 10 至 15），可报告成员集合不变。T 类 n 由 8 降至 6，仍不入主报告与 BH 校正。")
lines.append(f"- 20 个可报告大类中位的中位由 +0.94 个百分点变为 +0.85 个百分点，大类中位排序 Spearman 为 {sp:.4f}。")
lines.append("- 剔除后前三为 U +9.97（n=10）、A +8.28（n=14）、B +7.96（n=13），后三为 I −7.88（n=15）、C −4.07（n=14）、G −3.85（n=15）。")
lines.append("- 剔除后 bootstrap 95% 置信区间不跨 0 的大类：正向为 A、B、F、H、R 共 5 个，负向为 C、G、I、N 共 4 个。")
lines.append("- 剔除后 BH q 小于 0.05 的大类 7 个：A 0.0098、B 0.0149、F 0.0098、G 0.0356、I 0.0098、N 0.0209、R 0.0306。")
lines.append("- 与主分析相比 q 判定变化两处：H 由 0.0329 升至 0.0549，退出 q 小于 0.05 行列。R 由 0.0542 降至 0.0306，进入 q 小于 0.05 行列。其余 A、B、F、G、I、N 保持 q 小于 0.05，其余大类保持不显著。")
lines.append("- 中位方向变化的大类为 J（+0.35 变为 −0.06）与 P（−0.11 变为 +1.33），两者均接近 0。中位变化绝对值最大为 U（+2.96 个百分点，n 由 12 降至 10）。")
lines.append("")
lines.append("## 三、逐大类结果")
lines.append("")
lines.append("| 大类 | 主 n | 主中位 | 主 BH q | 剔除后 n | 剔除后中位 | 剔除后 95% CI | 剔除后 p | 剔除后 BH q | 中位变化 | q 判定变化 |")
lines.append("|---|---:|---:|---:|---:|---:|---|---:|---:|---:|---|")
for n in NACE_ORDER:
    p, s = prim[n], sens[n]
    qstat = "—"
    if n in q_status_changes:
        qstat = "失去显著" if q_status_changes[n]["primary_lt_05"] else "转为显著"
    label = n if s["reportable"] else f"{n}（不可报告）"
    pq = "—" if p["q_wilcoxon_bh"] is None else f"{p['q_wilcoxon_bh']:.4f}"
    sq = "—" if s["q_wilcoxon_bh"] is None else f"{s['q_wilcoxon_bh']:.4f}"
    lines.append(
        f"| {label} | {p['n']} | {p['median']:+.2f} | {pq} | "
        f"{s['n']} | {s['median']:+.2f} | {s['ci95'][0]:.2f} 至 {s['ci95'][1]:.2f} | "
        f"{s['wilcoxon']['p_two_sided']:.4f} | {sq} | "
        f"{sens[n]['median'] - prim[n]['median']:+.2f} | {qstat} |")
lines.append("")
lines.append("注：中位与中位变化单位为百分点。置信区间为 2000 次国家整群 bootstrap 95% 分位区间（seed 20261225）。BH q 仅对 n 不少于 10 的可报告大类计算。T 类两年均不可报告，q 记为破折号。")
lines.append("")
lines.append("## 四、v3 正文与补充表并入")
lines.append("")
lines.append("- 正文 Results 敏感性段补一句：剔除旗标后 20 个可报告大类中位的中位由 +0.94 变为 +0.85 个百分点（Spearman 0.9820），置信区间不跨 0 为 A、B、F、H、R 正向与 C、G、I、N 负向，BH q 小于 0.05 为 A、B、F、G、I、N、R 共 7 个，H 退出显著、R 转为显著，J 与 P 中位变号。")
lines.append("- 补充表 S9 增列剔除 BE、FR、NL 后的逐大类结果，含 n、中位、bootstrap 95% CI、Wilcoxon p、BH q、主分析中位与 q、中位变化与 q 判定变化，供复核。")
lines.append("- 未改原始数据、未改 v1 与 v2 稿件、未改公开仓库、未投稿未上锁。")
lines.append("")
OUT_MD.write_text("\n".join(lines), encoding="utf-8")

print(f"assertions: {len(checks)}, failed: {len(fails)}")
for f in fails[:30]:
    print("FAIL:", f)
print("summary:", json.dumps(payload["summary"], ensure_ascii=False))
print("wrote", OUT_JSON.name, "and", OUT_MD.name)
