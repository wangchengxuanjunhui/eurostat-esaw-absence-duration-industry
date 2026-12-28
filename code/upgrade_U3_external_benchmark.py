# -*- coding: utf-8 -*-
"""退稿处理车道 R-01 · 内容升级 U3：外部基准与独立验证（Injury Epidemiology 改投）。

只读阶段 1 缓存 JSON（hsw_n2_04_NR_all_2014.json / _2024.json）与冻结面板
阶段2-Eurostat缺勤时长行业/absence_industry_panel.csv；不联网、不改原始数。
外部独立来源：马耳他国家统计局（NSO Malta）Accidents at Work: January-June 2024
新闻稿 PDF（转存于 论文流水线/_src/NSO-Accidents-at-Work-Jan-Jun2024.pdf），
Table 2（pp. 3-5）按缺勤天数分组的非致死事故计数。

输出 upgrade_U3_external_benchmark.json，供英文升级稿、STROBE 清单与数字对账引用。
"""
import csv
import hashlib
import json
import statistics as st
from pathlib import Path

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
S1 = BASE / "阶段1-Eurostat缺勤时长行业"
CACHE = S1 / "_cache"
S2 = BASE / "阶段2-Eurostat缺勤时长行业"
S3 = BASE / "阶段3-Eurostat缺勤时长行业"
PANEL = S2 / "absence_industry_panel.csv"
PDF = BASE / "_src" / "NSO-Accidents-at-Work-Jan-Jun2024.pdf"
OUT_JSON = S3 / "upgrade_U3_external_benchmark.json"
YEARS = (2014, 2024)
BANDS = ["D4-6", "D7-13", "D14-20", "D21-M1", "M1-3", "M3-6", "D_GE183_PI"]
LONG = ["D21-M1", "M1-3", "M3-6", "D_GE183_PI"]
EU27 = {"BE", "BG", "CZ", "DK", "DE", "EE", "IE", "EL", "ES", "FR", "HR", "IT",
        "CY", "LV", "LT", "LU", "HU", "MT", "NL", "AT", "PL", "PT", "RO", "SI",
        "SK", "FI", "SE"}
BAND_LABELS = ["4-6 days", "7-13 days", "14-20 days", "21 days to 1 month",
               "1-3 months", "3-6 months", "Permanent incapacity or 183 days or over"]

checks = []


def check(cond, name, value):
    rec = {"name": name, "value": value, "pass": bool(cond)}
    checks.append(rec)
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
        idx = d["dimension"][dim]["category"].get("index", {})
        if isinstance(idx, list):
            idx = {k: i for i, k in enumerate(idx)}
        cats[dim] = idx
    rev = {dim: {i: n for n, i in cats[dim].items()} for dim in ids}
    V = {}
    S = {}
    for k, v in d.get("value", {}).items():
        pos = int(k)
        rec = tuple(rev[dim][(pos // strides[dim]) % sizes[ids.index(dim)]] for dim in ids)
        V[rec] = float(v)
    for k, v in d.get("status", {}).items():
        pos = int(k)
        rec = tuple(rev[dim][(pos // strides[dim]) % sizes[ids.index(dim)]] for dim in ids)
        S[rec] = v
    return V, S


def r4(x):
    return None if x is None else round(x, 4)


def r2(x):
    return None if x is None else round(x, 2)


def calc(rec):
    vals = {sev: rec.get(sev) for sev in BANDS + ["D_GE4", "TOTAL", "FAT", "NSP", "UNK"]}
    sum7 = sum(vals[b] or 0.0 for b in BANDS)
    long4 = sum(vals[b] or 0.0 for b in LONG)
    dge4 = vals["D_GE4"]
    residual_n = vals["UNK"] if vals["UNK"] is not None else vals["NSP"]
    residual_cat = "UNK" if vals["UNK"] is not None else ("NSP" if vals["NSP"] is not None else None)
    cov = sum7 / dge4 if dge4 else None
    share21 = long4 / sum7 if sum7 else None
    den = sum7 + (residual_n or 0.0)
    lb = long4 / den if den > 0 else None
    ub = (long4 + (residual_n or 0.0)) / den if den > 0 else None
    return {
        "total": vals["TOTAL"], "dge4": dge4, "fat": vals["FAT"],
        "nsp": vals["NSP"], "unk": vals["UNK"],
        "residual_cat": residual_cat, "residual_n": residual_n,
        "sum7": sum7, "long4": long4, "cov": cov, "share21": share21,
        "residual_share": (residual_n / dge4) if (dge4 and residual_n is not None) else None,
        "lb": lb, "ub": ub, "width": (ub - lb) if (lb is not None and ub is not None) else None,
        "identity_diff": (dge4 - sum7 - (residual_n or 0.0)) if dge4 is not None else None,
        "bands": {b: vals[b] for b in BANDS},
    }


raw = {}
for y in YEARS:
    d = json.loads((CACHE / ("hsw_n2_04_NR_all_%d.json" % y)).read_text(encoding="utf-8"))
    raw[y] = (d, *unpack(d))

# ---------- A. EU27_2020 official aggregate ----------
eu27 = {}
for y in YEARS:
    d, V, S = raw[y]
    ys = str(y)

    def cell(g, sev, nace="TOTAL"):
        return V.get(("A", nace, sev, "NR", g, ys))

    rec = {sev: cell("EU27_2020", sev) for sev in BANDS + ["D_GE4", "TOTAL", "FAT", "NSP", "UNK"]}
    agg = calc(rec)
    eu27[ys] = agg

check(r4(eu27["2014"]["cov"]) == 0.6793 and r4(eu27["2024"]["cov"]) == 0.9599,
      "eu27_coverage_reproduced_0.6793_0.9599",
      {"2014": r4(eu27["2014"]["cov"]), "2024": r4(eu27["2024"]["cov"])})
check(r4(eu27["2014"]["share21"]) == 0.4408 and r4(eu27["2024"]["share21"]) == 0.4192,
      "eu27_share21_reproduced_44.08_41.92",
      {"2014": r4(eu27["2014"]["share21"]), "2024": r4(eu27["2024"]["share21"])})
check(abs(eu27["2014"]["identity_diff"]) <= 2 and abs(eu27["2024"]["identity_diff"]) <= 2,
      "eu27_dge4_equals_sum7_plus_residual_abs_le_2",
      {"2014": eu27["2014"]["identity_diff"], "2024": eu27["2024"]["identity_diff"]})
check(all(eu27[ys]["lb"] - 1e-12 <= eu27[ys]["share21"] <= eu27[ys]["ub"] + 1e-12 for ys in ("2014", "2024")),
      "eu27_point_inside_partial_bounds",
      {ys: [r4(eu27[ys]["lb"]), r4(eu27[ys]["ub"])] for ys in ("2014", "2024")})
eu27_change_pp = 100.0 * (eu27["2024"]["share21"] - eu27["2014"]["share21"])
eu27["change_pp"] = eu27_change_pp
check(eu27_change_pp < 0, "eu27_share21_declines_2014_to_2024", r2(eu27_change_pp))

# ---------- B. member-state sum consistency check ----------
member_check = {}
for y in YEARS:
    d, V, S = raw[y]
    ys = str(y)
    geos = set(r[4] for r in V)
    members = sorted(EU27 & geos)
    check(len(members) == 27 and sorted(EU27 - geos) == [], "eu27_members_all_present_%d" % y,
          {"n": len(members), "missing": sorted(EU27 - geos)})

    def val(g, sev):
        return V.get(("A", "TOTAL", sev, "NR", g, ys))

    sums = {}
    diffs = {}
    for sev in BANDS + ["D_GE4", "TOTAL", "FAT", "NSP", "UNK"]:
        eu_val = val("EU27_2020", sev)
        s27 = sum(val(g, sev) or 0.0 for g in members)
        if eu_val is None and all(val(g, sev) is None for g in members):
            continue
        sums[sev] = s27
        diffs[sev] = None if eu_val is None else eu_val - s27
    band_diffs = [diffs[b] for b in BANDS if b in diffs]
    band_diff_sum = sum(band_diffs)
    zero_band_countries = sorted(g for g in members
                                 if sum(val(g, b) or 0.0 for b in BANDS) == 0
                                 and (val(g, "D_GE4") or 0) > 0
                                 and (val(g, "NSP") or 0) == (val(g, "D_GE4") or 0))
    b_countries = sorted(g for g in members
                         if any(str(S.get(("A", "TOTAL", b, "NR", g, ys), "")).find("b") >= 0
                                for b in BANDS))
    member_check[ys] = {
        "n_members": len(members),
        "sum27": sums, "eu27_minus_sum27": diffs,
        "band_diff_sum": band_diff_sum,
        "nsp_diff": diffs.get("NSP"),
        "band_nsp_offset_sum": band_diff_sum + (diffs.get("NSP") or 0.0),
        "zero_band_all_residual_countries": zero_band_countries,
        "b_flag_band_countries": b_countries,
    }

m24 = member_check["2024"]
max_abs_24 = max(abs(v) for k, v in m24["eu27_minus_sum27"].items() if k in BANDS or k == "UNK")
check(max_abs_24 <= 2.0, "member_sum_2024_matches_eu27_within_rounding",
      {"max_abs_diff": max_abs_24, "diffs": m24["eu27_minus_sum27"]})
m14 = member_check["2014"]
check(m14["eu27_minus_sum27"].get("D_GE4") == 0 and m14["eu27_minus_sum27"].get("TOTAL") == 0
      and m14["eu27_minus_sum27"].get("FAT") == 0,
      "member_sum_2014_dge4_total_fat_exact",
      {k: m14["eu27_minus_sum27"].get(k) for k in ("D_GE4", "TOTAL", "FAT")})
check(all(m14["eu27_minus_sum27"][b] > 0 for b in BANDS)
      and m14["eu27_minus_sum27"].get("NSP") < 0
      and abs(m14["band_nsp_offset_sum"]) <= 10,
      "member_sum_2014_band_nsp_offset_documented",
      {"band_diff_sum": m14["band_diff_sum"], "nsp_diff": m14["nsp_diff"],
       "offset_sum": m14["band_nsp_offset_sum"],
       "zero_band_all_residual_countries": m14["zero_band_all_residual_countries"],
       "b_flag_band_countries": m14["b_flag_band_countries"]})

# ---------- C. main sample comparison from frozen panel ----------
rows = []
with open(PANEL, newline="", encoding="utf-8-sig") as fh:
    for r in csv.DictReader(fh):
        rows.append(r)
total_rows = {(int(r["year"]), r["geo"]): r for r in rows if r["nace"] == "TOTAL"}
main = {}
for y in YEARS:
    elig = [r for r in total_rows.values() if int(r["year"]) == y and r["elig_090"] == "1"]
    elig.sort(key=lambda r: r["geo"])
    long4 = sum(float(r["long4"]) for r in elig)
    sum7 = sum(float(r["sum7"]) for r in elig)
    shares = [float(r["share21"]) for r in elig]
    main[str(y)] = {
        "n": len(elig), "countries": [r["geo"] for r in elig],
        "median_share21": st.median(shares),
        "median_share21_r4": r4(st.median(shares)),
        "pooled_share21": long4 / sum7,
        "pooled_share21_r4": r4(long4 / sum7),
        "sum_long4": long4, "sum_sum7": sum7,
    }
    check(len(elig) == 18, "main_sample_n_18_%d" % y, len(elig))

check(main["2014"]["median_share21_r4"] == 0.4036 and main["2024"]["median_share21_r4"] == 0.4761,
      "main_sample_median_reproduced_0.4036_0.4761",
      [main["2014"]["median_share21_r4"], main["2024"]["median_share21_r4"]])
common = sorted(set(main["2014"]["countries"]) & set(main["2024"]["countries"]))
paired = [float(total_rows[(2024, g)]["share21"]) - float(total_rows[(2014, g)]["share21"]) for g in common]
paired_med_pp = 100.0 * st.median(paired)
common_unflagged = [g for g in common
                    if total_rows[(2014, g)]["flag_b_country"] == "0"
                    and total_rows[(2024, g)]["flag_b_country"] == "0"]
paired_unflagged = [float(total_rows[(2024, g)]["share21"]) - float(total_rows[(2014, g)]["share21"])
                    for g in common_unflagged]
paired_unflagged_pp = 100.0 * st.median(paired_unflagged)
check(r2(paired_med_pp) == 1.34, "main_sample_paired_median_change_reproduced_1.34",
      {"n_common": len(common), "paired_median_pp": r2(paired_med_pp),
       "n_unflagged_both": len(common_unflagged),
       "paired_median_unflagged_pp": r2(paired_unflagged_pp)})
comparison = {}
for y in YEARS:
    ys = str(y)
    med = main[ys]["median_share21"]
    pooled = main[ys]["pooled_share21"]
    comparison[ys] = {
        "eu27_share21": eu27[ys]["share21"],
        "main_median_share21": med,
        "main_pooled_share21": pooled,
        "eu27_minus_main_median_pp": 100.0 * (eu27[ys]["share21"] - med),
        "eu27_minus_main_pooled_pp": 100.0 * (eu27[ys]["share21"] - pooled),
    }
sign_2014 = comparison["2014"]["eu27_minus_main_median_pp"] > 0
sign_2024 = comparison["2024"]["eu27_minus_main_median_pp"] < 0
check(sign_2014 and sign_2024, "eu27_vs_main_median_direction_reversal",
      {ys: r2(comparison[ys]["eu27_minus_main_median_pp"]) for ys in ("2014", "2024")})

# ---------- D. Malta NSO national release cross-check ----------
NSO = {
    "2023_full_year": {"page": "p.3", "le3": 724, "d4_6": 252, "d7_13": 571,
                       "d14_20": 242, "dge21": 400, "total": 2189},
    "2023_jan_jun": {"page": "p.4", "le3": 348, "d4_6": 131, "d7_13": 262,
                     "d14_20": 124, "dge21": 197, "total": 1062},
    "2024_jan_jun": {"page": "p.5", "le3": 335, "d4_6": 117, "d7_13": 292,
                     "d14_20": 132, "dge21": 209, "total": 1085},
}
for k, v in NSO.items():
    s = v["le3"] + v["d4_6"] + v["d7_13"] + v["d14_20"] + v["dge21"]
    check(s == v["total"], "nso_%s_columns_sum_to_total" % k, {"sum": s, "total": v["total"]})
    v["n4plus"] = v["d4_6"] + v["d7_13"] + v["d14_20"] + v["dge21"]
    v["share21_4plus"] = v["dge21"] / v["n4plus"]
    v["share21_all"] = v["dge21"] / v["total"]

# ESAW MT 2024
d24, V24, S24 = raw[2024]
mt_rec = {sev: V24.get(("A", "TOTAL", sev, "NR", "MT", "2024"))
          for sev in BANDS + ["D_GE4", "TOTAL", "FAT", "NSP", "UNK"]}
mt_esaw = calc(mt_rec)
mt_panel = total_rows[(2024, "MT")]
check(abs(mt_esaw["cov"] - 1.0) < 1e-9 and mt_esaw["residual_n"] == 0,
      "malta_esaw_2024_full_coverage_no_residual",
      {"cov": mt_esaw["cov"], "residual_n": mt_esaw["residual_n"]})
check(abs(mt_esaw["share21"] - float(mt_panel["share21"])) < 1e-9
      and mt_esaw["long4"] == float(mt_panel["long4"])
      and mt_esaw["sum7"] == float(mt_panel["sum7"]),
      "malta_esaw_2024_matches_panel_row",
      {"share21_raw": mt_esaw["share21"], "share21_panel": float(mt_panel["share21"]),
       "sum7": mt_esaw["sum7"], "long4": mt_esaw["long4"]})
for k, v in NSO.items():
    v["diff_vs_esaw_2024_pp"] = 100.0 * (v["share21_4plus"] - mt_esaw["share21"])
check(all(abs(v["diff_vs_esaw_2024_pp"]) <= 1.0 for v in NSO.values()),
      "malta_nso_shares_within_1pp_of_esaw_2024",
      {k: r2(v["diff_vs_esaw_2024_pp"]) for k, v in NSO.items()})

pdf_info = {"path": str(PDF), "exists": PDF.exists()}
if PDF.exists():
    pdf_info["bytes"] = PDF.stat().st_size
    pdf_info["sha256"] = hashlib.sha256(PDF.read_bytes()).hexdigest()
    try:
        import fitz  # PyMuPDF
        doc = fitz.open(str(PDF))
        pdf_info["pages"] = len(doc)
        ptext = {i + 1: doc[i].get_text() for i in range(len(doc))}
        tokens_ok = {
            "p3_2023_total_2189": "2,189" in ptext[3] and "400" in ptext[3],
            "p4_2023janjun_total_1062": "1,062" in ptext[4] and "197" in ptext[4],
            "p5_2024janjun_total_1085": "1,085" in ptext[5] and "209" in ptext[5],
        }
        pdf_info["text_token_check"] = tokens_ok
        check(all(tokens_ok.values()), "nso_pdf_totals_present_in_extracted_text", tokens_ok)
    except Exception as e:  # pragma: no cover
        pdf_info["text_extract_error"] = repr(e)
        check(False, "nso_pdf_totals_present_in_extracted_text", {"error": repr(e)})
else:
    check(False, "nso_pdf_present", {"path": str(PDF)})

# ---------- assemble ----------
fails = [c for c in checks if not c["pass"]]
out = {
    "meta": {
        "task": "退稿处理车道 R-01 · 内容升级 U3 外部基准与独立验证",
        "date": "2026-12-28",
        "target_journal": "Injury Epidemiology",
        "data": {
            "eurostat": "Eurostat ESAW hsw_n2_04, DOI 10.2908/HSW_N2_04, unit NR, 2014 and 2024",
            "panel": str(PANEL),
        },
        "definitions": {
            "sum7": "D4-6 + D7-13 + D14-20 + D21-M1 + M1-3 + M3-6 + D_GE183_PI",
            "long4": "D21-M1 + M1-3 + M3-6 + D_GE183_PI",
            "cov": "sum7 / D_GE4",
            "share21": "long4 / sum7",
            "residual_n": "UNK if present else NSP",
            "partial_bounds": "lb = long4/(sum7+residual_n); ub = (long4+residual_n)/(sum7+residual_n)",
        },
    },
    "eu27_aggregate": eu27,
    "member_state_sum_check": member_check,
    "main_sample_comparison": {"main_sample": main, "paired_countries": common,
                               "paired_median_change_pp": paired_med_pp,
                               "paired_median_change_pp_r2": r2(paired_med_pp),
                               "paired_unflagged_countries": common_unflagged,
                               "paired_unflagged_median_change_pp": r2(paired_unflagged_pp),
                               "comparison": comparison},
    "malta_nso_validation": {
        "source": "NSO Malta (National Statistics Office), Accidents at Work: January-June 2024, "
                  "Table 2 (pp. 3-5), hosted at ohsa.mt",
        "url": "https://ohsa.mt/sites/default/files/2025-04/NSO-Accidents-at-Work-Jan-Jun2024.pdf",
        "pdf": pdf_info,
        "nso_table2": {k: {kk: (r4(vv) if isinstance(vv, float) else vv) for kk, vv in v.items()}
                       for k, v in NSO.items()},
        "esaw_malta_2024": {k: (r4(v) if isinstance(v, float) else v)
                            for k, v in mt_esaw.items() if k != "bands"},
        "limitations": [
            "NSO table includes accidents with <=3 days absence; those are excluded from the 4+ day denominator.",
            "The 2024 NSO figure covers January-June 2024 (half-year), while ESAW 2024 is the full calendar year.",
            "Single-country sanity check; descriptive, not a formal equivalence test.",
            "Sector-level NSO percentages are not used because the half-year window and small sector cells make them non-comparable.",
        ],
    },
    "search_log": [
        "2026-12-28 web_search queries: Eurostat ESAW accidents at work days lost 21 days or more share EU27 2024; "
        "EU-OSHA occupational accidents long absence 21 days share; proportion occupational accidents absence more than 21 days Europe statistics.",
        "Found NSO Malta news release PDF (ohsa.mt) with days-absent table; downloaded and used as independent national source.",
        "Found Garcia-Moreno & Lopez-Ruiz (2026), Journal of Knowledge Dynamics, DOI 10.56082/jkd.2026.1.5: "
        "secondary analysis of Eurostat ESAW, not an independent data source; not used for validation.",
        "Eurostat Statistics Explained and EU-OSHA pages were secondary/contextual only; no second independent primary dataset with comparable >=21-day shares was used beyond NSO Malta.",
    ],
    "assertions": checks,
    "checks_total": len(checks),
    "checks_failed": len(fails),
    "fails": fails,
}
OUT_JSON.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")

print("EU27 2014 cov %.4f share21 %.4f lb %.4f ub %.4f" % (
    eu27["2014"]["cov"], eu27["2014"]["share21"], eu27["2014"]["lb"], eu27["2014"]["ub"]))
print("EU27 2024 cov %.4f share21 %.4f lb %.4f ub %.4f" % (
    eu27["2024"]["cov"], eu27["2024"]["share21"], eu27["2024"]["lb"], eu27["2024"]["ub"]))
print("EU27 change pp %.2f" % eu27_change_pp)
print("member sum diffs 2014", m14["eu27_minus_sum27"])
print("member sum diffs 2024", m24["eu27_minus_sum27"])
print("main sample", {ys: {k: round(v, 4) if isinstance(v, float) else v
                           for k, v in main[ys].items() if k in ("n", "median_share21", "pooled_share21")}
                      for ys in ("2014", "2024")})
print("paired median pp %.2f (n=%d), unflagged %.2f (n=%d)" % (
    paired_med_pp, len(common), paired_unflagged_pp, len(common_unflagged)))
print("EU27 minus main median pp", {ys: round(comparison[ys]["eu27_minus_main_median_pp"], 2) for ys in ("2014", "2024")})
print("EU27 minus main pooled pp", {ys: round(comparison[ys]["eu27_minus_main_pooled_pp"], 2) for ys in ("2014", "2024")})
print("ESAW MT 2024", {k: r4(mt_esaw[k]) for k in ("dge4", "sum7", "long4", "cov", "share21", "residual_n")})
for k, v in NSO.items():
    print("NSO", k, "n4plus", v["n4plus"], "share4plus %.4f" % v["share21_4plus"],
          "diff pp %.2f" % v["diff_vs_esaw_2024_pp"])
print("CHECKS", len(checks), "FAILS", len(fails), [c["name"] for c in fails])
