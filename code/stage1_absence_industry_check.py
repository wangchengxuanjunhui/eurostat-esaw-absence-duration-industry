# -*- coding: utf-8 -*-
"""round-013 候选 1 阶段 1 数据核查：hsw_n2_04（Accidents at work by days lost and NACE Rev. 2 activity）。
只读本地缓存 hsw_n2_04_NR_all_2014.json 与 _2024.json，不联网，不改任何稿件/台账/锁。
产出 stage1_absence_industry_check.json 与两张覆盖表 CSV。
"""
import json, statistics as st, csv
from pathlib import Path
from collections import defaultdict, Counter

S1 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段1-Eurostat缺勤时长行业")
CACHE = S1 / "_cache"
BANDS = ["D4-6", "D7-13", "D14-20", "D21-M1", "M1-3", "M3-6", "D_GE183_PI"]
LONG = ["D21-M1", "M1-3", "M3-6", "D_GE183_PI"]
YEARS = (2014, 2024)
fails = []
checks = 0
def check(cond, msg):
    global checks
    checks += 1
    if not cond:
        fails.append(msg)

def load(y):
    return json.loads((CACHE / ("hsw_n2_04_NR_all_%d.json" % y)).read_text(encoding="utf-8"))

def unpack(d):
    ids = d["id"]; sizes = d["size"]
    strides = {}; s = 1
    for dim in reversed(ids):
        strides[dim] = s; s *= sizes[ids.index(dim)]
    rev = {}
    for dim in ids:
        cats = d["dimension"][dim]["category"]
        idx = cats.get("index", {})
        if isinstance(idx, list): idx = {k: i for i, k in enumerate(idx)}
        rev[dim] = {i: n for n, i in idx.items()}
    V = {}; S = {}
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
    if not xs: return None, None, None
    if len(xs) == 1: return xs[0], xs[0], xs[0]
    q = st.quantiles(xs, n=4, method="inclusive")
    return st.median(xs), q[0], q[2]

Y = {}
for y in YEARS:
    d = load(y); V, S = unpack(d); ys = str(y)
    check(d.get("label") == "Accidents at work by days lost and NACE Rev. 2 activity", "title %s" % y)
    check("TOTAL" in d["dimension"]["nace_r2"]["category"]["label"], "nace TOTAL %s" % y)
    nace_lab = dict(d["dimension"]["nace_r2"]["category"]["label"])
    sev_lab = dict(d["dimension"]["severity"]["category"]["label"])
    geos = sorted({r[4] for r in V})
    countries = [g for g in geos if len(g) == 2 and g.isalpha() and g not in ("EU", "ZK")]
    secs = sorted([n for n in nace_lab if len(n) == 1 and n.isalpha()])
    twod = sorted([n for n in nace_lab if len(n) == 3])
    check(len(secs) == 21 and len(twod) == 90, "nace counts %s %s" % (len(secs), len(twod)))
    check(len(countries) == (31 if y == 2014 else 30), "countries %s" % len(countries))
    check(all(k in sev_lab for k in ["TOTAL", "D_GE4", "NSP", "UNK", "FAT"] + BANDS), "severity labels %s" % y)
    G = lambda nace, sev, g: V.get(("A", nace, sev, "NR", g, ys))
    cy = {}; resid_max = 0
    for g in countries:
        bs = sum(G("TOTAL", b, g) or 0.0 for b in BANDS)
        lon = sum(G("TOTAL", b, g) or 0.0 for b in LONG)
        dge = G("TOTAL", "D_GE4", g)
        nsp = G("TOTAL", "NSP", g); unk = G("TOTAL", "UNK", g)
        rescat = unk if unk is not None else nsp
        resid = None if dge is None else round(dge - bs - (rescat or 0.0), 1)
        if resid is not None: resid_max = max(resid_max, abs(resid))
        cy[g] = dict(sum7=bs, longsum=lon, dge4=dge, nsp=nsp, unk=unk, total=G("TOTAL", "TOTAL", g),
                     fat=G("TOTAL", "FAT", g), residual_cat=("UNK" if unk is not None else ("NSP" if nsp is not None else None)),
                     residual=resid, cov=(round(bs / dge, 6) if dge else None),
                     share21=(round(lon / bs, 6) if bs else None))
    check(resid_max <= 2.0, "D_GE4 = sum7 + residual(not specified) residual max %s in %s" % (resid_max, y))
    # flag inventory
    fc = Counter((rec[4], rec[5]) for rec in S)
    ftype = Counter((rec[4], rec[2], rec[5]) for rec in S)
    flag_geos = sorted({g for (g, yy) in fc if len(g) == 2})
    flags = {g: dict(n=fc[(g, ys)], by_severity=dict(Counter({s: v for (gg, s, yy), v in ftype.items() if gg == g})),
                     n_value_cells=sum(1 for r in V if r[4] == g)) for g in sorted({gg for (gg, yy) in fc if len(gg) == 2})}
    good = sorted([g for g in cy if cy[g]["cov"] is not None and cy[g]["cov"] >= 0.90])
    low = sorted([g for g in cy if cy[g]["cov"] is not None and cy[g]["cov"] < 0.90])
    zero = sorted([g for g in cy if cy[g]["cov"] is None])
    med, q1, q3 = q4([cy[g]["share21"] for g in good])
    good_unfl = [g for g in good if g not in flag_geos]
    med_u, q1_u, q3_u = q4([cy[g]["share21"] for g in good_unfl])
    # industry coverage
    ind = {}
    for n in secs:
        gd = []; lo = []; ze = []; mi = []
        for g in countries:
            bs = sum(G(n, b, g) or 0.0 for b in BANDS)
            dge = G(n, "D_GE4", g)
            if dge is None and bs == 0:
                mi.append(g); continue
            if not dge:
                ze.append(g); continue
            cov = bs / dge
            if bs > 0 and cov >= 0.90:
                gd.append((g, round(sum(G(n, b, g) or 0.0 for b in LONG) / bs, 6)))
            else:
                lo.append((g, round(cov, 4)))
        ss = [s for _, s in gd]; med_n, q1_n, q3_n = q4(ss)
        good_nat = [(g, s) for g, s in gd if g in good]
        ss_nat = [s for _, s in good_nat]; mn, q1n, q3n = q4(ss_nat)
        ind[n] = dict(label=nace_lab[n], n_good=len(gd), n_low=len(lo), n_zero=len(ze), n_missing=len(mi),
                      n_good_ge10=len(gd) >= 10,
                      n_good_nat=len(good_nat),
                      median_share21=round(mn, 4) if ss_nat else None,
                      q=[round(q1n, 4), round(q3n, 4)] if ss_nat else None,
                      good=[g for g, _ in gd], good_nat=[g for g, _ in good_nat], low=[x[0] for x in lo], zero=ze, missing=mi)
    Y[y] = dict(n_values=len(V), countries=countries, n_countries=len(countries),
                cy=cy, resid_max=resid_max, flag_geos=flag_geos, flags=flags,
                good=good, low=low, zero=zero, good_unflagged=good_unfl,
                share21_median=round(med, 4) if med else None,
                share21_iqr=[round(q1, 4), round(q3, 4)] if med else None,
                share21_median_unflagged=round(med_u, 4) if med_u else None,
                share21_iqr_unflagged=[round(q1_u, 4), round(q3_u, 4)] if med_u else None,
                industry=ind,
                nsp_rows=sum(1 for k in V if k[2] == "NSP" and V[k] > 0),
                unk_rows=sum(1 for k in V if k[2] == "UNK" and V[k] > 0))

# within-country contrast and change
def s21_year(y, nace, g):
    Vv = RAW[y]; ys = str(y)
    bs = sum(Vv.get(("A", nace, b, "NR", g, ys), 0.0) or 0.0 for b in BANDS)
    lon = sum(Vv.get(("A", nace, b, "NR", g, ys), 0.0) or 0.0 for b in LONG)
    return (lon / bs) if bs else None

RAW = {}
for y in YEARS:
    V, S = unpack(load(y)); RAW[y] = V

contrast = {}
change = {}
for n in ["TOTAL"] + sorted(Y[2024]["industry"]):
    # within-country contrast each year: countries with TOTAL cov>=0.90 and nace cov>=0.90
    contrast[n] = {}
    for y in YEARS:
        diffs = []
        for g in Y[y]["countries"]:
            cyg = Y[y]["cy"][g]
            if cyg["cov"] is None or cyg["cov"] < 0.90:
                continue
            if n == "TOTAL":
                continue
            dge = RAW[y].get(("A", n, "D_GE4", "NR", g, str(y)))
            bs = sum(RAW[y].get(("A", n, b, "NR", g, str(y)), 0.0) or 0.0 for b in BANDS)
            if not dge or not bs or bs / dge < 0.90:
                continue
            si = s21_year(y, n, g)
            if si is None: continue
            diffs.append((g, 100 * (si - cyg["share21"])))
        if diffs:
            ds = sorted(d for _, d in diffs)
            contrast[n][str(y)] = dict(n=len(diffs), median_diff_pp=round(st.median(ds), 2),
                                       q1=round(st.quantiles(ds, n=4, method="inclusive")[0], 2) if len(ds) > 1 else round(ds[0], 2),
                                       q3=round(st.quantiles(ds, n=4, method="inclusive")[2], 2) if len(ds) > 1 else round(ds[0], 2),
                                       n_above=sum(1 for _, d in diffs if d > 0), n_below=sum(1 for _, d in diffs if d < 0),
                                       n_equal=sum(1 for _, d in diffs if d == 0),
                                       min=[min(diffs, key=lambda x: x[1])[0], round(min(ds), 2)], max=[max(diffs, key=lambda x: x[1])[0], round(max(ds), 2)])
    # change 2014 -> 2024 paired among countries with both years eligible for that nace and TOTAL cov>=0.90
    if n == "TOTAL":
        common = sorted(set(Y[2014]["good"]) & set(Y[2024]["good"]))
        s14 = {g: Y[2014]["cy"][g]["share21"] for g in common}
        s24 = {g: Y[2024]["cy"][g]["share21"] for g in common}
    else:
        c14 = set(Y[2014]["industry"][n]["good"]); c24 = set(Y[2024]["industry"][n]["good"])
        common = sorted(c14 & c24)
        s14 = {g: s21_year(2014, n, g) for g in common}
        s24 = {g: s21_year(2024, n, g) for g in common}
    diffs = sorted(100 * (s24[g] - s14[g]) for g in common if s14[g] is not None and s24[g] is not None)
    flagged = sorted(set(Y[2014]["flag_geos"]))
    common_u = [g for g in common if g not in flagged]
    diffs_u = sorted(100 * (s24[g] - s14[g]) for g in common_u if s14.get(g) is not None and s24.get(g) is not None)
    change[n] = dict(n=len(common), common=common,
                     median_change_pp=round(st.median(diffs), 2) if diffs else None,
                     n_up=sum(1 for d in diffs if d > 0), n_down=sum(1 for d in diffs if d < 0), n_same=sum(1 for d in diffs if d == 0),
                     q1=round(st.quantiles(diffs, n=4, method="inclusive")[0], 2) if len(diffs) > 1 else None,
                     q3=round(st.quantiles(diffs, n=4, method="inclusive")[2], 2) if len(diffs) > 1 else None,
                     n_unflagged=len(common_u),
                     median_change_unflagged_pp=round(st.median(diffs_u), 2) if diffs_u else None,
                     n_up_unflagged=sum(1 for d in diffs_u if d > 0), n_down_unflagged=sum(1 for d in diffs_u if d < 0))

# 2-digit coverage
labs24 = dict(load(2024)["dimension"]["nace_r2"]["category"]["label"])
V24 = RAW[2024]
twod = sorted([n for n in labs24 if len(n) == 3])
tw = {}
for n in twod:
    c90 = c50 = c20 = 0
    for g in Y[2024]["countries"]:
        dge = V24.get(("A", n, "D_GE4", "NR", g, "2024"))
        bs = sum(V24.get(("A", n, b, "NR", g, "2024"), 0.0) or 0.0 for b in BANDS)
        if dge and bs and bs / dge >= 0.90:
            c90 += 1
            if dge >= 50: c50 += 1
            if dge >= 20: c20 += 1
    tw[n] = dict(label=labs24[n], n_ge90=c90, n_ge90_dge4_ge50=c50, n_ge90_dge4_ge20=c20)
tw_sum = dict(codes=len(twod),
              codes_ge10_ge90=sum(1 for v in tw.values() if v["n_ge90"] >= 10),
              codes_ge10_ge90_ge50=sum(1 for v in tw.values() if v["n_ge90_dge4_ge50"] >= 10),
              codes_ge10_ge90_ge20=sum(1 for v in tw.values() if v["n_ge90_dge4_ge20"] >= 10),
              top=[(n, tw[n]["n_ge90"], tw[n]["n_ge90_dge4_ge50"]) for n in sorted(tw, key=lambda k: -tw[k]["n_ge90"])[:8]])

# top/bottom contrast 2024 (n>=10)
c24 = [(n, contrast[n]["2024"]) for n in Y[2024]["industry"] if contrast[n].get("2024")]
top = sorted([x for x in c24 if x[1]["n"] >= 10], key=lambda x: -x[1]["median_diff_pp"])[:5]
bot = sorted([x for x in c24 if x[1]["n"] >= 10], key=lambda x: x[1]["median_diff_pp"])[:5]

out = dict(meta=dict(dataset="hsw_n2_04", title="Accidents at work by days lost and NACE Rev. 2 activity",
                     doi="10.2908/HSW_N2_04", updated="2026-09-25", unit="NR", years=list(YEARS),
                     bands=BANDS, long=LONG, severity_categories=12,
                     note_nonfatal="duration bands apply to non-fatal accidents; FAT present as separate severity context"),
          checks_passed=checks, fails=fails,
          years=Y, contrast=contrast, change=change, twod_summary=tw_sum, twod=tw,
          top5_contrast_2024=[[n, v["median_diff_pp"], v["n"], v["n_above"]] for n, v in top],
          bottom5_contrast_2024=[[n, v["median_diff_pp"], v["n"], v["n_above"]] for n, v in bot])
(S1 / "stage1_absence_industry_check.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")

# CSVs
with (S1 / "country_coverage_2014_2024.csv").open("w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["year", "geo", "dge4", "sum7", "longsum", "residual_cat", "residual_n", "cov", "share21", "nsp", "unk", "total", "fat", "eligible_cov_ge_090", "flag_b_country"])
    for y in YEARS:
        for g in Y[y]["countries"]:
            r = Y[y]["cy"][g]
            w.writerow([y, g, r["dge4"], r["sum7"], r["longsum"], r["residual_cat"], r["residual"], r["cov"], r["share21"], r["nsp"], r["unk"], r["total"], r["fat"],
                        int(g in Y[y]["good"]), int(g in Y[y]["flag_geos"])])
with (S1 / "section_summary_2014_2024.csv").open("w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["nace", "label", "n_good_2014", "median21_2014", "contrast_2014_pp", "n_pairs_2014",
                "n_good_2024", "median21_2024", "contrast_2024_pp", "n_pairs_2024", "n_change", "median_change_pp", "n_up", "n_down"])
    for n in sorted(Y[2024]["industry"]):
        a = Y[2014]["industry"][n]; b = Y[2024]["industry"][n]
        ca = contrast[n].get("2014", {}); cb = contrast[n].get("2024", {})
        ch = change[n]
        w.writerow([n, b["label"], a["n_good"], a["median_share21"], ca.get("median_diff_pp"), ca.get("n"),
                    b["n_good"], b["median_share21"], cb.get("median_diff_pp"), cb.get("n"), ch["n"], ch["median_change_pp"], ch["n_up"], ch["n_down"]])

print("ASSERTIONS", checks, "FAILS", len(fails), fails[:3])
for y in YEARS:
    print(y, "n_values", Y[y]["n_values"], "countries", Y[y]["n_countries"], "good", len(Y[y]["good"]), "low", len(Y[y]["low"]), "zero", Y[y]["zero"], "flag_geos", Y[y]["flag_geos"])
    print("  good:", Y[y]["good"])
    print("  share21 median", Y[y]["share21_median"], Y[y]["share21_iqr"], "unflagged", Y[y]["share21_median_unflagged"], Y[y]["share21_iqr_unflagged"])
    print("  residual max", Y[y]["resid_max"], "NSP rows", Y[y]["nsp_rows"], "UNK rows", Y[y]["unk_rows"])
print("TOTAL change", {k: v for k, v in change["TOTAL"].items() if k != "common"})
print("contrast top 2024", [[n, v["median_diff_pp"], v["n"], v["n_above"]] for n, v in top])
print("contrast bot 2024", [[n, v["median_diff_pp"], v["n"], v["n_above"]] for n, v in bot])
print("twod_summary", tw_sum["codes"], tw_sum["codes_ge10_ge90"], tw_sum["codes_ge10_ge90_ge20"], tw_sum["codes_ge10_ge90_ge50"], tw_sum["top"])
print("section contrast 2024 / change:")
for n in sorted(Y[2024]["industry"]):
    cb = contrast[n].get("2024", {}); ch = change[n]
    print(" ", n, "n_good", Y[2024]["industry"][n]["n_good"], "s21", Y[2024]["industry"][n]["median_share21"],
          "con", cb.get("median_diff_pp"), "n", cb.get("n"), "up", cb.get("n_above"),
          "| chg n", ch["n"], "med", ch["median_change_pp"], "up/dn", ch["n_up"], ch["n_down"], "unfl", ch["median_change_unflagged_pp"], ch["n_unflagged"])


