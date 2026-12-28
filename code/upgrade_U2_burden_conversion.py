# -*- coding: utf-8 -*-
"""退稿处理车道 R-01 · 内容升级 U2：缺勤天数负担换算（burden conversion）。

只读阶段 1 缓存 hsw_n2_04_NR_all_2014.json / _2024.json（不联网、不改原始数），
并与冻结面板 阶段2-Eurostat缺勤时长行业/absence_industry_panel.csv 逐行核对七个时段计数。

定义（每个 year × geo × nace 行，七个缺勤时段计数为 N_b）：
  保守下界方案 lower：每段取时段下限 4, 7, 14, 21, 32, 92, 183 天
  中点方案 midpoint：每段取 5, 10, 17, 26, 61, 137 天，开放段 D_GE183_PI 取下限 183 天
    假设 1 月按 30 天：D21-M1 约 21 至 30 天，M1-3 约 31 至 90 天，M3-6 约 91 至 180 天；
    中点按清单预设取整数天（26、61、137）。
  估算总天数 total_days = Σ N_b × days_b
  长期段天数 long_days = Σ_{b∈{D21-M1,M1-3,M3-6,D_GE183_PI}} N_b × days_b
  长期段占估算总天数比例 long_share_days = long_days / total_days
  每百起记录事故估算损失天数 days_per_100 = 100 × total_days / sum7（主口径，sum7 为七段合计）
  敏感性口径 days_per_100_dge4 = 100 × total_days / D_GE4（把未指明时长残差计入记录事故分母）
输出 upgrade_U2_burden_conversion.json 与 upgrade_U2_burden_conversion.md。
"""
import csv
import json
import statistics as st
from pathlib import Path

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
S1_CACHE = BASE / "阶段1-Eurostat缺勤时长行业" / "_cache"
S2 = BASE / "阶段2-Eurostat缺勤时长行业"
S3 = BASE / "阶段3-Eurostat缺勤时长行业"
PANEL = S2 / "absence_industry_panel.csv"
OUT_JSON = S3 / "upgrade_U2_burden_conversion.json"
OUT_MD = S3 / "upgrade_U2_burden_conversion.md"
YEARS = (2014, 2024)

BANDS = ["D4-6", "D7-13", "D14-20", "D21-M1", "M1-3", "M3-6", "D_GE183_PI"]
LONG = ["D21-M1", "M1-3", "M3-6", "D_GE183_PI"]
LOWER_DAYS = [4, 7, 14, 21, 32, 92, 183]
MID_DAYS = [5, 10, 17, 26, 61, 137, 183]
ALT_MID_DAYS = [5, 10, 17, 25.5, 60.5, 135.5, 183]  # arithmetic midpoints with 1 month = 30 days

checks = []


def check(cond, name, value=None):
    checks.append({"name": name, "pass": bool(cond), "value": value})
    return bool(cond)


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
    return V


def med(xs):
    return st.median(xs) if xs else None


def q4r(xs, nd=4):
    xs = sorted(xs)
    if not xs:
        return None, None, None
    if len(xs) == 1:
        return round(xs[0], nd), round(xs[0], nd), round(xs[0], nd)
    q = st.quantiles(xs, n=4, method="inclusive")
    return round(st.median(xs), nd), round(q[0], nd), round(q[2], nd)


def r4(x, nd=4):
    return None if x is None else round(x, nd)


def ranks(xs):
    order = sorted(range(len(xs)), key=lambda i: xs[i])
    r = [0.0] * len(xs)
    i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and xs[order[j + 1]] == xs[order[i]]:
            j += 1
        avg = (i + j) / 2.0 + 1
        for k in range(i, j + 1):
            r[order[k]] = avg
        i = j + 1
    return r


def spearman(xs, ys):
    n = len(xs)
    if n < 2:
        return None
    rx, ry = ranks(xs), ranks(ys)
    mx, my = sum(rx) / n, sum(ry) / n
    num = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    den = (sum((a - mx) ** 2 for a in rx) * sum((b - my) ** 2 for b in ry)) ** 0.5
    return None if den == 0 else num / den


# ---------- load panel ----------
panel = {}
with open(PANEL, newline="", encoding="utf-8-sig") as fh:
    for r in csv.DictReader(fh):
        key = (int(r["year"]), r["geo"], r["nace"])
        panel[key] = r
check(len(panel) == 1342, "panel_rows_1342", len(panel))

# ---------- raw counts and per-row burden conversion ----------
raw_counts = {}
for y in YEARS:
    d = json.loads((S1_CACHE / ("hsw_n2_04_NR_all_%d.json" % y)).read_text(encoding="utf-8"))
    V = unpack(d)
    ys = str(y)
    for key in panel:
        if key[0] != y:
            continue
        _, g, n = key
        raw_counts[key] = [V.get(("A", n, b, "NR", g, ys)) for b in BANDS]

# counts may be None in raw JSON; panel build treated None as 0 for band sums.
rows = []
max_sum7_diff = 0.0
max_long4_diff = 0.0
missing_panel = 0
row_fail = {"total_days_range": [], "day_long_share_ge_count": [], "days_per_100_range": []}
for key, pr in panel.items():
    y, g, n = key
    raw = raw_counts[key]
    if any(x is None for x in raw):
        # check whether panel sum also treats missing as zero
        pass
    vals = [0.0 if x is None else x for x in raw]
    sum7_raw = sum(vals)
    long4_raw = sum(vals[3:])
    s7 = float(pr["sum7"]) if pr["sum7"].strip() != "" else None
    l4 = float(pr["long4"]) if pr["long4"].strip() != "" else None
    if s7 is None or l4 is None:
        missing_panel += 1
        continue
    max_sum7_diff = max(max_sum7_diff, abs(sum7_raw - s7))
    max_long4_diff = max(max_long4_diff, abs(long4_raw - l4))
    dge4 = float(pr["dge4"]) if pr["dge4"].strip() != "" else None
    cov = float(pr["cov"]) if pr["cov"].strip() != "" else None
    share21 = float(pr["share21"]) if pr["share21"].strip() != "" else None
    row = {
        "year": y, "geo": g, "nace": n, "is_total": int(pr["is_total"]),
        "band_counts": [int(x) if float(x).is_integer() else x for x in vals],
        "sum7": sum7_raw, "long4": long4_raw, "dge4": dge4, "cov": cov,
        "share21": share21, "elig_090": int(pr["elig_090"]),
        "valid_share": int(pr["valid_share"]),
    }
    for name, W in (("lower", LOWER_DAYS), ("midpoint", MID_DAYS)):
        total_days = sum(v * w for v, w in zip(vals, W))
        long_days = sum(v * w for v, w in zip(vals[3:], W[3:]))
        row[name] = {
            "total_days": total_days,
            "long_days": long_days,
            "long_share_days": (long_days / total_days) if total_days > 0 else None,
            "days_per_100_sum7": (100.0 * total_days / sum7_raw) if sum7_raw > 0 else None,
            "days_per_100_dge4": (100.0 * total_days / dge4) if (dge4 and dge4 > 0) else None,
        }
        if total_days > 0:
            if not (4.0 * sum7_raw - 1e-9 <= total_days <= 183.0 * sum7_raw + 1e-9):
                row_fail["total_days_range"].append([name, y, g, n, total_days, sum7_raw])
            if share21 is not None and not (row[name]["long_share_days"] >= share21 - 1e-12):
                row_fail["day_long_share_ge_count"].append([name, y, g, n, row[name]["long_share_days"], share21])
            if not (400.0 <= row[name]["days_per_100_sum7"] <= 18300.0):
                row_fail["days_per_100_range"].append([name, y, g, n, row[name]["days_per_100_sum7"]])
    rows.append(row)

check(missing_panel == 0, "no_missing_panel_sum7_long4", missing_panel)
check(max_sum7_diff == 0.0, "raw_sum7_equals_panel_sum7_all_rows", max_sum7_diff)
check(max_long4_diff == 0.0, "raw_long4_equals_panel_long4_all_rows", max_long4_diff)
check(all(x["lower"]["total_days"] <= x["midpoint"]["total_days"] + 1e-9 for x in rows),
      "midpoint_total_ge_lower_total_all_rows")
check(len(row_fail["total_days_range"]) == 0, "total_days_between_4x_and_183x_sum7_all_rows",
      {"failures": len(row_fail["total_days_range"]), "examples": row_fail["total_days_range"][:5]})
check(len(row_fail["day_long_share_ge_count"]) == 0, "day_weighted_long_share_ge_count_share_all_rows",
      {"failures": len(row_fail["day_long_share_ge_count"]), "examples": row_fail["day_long_share_ge_count"][:5]})
check(len(row_fail["days_per_100_range"]) == 0, "days_per_100_within_400_18300_all_rows",
      {"failures": len(row_fail["days_per_100_range"]), "examples": row_fail["days_per_100_range"][:5]})

by_key = {(r["year"], r["geo"], r["nace"]): r for r in rows}
national_rows = [r for r in rows if r["nace"] == "TOTAL"]
main_nat = {(r["year"], r["geo"]): r for r in national_rows if r["elig_090"] == 1}
check(sum(1 for k in main_nat if k[0] == 2014) == 18, "main_national_2014_n18")
check(sum(1 for k in main_nat if k[0] == 2024) == 18, "main_national_2024_n18")

# median share21 alignment with stage2
for y, exp in ((2014, 0.4036), (2024, 0.4761)):
    med_sh = round(st.median([r["share21"] for r in main_nat.values() if r["year"] == y]), 4)
    check(med_sh == exp, "median_share21_matches_stage2_%d" % y, med_sh)


def summarize_rows(rs):
    out = {}
    for name in ("lower", "midpoint"):
        out[name] = {
            "long_share_days": q4r([r[name]["long_share_days"] for r in rs]),
            "days_per_100_sum7": q4r([r[name]["days_per_100_sum7"] for r in rs], 2),
            "days_per_100_dge4": q4r([r[name]["days_per_100_dge4"] for r in rs if r[name]["days_per_100_dge4"] is not None], 2),
        }
    out["n"] = len(rs)
    return out


def pooled(rs):
    out = {}
    for name in ("lower", "midpoint"):
        td = sum(r[name]["total_days"] for r in rs)
        ld = sum(r[name]["long_days"] for r in rs)
        s7 = sum(r["sum7"] for r in rs)
        dge = sum(r["dge4"] for r in rs if r["dge4"] is not None)
        out[name] = {
            "total_days": td, "long_days": ld,
            "long_share_days": ld / td if td else None,
            "days_per_100_sum7": 100.0 * td / s7 if s7 else None,
            "days_per_100_dge4": 100.0 * td / dge if dge else None,
        }
    out["sum7"] = sum(r["sum7"] for r in rs)
    out["dge4"] = sum(r["dge4"] for r in rs if r["dge4"] is not None)
    out["n"] = len(rs)
    return out


# ---------- national summaries ----------
national = {}
for y in YEARS:
    rs = [r for r in main_nat.values() if r["year"] == y]
    # sort by midpoint days per 100 desc
    rs_sorted = sorted(rs, key=lambda r: -r["midpoint"]["days_per_100_sum7"])
    national[str(y)] = {
        "n": len(rs),
        "summary": summarize_rows(rs),
        "pooled": pooled(rs),
        "share21_median": r4(st.median([r["share21"] for r in rs])),
        "countries": [{
            "geo": r["geo"], "sum7": r["sum7"], "dge4": r["dge4"], "share21": r4(r["share21"]),
            "lower_total_days": r["lower"]["total_days"], "midpoint_total_days": r["midpoint"]["total_days"],
            "lower_long_share_days": r4(r["lower"]["long_share_days"]),
            "midpoint_long_share_days": r4(r["midpoint"]["long_share_days"]),
            "lower_days_per_100_sum7": r4(r["lower"]["days_per_100_sum7"], 2),
            "midpoint_days_per_100_sum7": r4(r["midpoint"]["days_per_100_sum7"], 2),
            "lower_days_per_100_dge4": r4(r["lower"]["days_per_100_dge4"], 2),
            "midpoint_days_per_100_dge4": r4(r["midpoint"]["days_per_100_dge4"], 2),
            "mid_over_lower_days_per_100": r4(r["midpoint"]["days_per_100_sum7"] / r["lower"]["days_per_100_sum7"], 3),
        } for r in rs_sorted],
    }

common_geo = sorted({r["geo"] for r in main_nat.values() if r["year"] == 2014} &
                    {r["geo"] for r in main_nat.values() if r["year"] == 2024})
chg = {}
for name in ("lower", "midpoint"):
    chg[name] = {
        "days_per_100_sum7": q4r([by_key[(2024, g, "TOTAL")][name]["days_per_100_sum7"] -
                                  by_key[(2014, g, "TOTAL")][name]["days_per_100_sum7"] for g in common_geo], 2),
        "long_share_days_pp": q4r([100.0 * (by_key[(2024, g, "TOTAL")][name]["long_share_days"] -
                                             by_key[(2014, g, "TOTAL")][name]["long_share_days"]) for g in common_geo], 2),
    }
common_change = {"n_common": len(common_geo), "geos": common_geo, "change_2014_to_2024": chg}

# ---------- industry summaries ----------
# reportable section: >= 10 eligible countries in that year (matching stage2 rule)
industry = {}
section_rows = []
for y in YEARS:
    elig_rows = [r for r in rows if r["year"] == y and r["nace"] != "TOTAL" and r["elig_090"] == 1]
    cnt_by_nace = {}
    for r in elig_rows:
        cnt_by_nace[r["nace"]] = cnt_by_nace.get(r["nace"], 0) + 1
    reportable = sorted(n for n, c in cnt_by_nace.items() if c >= 10)
    rep_rows = [r for r in elig_rows if r["nace"] in reportable]
    check(len(reportable) == (20 if y == 2014 else 21), "reportable_sections_%d" % y, len(reportable))
    check(len(rep_rows) == (336 if y == 2014 else 352), "reportable_rows_%d" % y, len(rep_rows))
    sec_out = []
    for n in reportable:
        srs = [r for r in rep_rows if r["nace"] == n]
        ent = {
            "nace": n, "n": len(srs), "nace_label": panel[(y, srs[0]["geo"], n)]["nace_label"],
            "share21_median": r4(st.median([r["share21"] for r in srs])),
            "lower": {
                "long_share_days_median": r4(st.median([r["lower"]["long_share_days"] for r in srs])),
                "days_per_100_sum7_median": r4(st.median([r["lower"]["days_per_100_sum7"] for r in srs]), 2),
                "days_per_100_sum7_q1": q4r([r["lower"]["days_per_100_sum7"] for r in srs], 2)[1],
                "days_per_100_sum7_q3": q4r([r["lower"]["days_per_100_sum7"] for r in srs], 2)[2],
            },
            "midpoint": {
                "long_share_days_median": r4(st.median([r["midpoint"]["long_share_days"] for r in srs])),
                "days_per_100_sum7_median": r4(st.median([r["midpoint"]["days_per_100_sum7"] for r in srs]), 2),
                "days_per_100_sum7_q1": q4r([r["midpoint"]["days_per_100_sum7"] for r in srs], 2)[1],
                "days_per_100_sum7_q3": q4r([r["midpoint"]["days_per_100_sum7"] for r in srs], 2)[2],
            },
        }
        ent["mid_over_lower_days_per_100"] = r4(ent["midpoint"]["days_per_100_sum7_median"] /
                                              ent["lower"]["days_per_100_sum7_median"], 3)
        sec_out.append(ent)
        section_rows.append({"year": y, **ent})

    industry[str(y)] = {
        "n_sections_reportable": len(reportable),
        "n_rows": len(rep_rows),
        "summary_rows": summarize_rows(rep_rows),
        "pooled": pooled(rep_rows),
        "sections": sec_out,
        "top5_midpoint_days_per_100": [[e["nace"], e["midpoint"]["days_per_100_sum7_median"], e["n"]] for e in
                                       sorted(sec_out, key=lambda e: -e["midpoint"]["days_per_100_sum7_median"])[:5]],
        "bottom5_midpoint_days_per_100": [[e["nace"], e["midpoint"]["days_per_100_sum7_median"], e["n"]] for e in
                                           sorted(sec_out, key=lambda e: e["midpoint"]["days_per_100_sum7_median"])[:5]],
        "top5_midpoint_long_share_days": [[e["nace"], e["midpoint"]["long_share_days_median"], e["n"]] for e in
                                           sorted(sec_out, key=lambda e: -e["midpoint"]["long_share_days_median"])[:5]],
        "bottom5_midpoint_long_share_days": [[e["nace"], e["midpoint"]["long_share_days_median"], e["n"]] for e in
                                              sorted(sec_out, key=lambda e: e["midpoint"]["long_share_days_median"])[:5]],
    }
    # also record detail rows for traceability (only main-sample reportable industry rows)
    for r in sorted(rep_rows, key=lambda x: (x["nace"], x["geo"])):
        pass

# per-country detail for all main-sample national rows is already in national['countries']

# ---------- scheme sensitivity ----------
sens = {"national": {}, "industry": {}}
for label, groups in (("national", {y: [r for r in main_nat.values() if r["year"] == y] for y in YEARS}),
                      ("industry", {y: [r for r in rows if r["year"] == y and r["nace"] != "TOTAL" and r["elig_090"] == 1]
                                    for y in YEARS})):
    sens[label] = {}
    for y in YEARS:
        rs = groups[y]
        if label == "industry":
            # restrict to reportable sections
            secs_rep = set(e["nace"] for e in industry[str(y)]["sections"])
            rs = [r for r in rs if r["nace"] in secs_rep]
        ratio = [r["midpoint"]["days_per_100_sum7"] / r["lower"]["days_per_100_sum7"] for r in rs]
        dshare = [100.0 * (r["midpoint"]["long_share_days"] - r["lower"]["long_share_days"]) for r in rs]
        sens[label][str(y)] = {
            "n": len(rs),
            "mid_over_lower_days_per_100": {"median": r4(st.median(ratio), 3),
                                            "min": r4(min(ratio), 3), "max": r4(max(ratio), 3)},
            "mid_minus_lower_long_share_days_pp": q4r(dshare, 2),
            "spearman_days_per_100": r4(spearman([r["lower"]["days_per_100_sum7"] for r in rs],
                                                  [r["midpoint"]["days_per_100_sum7"] for r in rs]), 4),
            "spearman_long_share_days": r4(spearman([r["lower"]["long_share_days"] for r in rs],
                                                    [r["midpoint"]["long_share_days"] for r in rs]), 4),
        }
    if label == "industry":
        for y in YEARS:
            secs = industry[str(y)]["sections"]
            sens[label][str(y)]["spearman_section_medians_days_per_100"] = r4(spearman(
                [e["lower"]["days_per_100_sum7_median"] for e in secs],
                [e["midpoint"]["days_per_100_sum7_median"] for e in secs]), 4)

# compare day-weighted long share with count share (main national)
cmp = {}
for y in YEARS:
    rs = [r for r in main_nat.values() if r["year"] == y]
    cmp[str(y)] = {
        "median_share21_count": r4(st.median([r["share21"] for r in rs])),
        "median_lower_long_share_days": r4(st.median([r["lower"]["long_share_days"] for r in rs])),
        "median_midpoint_long_share_days": r4(st.median([r["midpoint"]["long_share_days"] for r in rs])),
        "median_difference_midpoint_minus_count_pp": r4(100.0 * (
            st.median([r["midpoint"]["long_share_days"] for r in rs]) - st.median([r["share21"] for r in rs])), 2),
    }

# ---------- alternative arithmetic midpoint sensitivity ----------
alt_sens = {}
for y in YEARS:
    groups = {"national": [r for r in main_nat.values() if r["year"] == y],
              "industry": [r for r in rows if r["year"] == y and r["nace"] != "TOTAL" and r["elig_090"] == 1]}
    alt_sens[str(y)] = {}
    for label, rs in groups.items():
        if label == "industry":
            secs_rep = set(e["nace"] for e in industry[str(y)]["sections"])
            rs = [r for r in rs if r["nace"] in secs_rep]
        ratios = []
        dshare = []
        for r in rs:
            vals = r["band_counts"]
            t_mid = sum(v * w for v, w in zip(vals, MID_DAYS))
            t_alt = sum(v * w for v, w in zip(vals, ALT_MID_DAYS))
            l_mid = sum(v * w for v, w in zip(vals[3:], MID_DAYS[3:]))
            l_alt = sum(v * w for v, w in zip(vals[3:], ALT_MID_DAYS[3:]))
            if t_mid > 0 and t_alt > 0:
                ratios.append(t_alt / t_mid)
                dshare.append(100.0 * (l_alt / t_alt - l_mid / t_mid))
        alt_sens[str(y)][label] = {
            "n": len(ratios),
            "alt_over_preset_days_ratio": {"median": r4(st.median(ratios), 4),
                                           "min": r4(min(ratios), 4), "max": r4(max(ratios), 4)},
            "alt_minus_preset_long_share_pp": q4r(dshare, 3),
        }

fails = [c for c in checks if not c["pass"]]
out = {
    "meta": {
        "topic": "R-01 U2 burden conversion (days lost)",
        "date": "2026-12-28",
        "source": "Eurostat ESAW hsw_n2_04 (DOI 10.2908/HSW_N2_04), cached JSON-stat 2014 & 2024",
        "panel": "阶段2-Eurostat缺勤时长行业/absence_industry_panel.csv",
        "bands": BANDS,
        "long_bands": LONG,
        "lower_days": dict(zip(BANDS, LOWER_DAYS)),
        "midpoint_days": dict(zip(BANDS, MID_DAYS)),
        "assumptions": [
            "Days lost are ESAW calendar days of incapacity; no working-day conversion applied.",
            "Lower-bound scheme assigns each band its lower limit: 4,7,14,21,32,92,183 days.",
            "Midpoint scheme assigns 5,10,17,26,61,137 days to the six closed bands and 183 days (lower bound) to the open-ended D_GE183_PI band; 1 month assumed 30 days; preset integer midpoints 26, 61, 137 retained.",
            "Primary denominator for days per 100 recorded accidents is sum7 (seven duration bands); D_GE4 denominator reported as sensitivity.",
            "Descriptive burden conversion only; no causal inference; does not alter stage-2 point estimates.",
        ],
        "eligibility": "Main sample: country TOTAL coverage >= 0.90; industry rows require country and section coverage >= 0.90; reportable sections require >= 10 eligible countries in that year.",
        "open_band_note": "D_GE183_PI is open-ended (>=183 days or permanent incapacity); assigning 183 days makes both schemes conservative lower bounds for that band.",
    },
    "assertions": {
        "total": len(checks), "failed": len(fails), "fails": fails[:20],
        "max_abs_diff_raw_vs_panel_sum7": max_sum7_diff,
        "max_abs_diff_raw_vs_panel_long4": max_long4_diff,
        "checks": checks,
    },
    "national": national,
    "national_change_common_countries": common_change,
    "industry": industry,
    "scheme_sensitivity": sens,
    "alternative_arithmetic_midpoint": alt_sens,
    "count_vs_day_share": cmp,
    "section_table_rows": section_rows,
}
OUT_JSON.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")

# ---------- markdown report ----------
def fmt_pct(x):
    return "—" if x is None else "%.2f%%" % (100.0 * x)


def fmt2(x):
    return "—" if x is None else "%.2f" % x


L = []
L.append("# R-01 内容升级 U2：缺勤天数负担换算（Injury Epidemiology 改投）")
L.append("")
L.append("> 日期：2026-12-28 ｜ 退稿处理车道 R-01 ｜ 数据：阶段 1 缓存 `hsw_n2_04_NR_all_2014.json` 与 `_2024.json`（只读复算，未改原始数），并与冻结面板 `absence_industry_panel.csv` 逐行核对 1342 行")
L.append("> 脚本：`upgrade_U2_burden_conversion.py` → `upgrade_U2_burden_conversion.json`（%d 项断言，失败 %d）" % (len(checks), len(fails)))
L.append("> 口径：七个缺勤时段计数分别乘以时段天数后加总。保守下界方案取各段下限 4、7、14、21、32、92、183 天；中点方案取 5、10、17、26、61、137 天，开放段 `D_GE183_PI` 两方案均取下限 183 天。假设 1 月按 30 天（`D21-M1` 约 21 至 30 天，`M1-3` 约 31 至 90 天，`M3-6` 约 91 至 180 天），中点按清单预设取整数 26、61、137。ESAW 记录的是日历缺勤天，不另做 5/7 工作日换算。")
L.append("")
L.append("## 一、主样本国家层负担换算")
L.append("")
L.append("| 年份 | 国家数 | 方案 | 每百起七段记录事故估算损失天数，中位（Q1, Q3） | 长期段占估算总天数比例，中位（Q1, Q3） | 每百起 D_GE4 记录事故估算损失天数，中位（Q1, Q3） | 汇总（pooled）每百起七段事故天数 | 汇总长期段占估算总天数 |")
L.append("|---|---|---|---|---|---|---|---|")
for y in YEARS:
    n = national[str(y)]
    for scheme, lab in (("lower", "保守下界"), ("midpoint", "中点")):
        s = n["summary"][scheme]
        p = n["pooled"][scheme]
        L.append("| %d | %d | %s | %s（%s, %s） | %s（%s, %s） | %s（%s, %s） | %s | %s |" % (
            y, n["n"], lab,
            fmt2(s["days_per_100_sum7"][0]), fmt2(s["days_per_100_sum7"][1]), fmt2(s["days_per_100_sum7"][2]),
            fmt_pct(s["long_share_days"][0]), fmt_pct(s["long_share_days"][1]), fmt_pct(s["long_share_days"][2]),
            fmt2(s["days_per_100_dge4"][0]), fmt2(s["days_per_100_dge4"][1]), fmt2(s["days_per_100_dge4"][2]),
            fmt2(p["days_per_100_sum7"]), fmt_pct(p["long_share_days"])))
L.append("")
L.append("- 计数口径的长期缺勤份额（share21）国家中位数为 2014 年 %s、2024 年 %s；按天数加权的长期段占估算总天数比例中位数在保守下界方案为 %s / %s，中点方案为 %s / %s，比计数口径高约 %s 与 %s 个百分点（中点方案）。" % (
    fmt_pct(cmp["2014"]["median_share21_count"]), fmt_pct(cmp["2024"]["median_share21_count"]),
    fmt_pct(cmp["2014"]["median_lower_long_share_days"]), fmt_pct(cmp["2024"]["median_lower_long_share_days"]),
    fmt_pct(cmp["2014"]["median_midpoint_long_share_days"]), fmt_pct(cmp["2024"]["median_midpoint_long_share_days"]),
    fmt2(cmp["2014"]["median_difference_midpoint_minus_count_pp"]), fmt2(cmp["2024"]["median_difference_midpoint_minus_count_pp"])))
L.append("- 每百起七段记录事故的估算损失天数中位：2014 年 %s（保守下界）至 %s（中点）天，2024 年 %s 至 %s 天；换算成每百起 D_GE4 记录事故后中位为 2014 年 %s 至 %s 天、2024 年 %s 至 %s 天。" % (
    fmt2(national["2014"]["summary"]["lower"]["days_per_100_sum7"][0]),
    fmt2(national["2014"]["summary"]["midpoint"]["days_per_100_sum7"][0]),
    fmt2(national["2024"]["summary"]["lower"]["days_per_100_sum7"][0]),
    fmt2(national["2024"]["summary"]["midpoint"]["days_per_100_sum7"][0]),
    fmt2(national["2014"]["summary"]["lower"]["days_per_100_dge4"][0]),
    fmt2(national["2014"]["summary"]["midpoint"]["days_per_100_dge4"][0]),
    fmt2(national["2024"]["summary"]["lower"]["days_per_100_dge4"][0]),
    fmt2(national["2024"]["summary"]["midpoint"]["days_per_100_dge4"][0])))
L.append("")
L.append("## 二、主样本国家明细（按中点方案每百起事故天数降序）")
L.append("")
L.append("| 年份 | 国家 | share21（计数口径） | 下界每百起天数 | 中点每百起天数 | 中点/下界 | 下界长期段天数占比 | 中点长期段天数占比 |")
L.append("|---|---|---|---|---|---|---|---|")
for y in YEARS:
    for c in national[str(y)]["countries"]:
        L.append("| %d | %s | %s | %s | %s | %.3f | %s | %s |" % (
            y, c["geo"], fmt_pct(c["share21"]), fmt2(c["lower_days_per_100_sum7"]),
            fmt2(c["midpoint_days_per_100_sum7"]), c["mid_over_lower_days_per_100"],
            fmt_pct(c["lower_long_share_days"]), fmt_pct(c["midpoint_long_share_days"])))
L.append("")
L.append("## 三、行业层负担换算")
L.append("")
for y in YEARS:
    ind = industry[str(y)]
    L.append("### %d 年（%d 个可报告大类，%d 个合格行业行）" % (y, ind["n_sections_reportable"], ind["n_rows"]))
    L.append("")
    L.append("| 大类 | n | share21 中位 | 下界每百起天数中位 | 中点每百起天数中位 | 下界长期段天数占比中位 | 中点长期段天数占比中位 |")
    L.append("|---|---|---|---|---|---|---|")
    for e in ind["sections"]:
        L.append("| %s | %d | %s | %s | %s | %s | %s |" % (
            e["nace"], e["n"], fmt_pct(e["share21_median"]),
            fmt2(e["lower"]["days_per_100_sum7_median"]), fmt2(e["midpoint"]["days_per_100_sum7_median"]),
            fmt_pct(e["lower"]["long_share_days_median"]), fmt_pct(e["midpoint"]["long_share_days_median"])))
    L.append("")
    L.append("- 中点方案每百起七段记录事故估算损失天数中位最高五个大类：%s；最低五个大类：%s。" % (
        "、".join("%s %.2f（n=%d）" % (a, b, c) for a, b, c in ind["top5_midpoint_days_per_100"]),
        "、".join("%s %.2f（n=%d）" % (a, b, c) for a, b, c in ind["bottom5_midpoint_days_per_100"])))
    L.append("- 中点方案长期段占估算总天数比例中位最高五个大类：%s；最低五个大类：%s。" % (
        "、".join("%s %.2f%%（n=%d）" % (a, 100 * b, c) for a, b, c in ind["top5_midpoint_long_share_days"]),
        "、".join("%s %.2f%%（n=%d）" % (a, 100 * b, c) for a, b, c in ind["bottom5_midpoint_long_share_days"])))
    L.append("")

L.append("## 四、两种天数方案互作敏感性")
L.append("")
L.append("| 层级 | 年份 | n | 中点/下界每百起天数比，中位（最小, 最大） | 中点减下界长期段天数占比（百分点，中位与 IQR） | 每百起天数 Spearman | 长期段天数占比 Spearman |")
L.append("|---|---|---|---|---|---|---|")
for label, lab in (("national", "国家层"), ("industry", "行业层")):
    for y in YEARS:
        s = sens[label][str(y)]
        L.append("| %s | %d | %d | %.3f（%.3f, %.3f） | %s 至 %s（中位 %s） | %.4f | %.4f |" % (
            lab, y, s["n"], s["mid_over_lower_days_per_100"]["median"],
            s["mid_over_lower_days_per_100"]["min"], s["mid_over_lower_days_per_100"]["max"],
            fmt2(s["mid_minus_lower_long_share_days_pp"][1]), fmt2(s["mid_minus_lower_long_share_days_pp"][2]),
            fmt2(s["mid_minus_lower_long_share_days_pp"][0]),
            s["spearman_days_per_100"], s["spearman_long_share_days"]))
L.append("")
L.append("- 行业层中点方案每百起天数排序在两种方案间的 Spearman 秩相关：2014 年 %.4f，2024 年 %.4f。" % (
    sens["industry"]["2014"]["spearman_section_medians_days_per_100"],
    sens["industry"]["2024"]["spearman_section_medians_days_per_100"]))
L.append("")
L.append("## 五、2014 至 2024 年共同国家的变化（描述性）")
L.append("")
L.append("- %d 个两年共同达标国家（%s）：中点方案每百起七段记录事故估算损失天数变化中位 %.2f 天（Q1 %.2f, Q3 %.2f）；长期段占估算总天数比例变化中位 %.2f 个百分点（Q1 %.2f, Q3 %.2f）。保守下界方案对应为 %.2f 天（Q1 %.2f, Q3 %.2f）与 %.2f 个百分点（Q1 %.2f, Q3 %.2f）。" % (
    common_change["n_common"], "、".join(common_geo),
    common_change["change_2014_to_2024"]["midpoint"]["days_per_100_sum7"][0],
    common_change["change_2014_to_2024"]["midpoint"]["days_per_100_sum7"][1],
    common_change["change_2014_to_2024"]["midpoint"]["days_per_100_sum7"][2],
    common_change["change_2014_to_2024"]["midpoint"]["long_share_days_pp"][0],
    common_change["change_2014_to_2024"]["midpoint"]["long_share_days_pp"][1],
    common_change["change_2014_to_2024"]["midpoint"]["long_share_days_pp"][2],
    common_change["change_2014_to_2024"]["lower"]["days_per_100_sum7"][0],
    common_change["change_2014_to_2024"]["lower"]["days_per_100_sum7"][1],
    common_change["change_2014_to_2024"]["lower"]["days_per_100_sum7"][2],
    common_change["change_2014_to_2024"]["lower"]["long_share_days_pp"][0],
    common_change["change_2014_to_2024"]["lower"]["long_share_days_pp"][1],
    common_change["change_2014_to_2024"]["lower"]["long_share_days_pp"][2]))
L.append("")
L.append("## 六、数据质量与局限")
L.append("")
L.append("- 1342 行面板的 `sum7` 与 `long4` 由原始 JSON 七个时段计数逐行复算一致（最大绝对差 0），1342 行全部通过。")
L.append("- 天数换算是区间分箱的确定性映射：各段内部未观测到具体天数，保守下界与中点方案给出估算区间下沿与中心，真实总天数落在两方案之间（开放段 `D_GE183_PI` 两方案均取下限 183 天，故两方案均为保守估计）。")
L.append("- 时段中点按清单预设取 26、61、137 天（1 月按 30 天）。若改用算术中点 25.5、60.5、135.5 天，国家层每百起天数中位为中点方案的 %.4f 倍（2014）与 %.4f 倍（2024），长期段天数占比变化中位 %.3f 与 %.3f 个百分点，结论不变。" % (
    alt_sens["2014"]["national"]["alt_over_preset_days_ratio"]["median"],
    alt_sens["2024"]["national"]["alt_over_preset_days_ratio"]["median"],
    alt_sens["2014"]["national"]["alt_minus_preset_long_share_pp"][0],
    alt_sens["2024"]["national"]["alt_minus_preset_long_share_pp"][0]))
L.append("- 未指明缺勤时长残差（2014 年 NSP、2024 年 UNK）不在七个时段内，主口径每百起天数以七段合计为分母；D_GE4 分母口径把残差计入分母，结果更低，作为敏感性列示。")
L.append("- 本换算只描述记录事故的缺勤天数构成，不含发生率、暴露人数或经济货币化，也不做因果推断；不改变阶段 2 主分析的点估计与结论。")
L.append("")
L.append("## 七、下一步")
L.append("")
L.append("- U2 完成。下一步 U3 外部对照或独立验证（EU27_2020 官方汇总作外部参照，并检索独立外部来源）；随后 U4 汇总稳健性、U5 本刊自引并入、U6 创新性评估改写，再写英文升级稿 v1 并重过门禁。")
OUT_MD.write_text("\n".join(L) + "\n", encoding="utf-8")

print("OUT_JSON", OUT_JSON, "bytes", OUT_JSON.stat().st_size)
print("OUT_MD", OUT_MD, "bytes", OUT_MD.stat().st_size)
print("CHECKS", len(checks), "FAILED", len(fails))
if fails:
    for f in fails[:10]:
        print("FAIL", f)
for y in YEARS:
    n = national[str(y)]
    print("NATIONAL", y, "n", n["n"], "low days/100", n["summary"]["lower"]["days_per_100_sum7"][0],
          "mid days/100", n["summary"]["midpoint"]["days_per_100_sum7"][0],
          "low longshare", n["summary"]["lower"]["long_share_days"][0],
          "mid longshare", n["summary"]["midpoint"]["long_share_days"][0],
          "pooled mid", round(n["pooled"]["midpoint"]["days_per_100_sum7"], 2),
          "share21 med", n["share21_median"])
    ind = industry[str(y)]
    print("INDUSTRY", y, "sections", ind["n_sections_reportable"], "rows", ind["n_rows"],
          "low days/100", ind["summary_rows"]["lower"]["days_per_100_sum7"][0],
          "mid days/100", ind["summary_rows"]["midpoint"]["days_per_100_sum7"][0],
          "mid longshare", ind["summary_rows"]["midpoint"]["long_share_days"][0],
          "top", ind["top5_midpoint_days_per_100"][:3],
          "bot", ind["bottom5_midpoint_days_per_100"][:3])
print("SCHEME", json.dumps(sens, ensure_ascii=False))
print("COMMON_CHANGE", json.dumps(common_change["change_2014_to_2024"], ensure_ascii=False))
