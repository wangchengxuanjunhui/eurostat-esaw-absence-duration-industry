# -*- coding: utf-8 -*-
"""Independent structural verification of Additional_file_1_InjuryEpidemiology_v6.md.

Read-only. Writes verify_additional_file_v6.json. Exit code 0 only if every check passes.
"""
import io
import json
import os
import re
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
ADD = os.path.join(BASE, "Additional_file_1_InjuryEpidemiology_v6.md")
MANU = os.path.join(BASE, "Manuscript_en_v6_InjuryEpidemiology.md")
OUT = os.path.join(BASE, "verify_additional_file_v6.json")

fails = []
checks = 0


def check(cond, msg):
    global checks
    checks += 1
    if not cond:
        fails.append(msg)


add = io.open(ADD, encoding="utf-8").read()
manu = io.open(MANU, encoding="utf-8").read()
lines = add.splitlines()

# ---------------------------------------------------------------- headings
expected_titles = [
    "Country-level long-term absence share (share21, %) in the 2014 and 2024 main samples, with break-flag and paired-sample markers",
    "Country-level paired change in long-term absence share, 2014 to 2024 (15 common countries)",
    "Partial identification bounds for countries outside the main sample",
    "Sign-flip permutation and exact sign tests for national and sector-level contrasts and paired changes",
    "Sector-level paired change in long-term absence share, 2014 to 2024, unified sample rule and old-rule comparison",
    "Sector-level estimated days lost per 100 accidents under lower-bound and midpoint schemes, 2014 and 2024",
    "Exploratory two-digit NACE results, 2024",
    "STROBE checklist (Additional file 1)",
    "2014 rest-of-industry contrast excluding the 2014 break-flagged countries (BE, FR, NL), with bootstrap 95% CIs and BH q",
]
for i, title in enumerate(expected_titles, 1):
    check(f"## Supplementary Table S{i}. {title}" in add, f"S{i} heading missing or altered")
    # exact list title in manuscript supplementary list
    check(title in manu, f"S{i} title not found in manuscript supplementary list")

check(add.count("## Supplementary Table S") == 9, "supplementary table heading count != 9")
check("TODO" not in add and "TBD" not in add, "placeholder text in Additional file")
for bad in ["Gate B", "Gate A", "R-01", "supersedes", "rejection-handling", "lane R-01",
            "Manuscript_en_", "verify_strobe_", "build_additional_file", "stage-1", "stage-2",
            "gate checks", "阶段", "../", "v5 manuscript", "v6 manuscript", "working version"]:
    check(bad not in add, f"internal or version marker in Additional file: {bad}")
for src in ["absence_industry_panel.csv", "results_stage2.json", "results_v02_addendum.json",
            "upgrade_U1_partial_bounds.json", "upgrade_U2_burden_conversion.json",
            "hsw_n2_04_NR_all_2024.json", "upgrade_U7_flag_rest_sensitivity.json", "docs/analysis_plan.md",
            "wangchengxuanjunhui/eurostat-esaw-absence-duration-industry"]:
    check(src in add, f"source file not documented: {src}")

# ---------------------------------------------------------------- split into table blocks
sections = {}
for i, title in enumerate(expected_titles, 1):
    marker = f"## Supplementary Table S{i}. "
    start = add.index(marker)
    next_pos = len(add)
    if i < 9:
        next_pos = add.index(f"## Supplementary Table S{i + 1}. ")
    sections[i] = add[start:next_pos]


def table_lines(block):
    return [ln for ln in block.splitlines() if ln.startswith("|")]


def parse_rows(block):
    tls = table_lines(block)

    def cells_of(ln):
        return [c.strip() for c in ln.strip().strip("|").split("|")]

    def is_sep(ln):
        return all(re.fullmatch(r":?-{3,}:?", c) for c in cells_of(ln))

    tables = []
    sep_idx = [k for k, ln in enumerate(tls) if is_sep(ln)]
    for j, s in enumerate(sep_idx):
        end = (sep_idx[j + 1] - 1) if (j + 1) < len(sep_idx) else len(tls)
        rows = [cells_of(tls[k]) for k in range(s + 1, end)]
        tables.append(rows)
    return tables


# ---------------------------------------------------------------- row counts / cell counts
counts = {}
for i in range(1, 10):
    tables = parse_rows(sections[i])
    counts[i] = [len(t) for t in tables]
    for ti, t in enumerate(tables):
        ncol = len(t[0]) if t else 0
        for r in t:
            check(len(r) == ncol, f"S{i} table {ti + 1} row has {len(r)} cells != {ncol}")

check(counts[1] == [21], f"S1 rows {counts[1]}")
check(counts[2] == [15], f"S2 rows {counts[2]}")
check(counts[3] == [25], f"S3 rows {counts[3]}")
check(counts[4] == [3, 21, 21, 21], f"S4 rows {counts[4]}")
check(counts[5] == [21, 21], f"S5 rows {counts[5]}")
check(counts[6] == [41], f"S6 rows {counts[6]}")
check(counts[7] == [65], f"S7 rows {counts[7]}")
check(counts[8] and counts[8][0] == 34, f"S8 STROBE rows {counts[8]}")
check(counts[9] == [21], f"S9 rows {counts[9]}")

# strict increasing rank in S7
s7_rows = parse_rows(sections[7])[0]
ranks = [int(r[0]) for r in s7_rows]
check(ranks == list(range(1, 66)), "S7 rank column not 1..65")

# ---------------------------------------------------------------- spot values (table rows)
i1 = {r[0]: r for r in parse_rows(sections[1])[0]}
check(i1["BE"][1] == "37.21" and i1["BE"][2] == "b" and i1["BE"][3] == "44.67", "S1 BE row mismatch")
check(i1["LV"][1] == "0.77" and i1["LV"][3] == "—", "S1 LV row mismatch")
check(i1["IE"][3] == "23.80" and i1["BG"][3] == "76.01", "S1 IE/BG row mismatch")
check(i1["DE"][1] == "—" and i1["DE"][3] == "27.12" and i1["DE"][5] == "no", "S1 DE row mismatch")

i2 = {r[0]: r for r in parse_rows(sections[2])[0]}
check(i2["PL"][3] == "-7.45" and i2["BE"][3] == "+7.46" and i2["ES"][3] == "+6.24", "S2 extremes mismatch")
check(i2["BE"][4] == "b" and i2["ES"][4] == "no", "S2 flag marker mismatch")

i3 = [r for r in parse_rows(sections[3])[0] if r[1] == "CZ"]
check(i3[0][4] == "23.95" and i3[0][5] == "79.15", "S3 CZ 2014 bounds mismatch")
check(i3[1][3] == "48.09" and i3[1][4] == "21.90" and i3[1][5] == "76.36", "S3 CZ 2024 bounds mismatch")
de14 = [r for r in parse_rows(sections[3])[0] if r[0] == "2014" and r[1] == "DE"][0]
check(de14[3] == "undefined" and de14[4] == "0.00" and de14[5] == "100.00", "S3 DE 2014 undefined row mismatch")

s4 = parse_rows(sections[4])
check(s4[0][0][4] == "0.480177", "S4 Panel A main unflagged Wilcoxon p mismatch")
check(s4[0][1][4] == "0.649563", "S4 Panel A sensitivity all-countries Wilcoxon p mismatch")
check("B" == s4[1][1][0] and s4[1][1][7] == "0.0169", "S4 Panel B section B BH q mismatch")
check("T (not reportable)" == s4[2][19][0] and s4[2][19][7] == "—", "S4 Panel C section T marker mismatch")

s5 = parse_rows(sections[5])
s5a = {r[0]: r for r in s5[0]}
check(s5a["K"][2] == "+4.77" and s5a["N"][2] == "+2.89" and s5a["N"][7] == "0.5762", "S5 unified K/N mismatch")
s5b = {r[0]: r for r in s5[1]}
check(s5b["N"][2] == "+3.22" and s5b["E"][7] == "yes" and s5b["J"][7] == "yes" and s5b["P"][7] == "yes", "S5 unflagged/sign-flip mismatch")

s6 = parse_rows(sections[6])[0]
s6d = {(r[0], r[1]): r for r in s6}
check("5,225.96" in s6d[("2024", "B")][5], "S6 2024 B midpoint mismatch")
check("3,472.12" in s6d[("2024", "I")][5], "S6 2024 I midpoint mismatch")
check("4,654.32" in s6d[("2014", "U")][5], "S6 2014 U midpoint mismatch")
check(s6d[("2024", "B")][8] == "93.15" and s6d[("2024", "I")][8] == "81.44", "S6 long-term day share mismatch")

s7d = {r[1]: r for r in s7_rows}
check(s7d["A02"][4] == "56.05" and s7d["H51"][4] == "31.11" and s7d["N78"][4] == "38.55" and s7d["I56"][4] == "36.92", "S7 extremes mismatch")

s9 = parse_rows(sections[9])[0]
s9d = {r[0]: r for r in s9}
check(s9d["A"][1] == "17" and s9d["A"][2] == "+8.21" and s9d["A"][4] == "14" and s9d["A"][5] == "+8.28"
      and s9d["A"][6] == "6.24 to 14.75" and s9d["A"][8] == "0.0098", "S9 A row mismatch")
check(s9d["I"][5] == "-7.88" and s9d["H"][8] == "0.0549" and s9d["H"][10] == "loses q<0.05", "S9 I/H mismatch")
check(s9d["R"][8] == "0.0306" and s9d["R"][10] == "gains q<0.05", "S9 R mismatch")
check(s9d["U"][4] == "10" and s9d["U"][5] == "+9.97" and s9d["U"][9] == "+2.96", "S9 U mismatch")
check(s9d["J"][11] == "yes" and s9d["P"][11] == "yes" and s9d["A"][11] == "no", "S9 sign change mismatch")
check(s9d["T (not reportable)"][4] == "6" and s9d["T (not reportable)"][8] == "—", "S9 T mismatch")

# ---------------------------------------------------------------- STROBE embedded
strobe_rows = parse_rows(sections[8])[0]
status = {}
for r in strobe_rows:
    if len(r) == 5:
        status[r[0]] = r[3]
check(status.get("1a") == "Reported" and status.get("6b") == "N/A" and status.get("22") == "Reported", "S8 STROBE status mismatch")
check(sum(1 for v in status.values() if v == "Reported") == 33, "S8 Reported count != 33")

payload = {
    "checks": checks,
    "failed": len(fails),
    "fails": fails[:40],
    "rows_by_table": {str(k): v for k, v in counts.items()},
    "verdict": "PASS" if not fails else "FAIL",
}
json.dump(payload, io.open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"checks: {checks}, fails: {len(fails)}")
if fails:
    for f in fails[:40]:
        print("FAIL:", f)
    sys.exit(1)
print("rows by table:", counts)
print("VERDICT PASS")
