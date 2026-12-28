# -*- coding: utf-8 -*-
"""退稿处理车道 R-01 · 内容升级 U1：未指明缺勤时长残差的部分识别界（partial identification bounds）。

只读冻结面板 阶段2-Eurostat缺勤时长行业/absence_industry_panel.csv（不联网、不改原始数）。
定义（对每个 year × geo × nace 行，当 sum7 + residual_n > 0）：
    下界 lb = long4 / (sum7 + residual_n)
    上界 ub = (long4 + residual_n) / (sum7 + residual_n)
    宽度 width = ub - lb = residual_n / (sum7 + residual_n)
点估计 share21 = long4 / sum7 必须落在 [lb, ub] 内（assert）。
输出 upgrade_U1_partial_bounds.json，供英文升级稿与数字对账引用。
"""
import csv
import json
import statistics as st
from pathlib import Path

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
S2 = BASE / "阶段2-Eurostat缺勤时长行业"
S3 = BASE / "阶段3-Eurostat缺勤时长行业"
PANEL = S2 / "absence_industry_panel.csv"
OUT_JSON = S3 / "upgrade_U1_partial_bounds.json"
YEARS = (2014, 2024)

INT_FIELDS = ["year", "is_total", "flag_b_country", "flag_b_nace", "valid_share", "dge4_ge20",
              "elig_080", "elig_085", "elig_090", "elig_095", "ind_090"]
NUM_FIELDS = ["dge4", "total", "fat", "nsp", "unk", "residual_n", "sum7", "long4",
              "cov", "share21", "unspecified_share", "share21_total",
              "country_cov", "country_share21", "contrast_pp_090"]


def fnum(s):
    if s is None:
        return None
    s = s.strip()
    if s == "" or s.lower() in ("na", "nan", "null"):
        return None
    v = float(s)
    if v != v:  # NaN
        return None
    return v


rows = []
with open(PANEL, newline="", encoding="utf-8-sig") as fh:
    for r in csv.DictReader(fh):
        for k in INT_FIELDS:
            r[k] = int(float(r[k])) if r[k].strip() != "" else None
        for k in NUM_FIELDS:
            r[k] = fnum(r[k])
        rows.append(r)

assert len(rows) == 1342, len(rows)

# ---------- compute bounds per row ----------
n_no_denom = 0
n_width_pos = 0
n_share_present = 0
assertions = []

max_resid_identity = 0.0
max_resid_national = 0.0
resid_gt2_rows = []
for r in rows:
    r["lb"] = r["ub"] = r["width"] = None
    if r["dge4"] is not None and r["sum7"] is not None and r["residual_n"] is not None:
        diff = abs(r["dge4"] - r["sum7"] - r["residual_n"])
        if diff > max_resid_identity:
            max_resid_identity = diff
        if r["nace"] == "TOTAL" and diff > max_resid_national:
            max_resid_national = diff
        if diff > 2:
            resid_gt2_rows.append([r["year"], r["geo"], r["nace"], diff])
    den = (r["sum7"] or 0.0) + (r["residual_n"] or 0.0)
    if den <= 0:
        assert r["valid_share"] == 0, ("zero denominator but valid_share=1", r["year"], r["geo"], r["nace"])
        n_no_denom += 1
        continue
    lb = r["long4"] / den
    ub = (r["long4"] + r["residual_n"]) / den
    r["lb"] = lb
    r["ub"] = ub
    r["width"] = ub - lb
    if r["width"] > 0:
        n_width_pos += 1
    if r["share21"] is not None:
        n_share_present += 1
        assert lb - 1e-12 <= r["share21"] <= ub + 1e-12, (r["year"], r["geo"], r["nace"], lb, r["share21"], ub)

assertions.append({"name": "residual_identity_national_max_abs_le_2", "value": max_resid_national,
                   "pass": max_resid_national <= 2.0})
assertions.append({"name": "residual_identity_all_rows_max_abs_le_3_one_row",
                   "value": {"max_abs": max_resid_identity, "rows_gt2": resid_gt2_rows},
                   "pass": max_resid_identity <= 3.0 and len(resid_gt2_rows) == 1})
assertions.append({"name": "point_estimate_inside_bounds_all_rows", "value": n_share_present, "pass": True})
assertions.append({"name": "zero_denominator_rows_all_invalid_share",
                   "value": {"zero_denominator_rows": n_no_denom,
                             "valid_share_rows": sum(1 for r in rows if r["valid_share"] == 1)},
                   "pass": n_no_denom == 64})
assertions.append({"name": "all_elig_090_rows_have_bounds",
                   "value": sum(1 for r in rows if r["elig_090"] == 1 and r["lb"] is None),
                   "pass": all(r["lb"] is not None for r in rows if r["elig_090"] == 1)})

total_by = {(r["year"], r["geo"]): r for r in rows if r["nace"] == "TOTAL"}
sec_by = {}
for r in rows:
    if r["nace"] != "TOTAL":
        sec_by.setdefault((r["year"], r["nace"]), []).append(r)


def med(v):
    return st.median(v) if v else None


def q4(xs):
    xs = sorted(xs)
    if not xs:
        return None, None, None
    if len(xs) == 1:
        return xs[0], xs[0], xs[0]
    q = st.quantiles(xs, n=4, method="inclusive")
    return st.median(xs), q[0], q[2]


def r4(x):
    return None if x is None else round(x, 4)


def r2(x):
    return None if x is None else round(x, 2)


# ---------- national main sample (country TOTAL, elig_090 == 1) ----------
national_main = {}
for y in YEARS:
    elig = sorted(r["geo"] for r in rows
                  if r["year"] == y and r["nace"] == "TOTAL" and r["elig_090"] == 1)
    recs = []
    for g in elig:
        r = total_by[(y, g)]
        recs.append({
            "geo": g,
            "share21": r4(r["share21"]),
            "lb": r4(r["lb"]),
            "ub": r4(r["ub"]),
            "width": r4(r["width"]),
            "residual_n": r["residual_n"],
            "sum7": r["sum7"],
            "long4": r["long4"],
        })
    widths = [total_by[(y, g)]["width"] for g in elig]
    wmed, wq1, wq3 = q4(widths)
    lmed, lq1, lq3 = q4([total_by[(y, g)]["lb"] for g in elig])
    umed, uq1, uq3 = q4([total_by[(y, g)]["ub"] for g in elig])
    smed, sq1, sq3 = q4([total_by[(y, g)]["share21"] for g in elig])
    max_w_geo = max(elig, key=lambda g: total_by[(y, g)]["width"])
    nonzero = [g for g in elig if total_by[(y, g)]["width"] > 0]
    # median point estimate vs median lb/ub shift (pp)
    national_main[str(y)] = {
        "n_countries": len(elig),
        "countries": elig,
        "n_width_zero": len(elig) - len(nonzero),
        "n_width_positive": len(nonzero),
        "width_positive_countries": nonzero,
        "share21_median": r4(smed),
        "share21_q1": r4(sq1),
        "share21_q3": r4(sq3),
        "lb_median": r4(lmed),
        "lb_q1": r4(lq1),
        "lb_q3": r4(lq3),
        "ub_median": r4(umed),
        "ub_q1": r4(uq1),
        "ub_q3": r4(uq3),
        "width_median": r4(wmed),
        "width_q1": r4(wq1),
        "width_q3": r4(wq3),
        "width_max": r4(total_by[(y, max_w_geo)]["width"]),
        "width_max_geo": max_w_geo,
        "median_shift_down_pp": r2(100.0 * (smed - lmed)),
        "median_shift_up_pp": r2(100.0 * (umed - smed)),
        "per_country": recs,
    }

assert len(national_main["2014"]["countries"]) == 18
assert len(national_main["2024"]["countries"]) == 18
assert national_main["2014"]["share21_median"] == 0.4036
assert national_main["2024"]["share21_median"] == 0.4761
assertions.append({"name": "national_main_n_18_both_years", "value": [18, 18], "pass": True})
assertions.append({"name": "national_median_reproduced_0.4036_0.4761", "value": [0.4036, 0.4761], "pass": True})

# ---------- industry main sample (reportable sections n >= 10) ----------
section_main = {}
for y in YEARS:
    secs = {}
    for n in sorted({r["nace"] for r in rows if r["nace"] != "TOTAL"}):
        rs = [r for r in sec_by[(y, n)] if r["elig_090"] == 1]
        secs[n] = {
            "n": len(rs),
            "reportable": len(rs) >= 10,
            "share21_median": r4(med([r["share21"] for r in rs])) if rs else None,
            "lb_median": r4(med([r["lb"] for r in rs])) if rs else None,
            "ub_median": r4(med([r["ub"] for r in rs])) if rs else None,
            "width_median": r4(med([r["width"] for r in rs])) if rs else None,
            "width_max": r4(max(r["width"] for r in rs)) if rs else None,
            "n_width_positive": sum(1 for r in rs if r["width"] > 0),
        }
    rep = [n for n in secs if secs[n]["reportable"]]
    # per-industry row-level width distribution across all eligible rows in reportable sections
    all_ind = [r for n in rep for r in sec_by[(y, n)] if r["elig_090"] == 1]
    widths = [r["width"] for r in all_ind]
    wmed, wq1, wq3 = q4(widths)
    section_main[str(y)] = {
        "n_reportable_sections": len(rep),
        "reportable_sections": rep,
        "nonreportable_sections": [n for n in secs if not secs[n]["reportable"]],
        "n_eligible_industry_rows": len(all_ind),
        "n_rows_width_positive": sum(1 for w in widths if w > 0),
        "row_width_median": r4(wmed),
        "row_width_q1": r4(wq1),
        "row_width_q3": r4(wq3),
        "row_width_max": r4(max(widths)) if widths else None,
        "row_width_max_nace": max(all_ind, key=lambda r: r["width"])["nace"] if all_ind else None,
        "row_width_max_geo": max(all_ind, key=lambda r: r["width"])["geo"] if all_ind else None,
        "per_section": secs,
    }

assert section_main["2014"]["n_reportable_sections"] == 20
assert section_main["2024"]["n_reportable_sections"] == 21
assert "T" in section_main["2014"]["nonreportable_sections"]
assert section_main["2014"]["per_section"]["T"]["n"] == 8
assertions.append({"name": "section_main_n_reportable_20_21", "value": [20, 21], "pass": True})
assertions.append({"name": "section_T_2014_n_8_not_reportable", "value": 8, "pass": True})

# ---------- contrast bounds (industry share21 minus country TOTAL share21) ----------
contrast_bounds = {}
for y in YEARS:
    secs = {}
    rep = section_main[str(y)]["reportable_sections"]
    all_rows = []
    for n in rep:
        rs = [r for r in sec_by[(y, n)] if r["elig_090"] == 1]
        # point contrast in pp from panel field, bounds in pp
        clb = [100.0 * (r["lb"] - total_by[(y, r["geo"])]["ub"]) for r in rs]
        cub = [100.0 * (r["ub"] - total_by[(y, r["geo"])]["lb"]) for r in rs]
        cpt = [r["contrast_pp_090"] for r in rs if r["contrast_pp_090"] is not None]
        assert len(cpt) == len(rs)
        for r, lbv, ubv in zip(rs, clb, cub):
            assert lbv - 1e-9 <= r["contrast_pp_090"] <= ubv + 1e-9, (y, n, r["geo"], lbv, r["contrast_pp_090"], ubv)
        secs[n] = {
            "n": len(rs),
            "contrast_median_pp": r2(med(cpt)),
            "contrast_lb_median_pp": r2(med(clb)),
            "contrast_ub_median_pp": r2(med(cub)),
            "n_strictly_positive": sum(1 for v in clb if v > 0),
            "n_strictly_negative": sum(1 for v in cub if v < 0),
            "n_cross_zero": sum(1 for a, b in zip(clb, cub) if a <= 0 <= b),
        }
        all_rows.extend(zip(clb, cub))
    top = sorted(rep, key=lambda x: -secs[x]["contrast_median_pp"])[:5]
    bot = sorted(rep, key=lambda x: secs[x]["contrast_median_pp"])[:5]
    contrast_bounds[str(y)] = {
        "n_industry_country_pairs": len(all_rows),
        "n_pairs_strictly_positive": sum(1 for a, b in all_rows if a > 0),
        "n_pairs_strictly_negative": sum(1 for a, b in all_rows if b < 0),
        "n_pairs_cross_zero": sum(1 for a, b in all_rows if a <= 0 <= b),
        "top5": [[x, secs[x]["contrast_median_pp"], secs[x]["n"]] for x in top],
        "bottom5": [[x, secs[x]["contrast_median_pp"], secs[x]["n"]] for x in bot],
        "per_section": secs,
    }

# ---------- out-of-main-sample countries (national TOTAL, elig_090 == 0) ----------
out_of_main = {}
for y in YEARS:
    lst = []
    for r in sorted([r for r in rows if r["year"] == y and r["nace"] == "TOTAL" and r["elig_090"] != 1],
                    key=lambda x: x["geo"]):
        lst.append({
            "geo": r["geo"],
            "share21": r4(r["share21"]),
            "lb": r4(r["lb"]),
            "ub": r4(r["ub"]),
            "width": r4(r["width"]),
            "residual_n": r["residual_n"],
            "sum7": r["sum7"],
            "long4": r["long4"],
            "cov": r4(r["cov"]),
            "unspecified_share": r4(r["unspecified_share"]),
        })
    out_of_main[str(y)] = lst

# ---------- all-row width summary ----------
all_widths = [r["width"] for r in rows if r["width"] is not None]
res_all = {
    "n_rows": len(rows),
    "n_rows_width_zero": sum(1 for w in all_widths if w == 0),
    "n_rows_width_positive": n_width_pos,
    "width_median": r4(med(all_widths)),
    "width_max": r4(max(all_widths)) if all_widths else None,
}

result = {
    "meta": {
        "task": "退稿处理车道 R-01 · 内容升级 U1 部分识别界",
        "date": "2026-12-28",
        "source_panel": str(PANEL),
        "definition": {
            "lb": "long4 / (sum7 + residual_n)",
            "ub": "(long4 + residual_n) / (sum7 + residual_n)",
            "width": "residual_n / (sum7 + residual_n)",
            "note": "未指明残差全部落在长期段外为下界，全部落入长期段内为上界；只读冻结面板复算，未改原始数。",
        },
    },
    "assertions": assertions,
    "national_main": national_main,
    "section_main": section_main,
    "contrast_bounds": contrast_bounds,
    "out_of_main_countries": out_of_main,
    "all_rows_summary": res_all,
}

assert all(a["pass"] for a in assertions), [a for a in assertions if not a["pass"]]
with open(OUT_JSON, "w", encoding="utf-8") as fh:
    json.dump(result, fh, ensure_ascii=False, indent=2)

print("WROTE", OUT_JSON)
print("assertions:", len(assertions), "pass:", sum(1 for a in assertions if a["pass"]))
for y in YEARS:
    nm = national_main[str(y)]
    sm = section_main[str(y)]
    cb = contrast_bounds[str(y)]
    print(f"== {y} national main n={nm['n_countries']} width>0:{nm['n_width_positive']} "
          f"width_med={nm['width_median']} max={nm['width_max']}@{nm['width_max_geo']} "
          f"share_med={nm['share21_median']} lb_med={nm['lb_median']} ub_med={nm['ub_median']}")
    print(f"   sections reportable={sm['n_reportable_sections']} ind_rows={sm['n_eligible_industry_rows']} "
          f"rows_width>0={sm['n_rows_width_positive']} row_width_med={sm['row_width_median']} max={sm['row_width_max']}")
    print(f"   contrast pairs={cb['n_industry_country_pairs']} pos_robust={cb['n_pairs_strictly_positive']} "
          f"neg_robust={cb['n_pairs_strictly_negative']} cross0={cb['n_pairs_cross_zero']}")
    for rec in out_of_main[str(y)]:
        print(f"   OUT {rec['geo']}: share21={rec['share21']} lb={rec['lb']} ub={rec['ub']} "
              f"width={rec['width']} residual_n={rec['residual_n']} cov={rec['cov']} unspec={rec['unspecified_share']}")
