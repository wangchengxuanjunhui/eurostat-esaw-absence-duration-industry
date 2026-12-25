# -*- coding: utf-8 -*-
"""round-013 候选 1 阶段 2 数据准备：Eurostat ESAW hsw_n2_04 行业 x 缺勤时长面板（2014 与 2024）。

只读阶段 1 缓存（不联网），不改任何稿件、台账与投稿锁。
输出：
  absence_industry_panel.csv  国家年 x NACE（TOTAL + 21 个一级大类）长面板
  build_checks.json           构建断言与对账结果（对齐阶段 1 简报与 JSON）
"""
import csv
import json
import statistics as st
from pathlib import Path
from collections import Counter

S2 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段2-Eurostat缺勤时长行业")
S1 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段1-Eurostat缺勤时长行业")
CACHE = S1 / "_cache"
YEARS = (2014, 2024)
BANDS = ["D4-6", "D7-13", "D14-20", "D21-M1", "M1-3", "M3-6", "D_GE183_PI"]
LONG = ["D21-M1", "M1-3", "M3-6", "D_GE183_PI"]
THRESHOLDS = (0.80, 0.85, 0.90, 0.95)

checks = []
def check(cond, msg):
    checks.append({"check": msg, "pass": bool(cond)})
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


def q4(xs):
    xs = sorted(xs)
    if not xs:
        return None, None, None
    if len(xs) == 1:
        return round(xs[0], 4), round(xs[0], 4), round(xs[0], 4)
    q = st.quantiles(xs, n=4, method="inclusive")
    return round(st.median(xs), 4), round(q[0], 4), round(q[2], 4)


stage1 = json.loads((S1 / "stage1_absence_industry_check.json").read_text(encoding="utf-8"))
row_out = []
summary = {}
for y in YEARS:
    d = json.loads((CACHE / ("hsw_n2_04_NR_all_%d.json" % y)).read_text(encoding="utf-8"))
    V, S = unpack(d)
    ys = str(y)
    nace_lab = dict(d["dimension"]["nace_r2"]["category"]["label"])
    geos = sorted({r[4] for r in V})
    countries = [g for g in geos if len(g) == 2 and g.isalpha() and g not in ("EU", "ZK")]
    sections = sorted([n for n in nace_lab if len(n) == 1 and n.isalpha()])
    check(len(countries) == (31 if y == 2014 else 30), "countries %d = %d" % (y, len(countries)))
    check(len(sections) == 21, "21 NACE sections %d" % y)
    check(len(V) == (43148 if y == 2014 else 38192), "value cells %d = %d" % (y, len(V)))
    country_set = set(countries)
    b_country = sorted({r[4] for r in S if r[4] in country_set and "b" in str(S[r])})
    u_country = sorted({r[4] for r in S if r[4] in country_set and "u" in str(S[r])})
    b_nace = {(r[1], r[4]) for r in S if r[4] in country_set and "b" in str(S[r])}
    check(b_country == stage1["years"][ys]["flag_geos"], "flag_b country list %d" % y)
    check(u_country == [], "no u flags on countries %d" % y)

    def cell(nace, sev, g):
        return V.get(("A", nace, sev, "NR", g, ys))

    def calc(nace, g):
        vals = {sev: cell(nace, sev, g) for sev in BANDS + ["D_GE4", "TOTAL", "FAT", "NSP", "UNK"]}
        sum7 = sum(vals[b] or 0.0 for b in BANDS)
        long4 = sum(vals[b] or 0.0 for b in LONG)
        dge4 = vals["D_GE4"]
        total = vals["TOTAL"]
        nsp = vals["NSP"]
        unk = vals["UNK"]
        residual_n = unk if unk is not None else nsp
        residual_cat = "UNK" if unk is not None else ("NSP" if nsp is not None else None)
        cov = sum7 / dge4 if dge4 else None
        share21 = long4 / sum7 if sum7 else None
        unspec = residual_n / dge4 if (dge4 and residual_n is not None) else None
        share_tot = long4 / total if total else None
        valid = 1 if (sum7 > 0 and dge4 is not None) else 0
        return dict(dge4=dge4, total=total, fat=vals["FAT"], nsp=nsp, unk=unk,
                    residual_cat=residual_cat, residual_n=residual_n, sum7=sum7, long4=long4,
                    cov=cov, share21=share21, unspecified_share=unspec, share21_total=share_tot,
                    valid=valid, dge4_ge20=int(dge4 >= 20) if dge4 is not None else 0)

    # 国家层 TOTAL
    cy = {}
    for g in countries:
        r = calc("TOTAL", g)
        cy[g] = r
    # 残差校验
    resid_max = 0.0
    for g in countries:
        r = cy[g]
        if r["dge4"] is not None:
            resid = r["dge4"] - r["sum7"] - (r["residual_n"] or 0.0)
            resid_max = max(resid_max, abs(resid))
    check(resid_max <= 2.0, "residual max <=2 (%d)" % y)

    good = sorted(g for g in countries if cy[g]["cov"] is not None and cy[g]["cov"] >= 0.90)
    low = sorted(g for g in countries if cy[g]["cov"] is not None and cy[g]["cov"] < 0.90)
    check(good == stage1["years"][ys]["good"], "good list aligns stage1 %d" % y)
    check(low == stage1["years"][ys]["low"], "low list aligns stage1 %d" % y)
    med, q1, q3 = q4([cy[g]["share21"] for g in good])
    check(med == stage1["years"][ys]["share21_median"], "national median share21 %d %s" % (y, med))
    check([q1, q3] == stage1["years"][ys]["share21_iqr"], "national IQR %d" % y)
    # 行业层计数与中位对齐阶段 1
    for n in sections:
        gn = []
        for g in countries:
            r = calc(n, g)
            if r["valid"] and cy[g]["cov"] is not None and cy[g]["cov"] >= 0.90 and r["cov"] is not None and r["cov"] >= 0.90:
                gn.append(r["share21"])
        s1i = stage1["years"][ys]["industry"][n]
        m, _, _ = q4(gn)
        check(len(gn) == s1i["n_good_nat"], "section %s n_good_nat %d = %d" % (n, y, len(gn)))
        check(m == s1i["median_share21"], "section %s median %d equals stage1" % (n, y))
        # n_good 行业自身覆盖（不限国家 TOTAL）也核对
        count_good_any = 0
        for g in countries:
            r = calc(n, g)
            if r["valid"] and r["cov"] is not None and r["cov"] >= 0.90:
                count_good_any += 1
        check(count_good_any == s1i["n_good"], "section %s n_good %d" % (n, y))

    check(sum(1 for k in V if k[2] == "NSP" and V[k] > 0) == (1903 if y == 2014 else 0), "NSP nonzero rows %d" % y)
    check(sum(1 for k in V if k[2] == "UNK" and V[k] > 0) == (0 if y == 2014 else 1404), "UNK nonzero rows %d" % y)

    # 输出行
    for g in countries:
        trow = cy[g]
        for n in ["TOTAL"] + sections:
            if n == "TOTAL":
                r = trow
            else:
                r = calc(n, g)
            elig = {}
            for thr in THRESHOLDS:
                key = "elig_%03d" % int(round(thr * 100))
                if n == "TOTAL":
                    elig[key] = int(r["valid"] == 1 and r["cov"] is not None and r["cov"] >= thr)
                else:
                    elig[key] = int(r["valid"] == 1 and r["cov"] is not None and r["cov"] >= thr
                                     and trow["valid"] == 1 and trow["cov"] is not None and trow["cov"] >= thr)
            contrast = None
            if n != "TOTAL" and elig["elig_090"] == 1 and trow["share21"] is not None and r["share21"] is not None:
                contrast = 100.0 * (r["share21"] - trow["share21"])
            if n == "TOTAL":
                ind_090 = int(r["valid"] == 1 and r["cov"] is not None and r["cov"] >= 0.90)
            else:
                ind_090 = int(r["valid"] == 1 and r["cov"] is not None and r["cov"] >= 0.90)
            row_out.append({
                "year": y, "geo": g, "nace": n, "nace_label": nace_lab[n],
                "is_total": int(n == "TOTAL"),
                "dge4": r["dge4"], "total": r["total"], "fat": r["fat"],
                "nsp": r["nsp"], "unk": r["unk"], "residual_cat": r["residual_cat"],
                "residual_n": r["residual_n"], "sum7": r["sum7"], "long4": r["long4"],
                "cov": r["cov"], "share21": r["share21"], "unspecified_share": r["unspecified_share"],
                "share21_total": r["share21_total"], "flag_b_country": int(g in b_country),
                "flag_b_nace": int((n, g) in b_nace), "valid_share": r["valid"],
                "dge4_ge20": r["dge4_ge20"],
                "country_cov": trow["cov"], "country_share21": trow["share21"],
                "elig_080": elig["elig_080"], "elig_085": elig["elig_085"],
                "elig_090": elig["elig_090"], "elig_095": elig["elig_095"],
                "ind_090": ind_090, "contrast_pp_090": contrast,
            })
    summary[ys] = dict(n_values=len(V), n_countries=len(countries), good=good, low=low,
                       share21_median=med, share21_iqr=[q1, q3], resid_max=round(resid_max, 1),
                       flag_b_country=b_country)
    print(y, "countries", len(countries), "good", len(good), "median", med, "resid_max", resid_max,
          "flag_b", b_country)

fields = ["year", "geo", "nace", "nace_label", "is_total", "dge4", "total", "fat", "nsp", "unk",
          "residual_cat", "residual_n", "sum7", "long4", "cov", "share21", "unspecified_share",
          "share21_total", "flag_b_country", "flag_b_nace", "valid_share", "dge4_ge20",
          "country_cov", "country_share21", "elig_080", "elig_085", "elig_090", "elig_095",
          "ind_090", "contrast_pp_090"]
with (S2 / "absence_industry_panel.csv").open("w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=fields)
    w.writeheader()
    for r in row_out:
        w.writerow(r)

fails = [c for c in checks if not c["pass"]]
out = dict(meta=dict(dataset="hsw_n2_04", doi="10.2908/HSW_N2_04", updated="2026-09-25",
                     years=list(YEARS), bands=BANDS, long=LONG, thresholds=list(THRESHOLDS),
                     unit="NR", n_rows=len(row_out), n_sections=21),
           checks_total=len(checks), checks_failed=len(fails), fails=fails,
           summary=summary)
(S2 / "build_checks.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print("ROWS", len(row_out), "CHECKS", len(checks), "FAILS", len(fails), fails[:5])
