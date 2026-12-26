# -*- coding: utf-8 -*-
"""Independent number and structure verification for
Manuscript_zh_v5_安全与环境学报.md (round-013 candidate 1, v5 for
安全与环境学报, 2026-12-26). Exit 0 only if no failures."""
import json
import os
import re
import sys
from decimal import Decimal, ROUND_HALF_UP

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
BASE = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线"
S2 = os.path.join(BASE, "阶段2-Eurostat缺勤时长行业")
S3 = os.path.join(BASE, "阶段3-Eurostat缺勤时长行业")
MS = os.path.join(S3, "Manuscript_zh_v5_安全与环境学报.md")

T = open(MS, encoding="utf-8").read()
R = json.load(open(os.path.join(S2, "results_stage2.json"), encoding="utf-8"))
A = json.load(open(os.path.join(S2, "results_v02_addendum.json"), encoding="utf-8"))
FAILS, NCHECK = [], [0]


def need(cond, msg):
    NCHECK[0] += 1
    if not cond:
        FAILS.append(msg)


MINUS = "\u2212"


def num(x, dec=2):
    return f"{x:.{dec}f}".replace("-", MINUS)


def signed(x, dec=2):
    return f"{x:+.{dec}f}".replace("-", MINUS)


def pct(x):
    return num(x * 100.0, 2)


def ci(a):
    if isinstance(a[0], str):
        return f"{a[0]}至{a[1]}"
    return f"{num(a[0])}至{num(a[1])}"


SEC_CN = {
    "A": "A 农林渔", "B": "B 采矿与采石", "C": "C 制造",
    "D": "D 电力、燃气、蒸汽与空调供应", "E": "E 供水、污水、废物管理与修复",
    "F": "F 建筑", "G": "G 批发零售", "H": "H 运输与仓储",
    "I": "I 住宿与餐饮", "J": "J 信息与通信", "K": "K 金融与保险",
    "L": "L 房地产", "M": "M 专业、科学与技术", "N": "N 行政与支持服务",
    "O": "O 公共管理与国防", "P": "P 教育", "Q": "Q 卫生与社会工作",
    "R": "R 文体娱乐", "S": "S 其他服务", "T": "T 住户活动", "U": "U 国际组织",
}
SECTIONS = list("ABCDEFGHIJKLMNOPQRSTU")

# ---------- 1. Table 1 ----------
t1_rows = [
    "| 有数据的国家数 | 31 | 30 |",
    "| 主样本（覆盖率≥0.90）国家数 | 18 | 18 |",
    "| 覆盖率低于0.90的国家数 | 13 | 12 |",
    "| 阈值0.80/0.85/0.95入选国家数 | 23/23/15 | 23/20/16 |",
    "| 可报告NACE一级行业数（n≥10） | 20 | 21 |",
    "| 主样本未指明时长份额中位数（最大值） | 0.00%（9.33%） | 0.00%（7.02%） |",
    "| 国家D_GE4计数中位数 | 59,872 | 57,978 |",
]
for row in t1_rows:
    need(row in T, "表1 行缺失: " + row)

nat = R["national"]
for key, label in [("share21", "2014年主样本"), ("share21_unflagged", "2014年剔除断序列旗标国家")]:
    s = nat["2014"][key]
    row = (f"| {label} | {s['n']} | {pct(s['median'])} | {pct(s['q1'])}至{pct(s['q3'])} | "
           f"{ci([pct(x) for x in s['ci95']])} | — | — |")
    need(row in T, "表1 PanelB 2014 行缺失: " + row)
s = nat["2024"]["share21"]
row = (f"| 2024年主样本 | {s['n']} | {pct(s['median'])} | {pct(s['q1'])}至{pct(s['q3'])} | "
       f"{ci([pct(x) for x in s['ci95']])} | — | — |")
need(row in T, "表1 PanelB 2024 行缺失")
nc = R["national_change"]
for key, label in [("all", "全部共同国家变化/百分点"), ("unflagged", "剔除旗标国家变化/百分点"),
                   ("total_denom", "TOTAL分母变化/百分点")]:
    s = nc[key]
    row = (f"| {label} | {s['n']} | {signed(s['median'])} | {num(s['q1'])}至{num(s['q3'])} | "
           f"{ci(s['ci95'])} | {s['n_above']}/{s['n_below']} | {s['wilcoxon']['p_two_sided']:.4f} |")
    need(row in T, "表1 PanelB 变化行缺失: " + row)

# ---------- 2. Table 2 rows ----------
for code in SECTIONS:
    rr = A["rest_contrast"]["2024"][code]
    sh = R["sections"][code]["2024"]["share21"]
    need(sh["n"] == rr["n"], f"2024 {code} n mismatch")
    rest = rr["rest"]
    row = (f"| {SEC_CN[code]} | {sh['n']} | {pct(sh['median'])}（{pct(sh['q1'])}至{pct(sh['q3'])}） | "
           f"{signed(rest['median'])}（{ci(rest['ci95'])}） | {rest['n_above']}/{rest['n_below']} | "
           f"{rest['q_wilcoxon_bh']:.4f} |")
    need(row in T, f"表2 行缺失 2024 {code}: {row}")

# ---------- 3. Key numbers in text ----------
must = [
    "40.36", "47.61", "33.11至46.85", "36.95至53.11", "33.32至46.80", "37.89至51.98",
    "39.97", "40.05", "47.42", "40.36%（n=16）", "46.99%（n=17）",
    "+1.34", "−2.57至2.81", "−2.43至3.33", "0.6496", "−7.45", "+7.46",
    "+0.50", "−2.80至1.58", "0.4802", "+1.35", "−1.67至3.47", "0.5701",
    "59.30", "54.73", "54.16", "52.91", "50.51", "38.53", "42.43", "42.50", "43.66", "44.65",
    "3.39", "3.03", "+11.18", "5.93至27.15", "+7.32", "+6.85", "+6.21", "+6.13",
    "−7.14", "−11.01至−4.30", "−4.40", "−2.93", "0.9961", "0.16",
    "51.80", "51.73", "48.81", "33.86", "35.53", "37.35",
    "0.8361", "0.6180",
    "K +4.77", "0.54至11.56", "0.2805", "N +2.89", "0.42至6.37", "0.0303", "0.5762",
    "44.33%", "48.25%", "0.9805", "0.9412", "0.9925", "0.9883", "0.9895", "0.9753",
    "55.20%", "54.46%", "23.95%", "53.45%",
    # v4 additions: P1-1 increment, P1-2 official Chinese sources, P2 items
    "相较Eurostat的hsw_n2_04原始表与Statistics Explained欧盟概览",
    "同国同年行业外对照以及未指明残差和断序列旗标的显式处理",
    "据人力资源和社会保障部2024年度统计公报", "30398万人[18]", "《工伤保险条例》为依据[19]",
    "本地操作示例，不等同于ESAW的21天阈值",
    "40.3588%", "2014年两极端值分居中位两侧",
    "2026-12-26版补充表S4", "2026-12-26版补充表S5",
    "A +8.21，95% CI 5.15至14.76", "B +7.96，4.21至15.49",
    "F +5.52，3.64至7.40", "H +3.70，0.12至5.56",
]
for m in must:
    need(m in T, "关键数字缺失: " + m)

# abstract numbers must appear in main body
m = re.search(r"## 摘要\n\n(.+?)\n\n\*\*关键词", T, re.S)
need(bool(m), "缺中文摘要")
abstract = m.group(1) if m else ""
ref_pos = T.find("## 参考文献")
body = T[:ref_pos]
nums = re.findall(r"\d+(?:\.\d+)?", abstract)
missing = sorted(set(x for x in nums if x not in body))
need(not missing, "摘要数字在正文缺失: " + ",".join(missing))

# ---------- 4. Structure ----------
title = [ln for ln in T.splitlines() if ln.startswith("# ")][0][2:].strip()
need(len(title) <= 25, f"题名长度 {len(title)} > 25")
need(title == "欧洲21个行业职业事故长期缺勤构成与差异", "题名不符")
for marker in ["## 1 引言", "## 2 数据与方法", "## 3 结果", "## 4 讨论", "## 5 结论", "## 声明",
               "## 参考文献", "## 表", "## 图注", "## 补充材料"]:
    need(marker in T, "缺章节: " + marker)

def word_like(s):
    return len(re.findall(r"[\u4e00-\u9fff]", s)) + len(re.findall(r"[A-Za-z0-9]+(?:[.\-%][A-Za-z0-9]+)*", s))

ab_wl = word_like(abstract)
need(ab_wl <= 300, f"中文摘要 word-like {ab_wl} > 300")
need(len(re.sub(r"\s", "", abstract)) <= 500, "中文摘要非空白字符异常")
for tag in ["【目的】", "【方法】", "【结果】", "【结论】"]:
    need(tag in abstract, "摘要缺四要素标记: " + tag)

mk = re.search(r"\*\*关键词：\*\* (.+)", T)
kws = mk.group(1).split("，") if mk else []
need(5 <= len(kws) <= 8, f"关键词数 {len(kws)}")
need(kws and kws[0] == "安全工程", "首关键词须为安全工程")
me = re.search(r"## Abstract\n\n(.+?)\n\n\*\*Keywords", T, re.S)
en_words = len(me.group(1).split()) if me else 0
need(en_words >= 300, f"英文摘要词数 {en_words} < 300")
need("**Keywords:** Safety engineering" in T, "英文首关键词须为 Safety engineering")

need("### 表1 " in T and "### 表2 " in T, "缺主表1或表2")
need("### 表3 " not in T, "不应有表3")
for i in range(1, 4):
    need(f"**图{i}**" in T, f"缺图注 图{i}")
need("**图4**" not in T, "不应有图4")

# ---------- 5. References, citations, self-citations ----------
refs_block = T[ref_pos:]
ref_nums = re.findall(r"^\[(\d+)\]", refs_block, re.M)
need(len(ref_nums) == 19, f"参考文献条数 {len(ref_nums)} != 19")
need([int(x) for x in ref_nums] == list(range(1, 20)), "参考文献编号非 1-19 顺序")
seen, next_exp, order_ok = set(), 1, True
for mm in re.finditer(r"\[([0-9,\-–]+)\]", body):
    content = mm.group(1)
    for part in content.split(","):
        part = part.strip()
        if not part:
            continue
        if "-" in part or "–" in part:
            ab = re.split(r"[-–]", part)
            if len(ab) != 2 or not all(x.isdigit() for x in ab):
                continue
            rng = range(int(ab[0]), int(ab[1]) + 1)
        else:
            if not part.isdigit():
                continue
            rng = [int(part)]
        for n in rng:
            if n not in seen:
                if n != next_exp:
                    order_ok = False
                    FAILS.append(f"首次引用顺序异常: 期望 {next_exp} 实得 {n}")
                seen.add(n)
                next_exp = max(next_exp, n) + 1
need(order_ok, "正文引用编号首次出现顺序不严格递增")
need(set(range(1, 20)) == seen, "有文献未被正文引用: " + str(sorted(set(range(1, 20)) - seen)))

need(refs_block.count("Journal of Safety and Environment") == 3, "本刊自引英文刊名应出现 3 次")
need(refs_block.count("安全与环境学报") == 3, "本刊自引中文刊名应出现 3 次")
for token in ["李显", "王云刚", "李鑫", "LI Xian", "WANG Yungang", "LI Xin"]:
    need(token in refs_block, "本刊自引作者缺失: " + token)
need("https://www.mohrss.gov.cn/SYrlzyhshbzb/zwgk/szrs/tjgb/202506/t20250616_543689.html" in refs_block,
     "参考文献[18]官方统计公报链接缺失")
need("https://www.gov.cn/flfg/2010-12/24/content_1772226.htm" in refs_block,
     "参考文献[19]工伤保险条例官网链接缺失")
need("2024年度人力资源和社会保障事业发展统计公报" in refs_block, "参考文献[18]题名缺失")
need("工伤保险条例（2010年修订）" in refs_block, "参考文献[19]题名缺失")

# ---------- 6. Independent recomputation of headline statistics ----------
need(pct(R["national"]["2014"]["share21"]["median"]) == "40.36", "2014 national median")
need(pct(R["national"]["2024"]["share21"]["median"]) == "47.61", "2024 national median")
need(nc["all"]["n"] == 15 and num(nc["all"]["median"]) == "1.34", "paired change")
need(nc["unflagged"]["n"] == 12 and num(nc["unflagged"]["median"]) == "0.50", "unflagged change")
pos = neg = zer = 0
for c in SECTIONS:
    r = A["rest_contrast"]["2024"][c]["rest"]
    if r["ci95"][0] > 0:
        pos += 1
    elif r["ci95"][1] < 0:
        neg += 1
    else:
        zer += 1
need((pos, neg, zer) == (8, 3, 10), f"2024 rest CI counts {(pos, neg, zer)}")
q05 = [c for c in SECTIONS if A["rest_contrast"]["2024"][c]["rest"]["q_wilcoxon_bh"] < 0.05]
need(len(q05) == 8, f"2024 BH q<0.05 count {len(q05)}")
need(q05 == ["B", "F", "G", "H", "I", "L", "Q", "R"], f"2024 BH q<0.05 sectors {q05}")
p14 = n14 = 0
for c in [x for x in SECTIONS if x != "T"]:
    r = A["rest_contrast"]["2014"][c]["rest"]
    if r["ci95"][0] > 0:
        p14 += 1
    elif r["ci95"][1] < 0:
        n14 += 1
need((p14, n14) == (4, 4), f"2014 rest CI counts {(p14, n14)}")
q14 = [c for c in [x for x in SECTIONS if x != "T"] if A["rest_contrast"]["2014"][c]["rest"]["q_wilcoxon_bh"] < 0.05]
need(len(q14) == 7, f"2014 BH q<0.05 count {len(q14)}")
need(abs(A["rest_contrast"]["2024"]["_summary"]["spearman_old_vs_rest_median"] - 0.9961) < 1e-6, "spearman 2024")
need(abs(A["rest_contrast"]["2014"]["_summary"]["spearman_old_vs_rest_median"] - 0.9850) < 1e-6, "spearman 2014")
sh24 = {c: R["sections"][c]["2024"]["share21"]["median"] for c in SECTIONS}
order24 = sorted(SECTIONS, key=lambda c: sh24[c], reverse=True)
need(order24[:5] == ["B", "A", "L", "R", "F"], f"2024 top5 {order24[:5]}")
need(order24[-5:][::-1] == ["I", "Q", "U", "G", "C"], f"2024 bottom5 {order24[-5:]}")
sh14 = {c: R["sections"][c]["2014"]["share21"]["median"] for c in SECTIONS if c != "T"}
order14 = sorted(sh14, key=lambda c: sh14[c], reverse=True)
need(order14[:5] == ["B", "A", "U", "H", "R"], f"2014 top5 {order14[:5]}")
need(order14[-5:][::-1] == ["I", "D", "G", "Q", "E"], f"2014 bottom5 {order14[-5:][::-1]}")

# two-year positive CI intersection
pos24 = set(c for c in SECTIONS if A["rest_contrast"]["2024"][c]["rest"]["ci95"][0] > 0)
pos14 = set(c for c in SECTIONS if c != "T" and A["rest_contrast"]["2014"][c]["rest"]["ci95"][0] > 0)
need(pos24 & pos14 == {"A", "B", "F", "H"}, "two-year CI intersection")

# effect size summary
def med_abs(year, codes):
    vals = sorted(abs(Decimal(str(A["rest_contrast"][year][c]["rest"]["median"]))) for c in codes)
    n = len(vals)
    m = vals[n // 2] if n % 2 else (vals[n // 2 - 1] + vals[n // 2]) / Decimal(2)
    return m.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

need(str(med_abs("2024", SECTIONS)) == "3.39", "median abs 2024")
need(str(med_abs("2014", [c for c in SECTIONS if c != "T"])) == "3.03", "median abs 2014")

# ---------- 6b. v4 specific: P1-1 / P1-2 placement and 2014 contrast CIs ----------
intro_block = T[T.find("## 1 引言"):T.find("## 2 数据与方法")]
need("相较Eurostat的hsw_n2_04原始表与Statistics Explained欧盟概览" in intro_block,
     "P1-1 增量说明须在引言")
disc_block = T[T.find("## 4 讨论"):T.find("## 5 结论")]
need("据人力资源和社会保障部2024年度统计公报" in disc_block, "P1-2 统计公报须在讨论")
need("《工伤保险条例》为依据[19]" in disc_block, "P1-2 工伤保险条例引用须在讨论")
need("本地操作示例，不等同于ESAW的21天阈值" in disc_block, "P2-2 6个月界分限定须在讨论")
for code in ["A", "B", "F", "H"]:
    r14 = A["rest_contrast"]["2014"][code]["rest"]
    # A carries an explicit 95% CI label; B, F, H follow in the same parenthetical
    seg = f"{code} {signed(r14['median'])}，95% CI {ci(r14['ci95'])}" if code == "A" else f"{code} {signed(r14['median'])}，{ci(r14['ci95'])}"
    need(seg in T, f"2014 {code} 对照点估计与CI缺失: {seg}")
need("40.3588" in T, "P2-1 复算中位缺失")
need("2014年两极端值分居中位两侧" in T, "P2-1 中位注释缺失")
need("2026-12-26版补充表S4" in T and "2026-12-26版补充表S5" in T, "P2-4 版本定位缺失")
need(len(re.findall(r"[\u4e00-\u9fff]", T)) + len(re.findall(r"[A-Za-z0-9]+(?:[.\-%][A-Za-z0-9]+)*", T)) <= 8000,
     "全文 word-like 超过 8000")

# ---------- 7. Writing hygiene ----------
need(T.count("；") == 0, "存在分号")
need(T.count("——") == 0, "存在破折号")
need(T.count("……") == 0, "存在省略号")
need(T.count("“") == 0, "存在中文引号")
for bad in ["TODO", "FIXME", "待补", "待确认", "???", "占位"]:
    need(bad not in T, "未完成标记: " + bad)
for w in ["赋能", "抓手", "闭环", "范式", "深度融合", "值得注意的是", "综上所述", "具有重要意义",
          "提供了新思路", "广阔的应用前景"]:
    need(w not in T, "AI 腔词: " + w)

print("checks:", NCHECK[0], "failures:", len(FAILS))
for f in FAILS:
    print("FAIL:", f)
sys.exit(0 if not FAILS else 1)

