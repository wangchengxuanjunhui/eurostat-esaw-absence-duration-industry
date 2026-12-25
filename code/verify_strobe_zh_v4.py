# -*- coding: utf-8 -*-
"""独立校验 STROBE 中文清单 v4（对照 Manuscript_zh_v4_安全与环境学报.md）：
行号、锚点、子项状态计数、声明与表图与文献计数逐项断言。只读，不改稿件与清单。
"""
import hashlib
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
D3 = BASE / "论文流水线" / "阶段3-Eurostat缺勤时长行业"
SRC = BASE / "_src" / "round013_absence_industry" / "stage3"
MS = D3 / "Manuscript_zh_v4_安全与环境学报.md"
ST = D3 / "STROBE_checklist_zh_v4.md"

raw = MS.read_bytes()
T = raw.decode("utf-8")
Ls = T.splitlines()
CS = ST.read_text(encoding="utf-8")
checks = []


def ck(cond, msg):
    checks.append({"check": msg, "pass": bool(cond)})
    if not cond:
        print("FAIL:", msg)


# manuscript identity
ck(len(Ls) == 237, f"manuscript lines 237 ({len(Ls)})")
ck(len(T) == 20076, f"manuscript raw chars 20076 ({len(T)})")
ck(len(T.replace("\r\n", "\n")) == 19839, f"manuscript lf chars 19839 ({len(T.replace(chr(13) + chr(10), chr(10)))})")
ck(len("".join(T.split())) == 18102, f"manuscript non-whitespace 18102 ({len(''.join(T.split()))})")
ck(len(raw) == 33192, f"manuscript bytes 33192 ({len(raw)})")
ck(hashlib.sha256(T.replace("\r\n", "\n").encode("utf-8")).hexdigest() == "610a2bafa1ad21e39daecf6b04f3c6c125dde31a4c4cd23abbbee77892188802", "manuscript normalized sha256")

# line anchors
anchors = {
    3: "# 欧洲21个行业职业事故长期缺勤构成与差异",
    9: "**通信作者：**",
    13: "中图分类号：** X928",
    15: "## 摘要",
    17: "【目的】",
    19: "**关键词：** 安全工程",
    21: "## Abstract",
    23: "**Purpose:**",
    25: "**Keywords:** Safety engineering",
    27: "## 1 引言",
    29: "职业伤害构成",
    31: "Marić等比较波斯尼亚",
    33: "Molinero-Ruiz等系统评估",
    35: "Salminen等对致死与非致死",
    37: "描述性生态学分析",
    39: "## 2 数据与方法",
    41: "### 2.1 数据来源与指标",
    43: "hsw_n2_04",
    45: "$$",
    47: "$$",
    49: "覆盖率cov＝sum7/D_GE4",
    51: "### 2.2 样本构建与定义",
    53: "国年有效指",
    55: "### 2.3 统计分析与报告",
    57: "Python 3.14.7",
    59: "### 2.4 偏倚与缺失",
    61: "潜在偏倚包括",
    63: "## 3 结果",
    65: "### 3.1 样本与报告完整性",
    67: "表1汇总样本流",
    69: "### 3.2 国家层面份额与配对变化",
    71: "2014年（n=18）share21",
    73: "### 3.3 行业构成与行业外对照",
    75: "表2与图2给出",
    77: "### 3.4 2014年格局与两年比较",
    79: "2014年（完整数据见",
    81: "### 3.5 行业层变化与敏感性",
    83: "补充表S5给出",
    85: "## 4 讨论",
    87: "本研究基于Eurostat ESAW数据",
    89: "行业梯度是主要描述性发现",
    91: "本研究扩展了职业伤害后缺勤时长的少量文献",
    93: "报告完整性是测量结果的一部分",
    95: "时间比较不支持趋势主张",
    97: "缺勤时长构成补充了",
    99: "本研究存在局限",
    101: "## 5 结论",
    103: "2014年31个",
    105: "## 声明",
    107: "**伦理声明：**",
    109: "**数据与代码可用性：**",
    111: "**利益冲突声明与基金项目：**",
    113: "**作者贡献：**",
    115: "**AI使用声明：**",
    117: "**报告规范：**",
    119: "## 参考文献",
    121: "[1] TAKALA",
    147: "[14] 李显",
    150: "[15] 王云刚",
    153: "[16] 李鑫",
    156: "[17] VON ELM",
    158: "[18] 中华人民共和国人力资源和社会保障部",
    160: "[19] 中华人民共和国国务院",
    162: "## 表",
    164: "### 表1",
    187: "注：share21＝四个长期时段",
    189: "### 表2",
    215: "注：n为国家TOTAL覆盖率",
    217: "## 图注",
    219: "**图1**",
    221: "**Figure 1**",
    227: "**图3**",
    229: "**Figure 3**",
    231: "## 补充材料",
    237: "补充图S1与S2",
}
for ln, sub in anchors.items():
    ck(sub in Ls[ln - 1], f"anchor L{ln} contains {sub!r}")

# references count & self-citations
refs = [i + 1 for i, l in enumerate(Ls) if re.match(r"^\[\d+\]", l)]
ck(len(refs) == 19 and refs[0] == 121 and refs[-1] == 160, f"references 19 lines 121-160 ({len(refs)})")
selfcite = [i for i in refs if "安全与环境学报" in Ls[i - 1]]
ck(selfcite == [147, 150, 153], f"self-citations at refs 14-16 lines {selfcite}")
ck("Journal of Safety and Environment" in T, "self-citation English journal name present")
ck("mohrss.gov.cn" in T and "www.gov.cn" in T, "new official refs [18][19] urls present")

# abstract stats
zh = Ls[16]
en = Ls[22]
zh_wordlike = len(re.findall(r"[\u4e00-\u9fff]", zh)) + len(re.findall(r"[A-Za-z0-9]+(?:[.\-%][A-Za-z0-9]+)*", zh))
ck(len(re.sub(r"\s", "", zh)) == 398, f"zh abstract nonspace 398 ({len(re.sub(r'\\s', '', zh))})")
ck(len(re.findall(r"[\u4e00-\u9fff]", zh)) == 236, f"zh abstract han 236 ({len(re.findall(r'[\\u4e00-\\u9fff]', zh))})")
ck(zh_wordlike == 266, f"zh abstract wordlike 266 ({zh_wordlike})")
ck("word-like 266" in CS and "299" in CS, "checklist states wordlike 266 and section 299")
ck(len(en.split()) == 313, f"en abstract words 313 ({len(en.split())})")
ck(Ls[18].count("，") == 5 and Ls[24].count(";") == 5, "6 keywords each")

# tables & figures count
ck(sum(1 for l in Ls if l.startswith("### 表")) == 2, "2 main table headings")
ck(sum(1 for l in Ls if l.startswith("**图")) == 3 and sum(1 for l in Ls if l.startswith("**Figure")) == 3, "3 main captions cn+en")
ck(len([l for l in Ls if l.startswith("- 补充表S")]) == 4, "4 supplementary table list items")
ck(len([l for l in Ls if l.startswith("- 补充图S")]) == 1, "1 supplementary figure list item")
ck("X928" in T and "文献标志码" in T, "CLC X928")
ck("### 表1" in Ls[163] and "### 表2" in Ls[188], "table 1 & 2 heading lines")

# checklist rows
rows = []
for ln in CS.splitlines():
    if ln.startswith("| ") and not ln.startswith("| # ") and not ln.startswith("|---"):
        cells = [c.strip() for c in ln.strip().strip("|").split("|")]
        if len(cells) == 5 and re.match(r"^[0-9]+[a-e]?$", cells[0]):
            rows.append(cells)
ids = [r[0] for r in rows]
expected_ids = ["1a", "1b", "2", "3", "4", "5", "6a", "6b", "7", "8", "9", "10", "11",
                "12a", "12b", "12c", "12d", "12e", "13a", "13b", "13c", "14a", "14b", "14c",
                "15", "16a", "16b", "16c", "17", "18", "19", "20", "21", "22"]
ck(ids == expected_ids, f"checklist 34 subitems in order ({len(ids)})")
status = {r[0]: r[3] for r in rows}
rep = [k for k, v in status.items() if v == "Reported"]
na = [k for k, v in status.items() if v == "N/A"]
pa = [k for k, v in status.items() if v == "Partial"]
pe = [k for k, v in status.items() if v == "Pending"]
ck(len(rep) == 33, f"Reported 33 ({len(rep)})")
ck(na == ["6b"], f"N/A only 6b ({na})")
ck(pa == [] and pe == [], "no Partial or Pending")
ck("Reported 33" in CS and "33/33 = 100%" in CS and "33/34 = 97.1%" in CS, "summary counts text")
ck(all(r[4].strip() for r in rows), "all rows have explanation")
ck("## 与中文投稿稿 v3 清单的口径差异" in CS and "## 待办与未改项" in CS, "checklist extra sections")
ck("待作者" not in CS and "占位" not in CS, "no author-placeholder wording in checklist")
ck("；" not in CS and "——" not in CS and "“" not in CS and "”" not in CS, "no semicolons, double dashes or curly quotes in checklist")

# all L references in checklist within 1..237
refs_in = [int(x) for x in re.findall(r"L(\d+)", CS)]
ck(len(refs_in) > 100, f"line refs count {len(refs_in)}")
ck(min(refs_in) >= 1 and max(refs_in) <= 237, "all line refs in range")

# updated ranges present and stale v3 ranges absent
for s in ["表1 L164–187", "表2 L189–215", "图注 L219–229", "L121–160", "表1 Panel A L164–174", "313 词", "19 条", "L158", "L160", "33,192"]:
    ck(s in CS, f"checklist contains updated ref {s!r}")
row_text = "\n".join("|".join(r) for r in rows)
for s in ["L160–183", "L185–211", "L215–225", "L227–233", "L160–170"]:
    ck(s not in row_text, f"checklist rows have no stale v3 ref {s!r}")

# key numbers in manuscript
keynums = ["40.36%", "47.61%", "+1.34", "+0.50", "0.6496", "0.4802", "59.30%", "54.73%",
           "38.53%", "42.43%", "54.16%", "42.50%", "50.51", "43.66", "52.91", "44.65", "3.39", "3.03",
           "0.9961", "0.9850", "0.8361", "0.6180", "0.5762",
           "5,165", "59,872", "57,978",
           "9.33%", "7.02%", "6.21%", "0.84%", "55.20%", "54.46%", "100%",
           "80.36", "0.9895", "0.9753", "0.9925", "0.9883", "0.9805", "0.9412",
           "0.77%", "78.72%", "23.80%", "76.01%", "1,564",
           "8.21", "5.15", "14.76", "7.96", "4.21", "15.49", "5.52", "3.64", "7.40", "3.70", "5.56",
           "30398", "40.3588%"]
for k in keynums:
    ck(k in T, f"manuscript contains {k}")

# manifest of supplement mentioned in checklist
ck("补充材料/`" in CS and "verify_supplementary_zh_v1.py" in CS, "checklist mentions supplementary dir and verifier")
ck("verify_strobe_zh_v4.py" in CS, "checklist mentions v4 verifier")
ck("Manuscript_zh_v4_安全与环境学报.md" in CS, "checklist references v4 manuscript")

total = len(checks)
failed = sum(1 for c in checks if not c["pass"])
result = {"total": total, "failed": failed, "fails": [c for c in checks if not c["pass"]]}
(SRC / "verify_strobe_zh_v4.json").write_text(json.dumps(result, ensure_ascii=False, indent=1), encoding="utf-8")
(D3 / "verify_strobe_zh_v4.json").write_text(json.dumps(result, ensure_ascii=False, indent=1), encoding="utf-8")
(D3 / "verify_strobe_zh_v4_out.txt").write_text(f"PASS {total - failed}/{total} failed {failed}\n", encoding="utf-8")
print(f"PASS {total - failed}/{total} failed {failed}")
sys.exit(0 if failed == 0 else 1)
