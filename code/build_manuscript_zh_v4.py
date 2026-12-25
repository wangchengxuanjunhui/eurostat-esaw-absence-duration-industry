# -*- coding: utf-8 -*-
"""Build Manuscript_zh_v4_安全与环境学报.md from v3 by exact unique replacements.

Round-013 candidate 1 (Eurostat ESAW absence duration x industry, hsw_n2_04),
2026-12-26. Addresses Gate B zh v3 P1-1 / P1-2 plus P2 wording improvements,
and trims redundant wording so the full text stays within the journal's
8,000 word-like limit (all removed values remain in Tables or supplementary S4).
Each replacement must hit exactly once; the script asserts the result.
"""
import hashlib
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

BASE = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-Eurostat缺勤时长行业"
SRC = os.path.join(BASE, "Manuscript_zh_v3_安全与环境学报.md")
DST = os.path.join(BASE, "Manuscript_zh_v4_安全与环境学报.md")
CHECK = os.path.join(os.path.dirname(os.path.abspath(__file__)), "build_manuscript_zh_v4_check.json")

T = open(SRC, encoding="utf-8").read()
orig = T

REPL = []


def rep(old, new, tag):
    REPL.append((old, new, tag))


# 1. version header
rep("> 中文投稿稿 v3（《安全与环境学报》）",
    "> 中文投稿稿 v4（《安全与环境学报》）", "header")

# 2. P1-1: increment relative to Eurostat published products (Introduction)
rep("并作覆盖率阈值、分母、未指明残差、断序列旗标与极端国家敏感性分析。研究为描述性生态学分析",
    "并作覆盖率阈值、分母、未指明残差、断序列旗标与极端国家敏感性分析。"
    "相较Eurostat的hsw_n2_04原始表与Statistics Explained欧盟概览，本文增加统一覆盖率规则、"
    "同国同年行业外对照以及未指明残差和断序列旗标的显式处理。研究为描述性生态学分析",
    "P1-1 intro increment")

# 3. P1-2: official Chinese statistical bulletin and regulation citations
rep("报告完整性指标应伴随缺勤时长构成的使用。这些统计要素与中国职业伤害统计相通。中国工伤统计以《工伤保险条例》为依据，工伤认定",
    "报告完整性指标应伴随缺勤时长构成的使用。据人力资源和社会保障部2024年度统计公报，"
    "年末全国参加工伤保险人数30398万人[18]。"
    "中国工伤统计以《工伤保险条例》为依据[19]，工伤认定",
    "P1-2 China official sources")

# 4. P2-2: 6-month boundary is a local example, not a transplant of the ESAW 21-day threshold
rep("以6个月为界分为长期与短期，计算各门类长期占比",
    "以6个月为界分为长期与短期（本地操作示例，不等同于ESAW的21天阈值），计算各门类长期占比",
    "P2-2 six-month qualifier")

# 5. P2-1: 2014 median unchanged after removing the two extreme values (Table 1 note)
rep("2024年主样本不含拉脱维亚、剔除保加利亚后46.99%（n=17）。",
    "2024年主样本不含拉脱维亚、剔除保加利亚后46.99%（n=17）。"
    "2014年两极端值分居中位两侧，剔除后16国中位40.3588%，取两位小数仍为40.36%。",
    "P2-1 median footnote")

# 6. P2-3 + P2-4: 2014 positive contrast point estimates and CI, version locator for S4
rep("2014年（完整数据见补充表S4与表2注）20个行业可报告，T（n=8）仅脚注报告。share21中位最高为B 51.80%、A 51.73%、U 48.81%、H 48.02%与R 45.90%，最低为I 33.86%、D 35.53%、G 37.35%、Q 39.04%与E 40.00%。行业外对照最大正值为A +8.21、B +7.96与F +5.52，最大负值为I −7.06、C −3.91与G −3.75。CI不含0正值4个（A、B、F与H），负值4个（C、G、I与N）",
    "2014年（完整数据见2026-12-26版补充表S4与表2注）20个行业可报告，T（n=8）仅脚注报告。"
    "share21中位最高为B 51.80%、A 51.73%与U 48.81%，最低为I 33.86%、D 35.53%与G 37.35%。"
    "行业外对照最大正值为A +8.21、B +7.96与F +5.52，最大负值为I −7.06、C −3.91与G −3.75。"
    "CI不含0正值4个（A +8.21，95% CI 5.15至14.76，B +7.96，4.21至15.49，F +5.52，3.64至7.40，H +3.70，0.12至5.56），负值4个（C、G、I与N）",
    "P2-3 2014 CI values and P2-4 locator")

# 7. P2-4 locator for S5
rep("补充表S5给出统一规则下行业层探索性配对变化。",
    "2026-12-26版补充表S5给出统一规则下行业层探索性配对变化。",
    "P2-4 S5 locator")

# 8. condense 3.3 prose to offset the added words (full values remain in Table 2)
rep("share21中位最高为B采矿与采石59.30%（n=17）、A农林渔54.73%（n=18）、L房地产54.16%（n=16）、R文体娱乐52.91%（n=17）与F建筑50.51%（n=18），最低为I住宿餐饮38.53%（n=18）、Q卫生与社会工作42.43%（n=18）、U国际组织42.50%（n=11，D_GE4中位4.0，11国中9国低于20与7国低于10）、G批发零售43.66%（n=18）与C制造44.65%（n=18）。行业外对照中位绝对值中位2024年3.39个百分点，2014年3.03个百分点。2024年正值最大为B +11.18（95% CI 5.93至27.15，14正3负）、T +7.32（n=12）、A +6.85（CI 3.03至10.92，14正4负）、L +6.21（CI 3.12至8.07，15正1负）与F +6.13（CI 3.96至8.20，18正0负）。负向中位最大为I −7.14（CI −11.01至−4.30）、G −4.40（CI −5.34至−1.81）与Q −2.93（CI −6.47至−1.06），其余见表2。",
    "share21中位最高为B采矿与采石59.30%、A农林渔54.73%与L房地产54.16%，最低为I住宿餐饮38.53%、Q卫生与社会工作42.43%与U国际组织42.50%（n=11，D_GE4中位4.0，11国中9国低于20与7国低于10），其余行业见表2。行业外对照中位绝对值的中位2024年3.39个百分点，2014年3.03个百分点。2024年正值最大为B +11.18（95% CI 5.93至27.15，14正3负）、T +7.32（n=12）、A +6.85（CI 3.03至10.92）与F +6.13（CI 3.96至8.20，18正0负）。负向中位最大为I −7.14（CI −11.01至−4.30）、G −4.40与Q −2.93。",
    "condense 3.3 prose")

# 9. trim discussion sentences
rep("2026年，李鑫等发现不同伤害类型的机械伤害事故致因机制差异明显[16]，本文不含伤害类型变量，不能分离该机制。",
    "2026年，李鑫等发现机械伤害事故的致因机制差异明显[16]，本文不含伤害类型变量。",
    "trim discussion 李鑫 sentence")
rep("住宿餐饮、批发零售、制造与卫生社会工作的份额更低，其短期缺勤占比较大。",
    "住宿餐饮、批发零售、制造与卫生社会工作的份额更低。",
    "trim discussion short-absence clause")

# 10. English abstract trim (keep >=300 words) and align conclusion bottom sectors
rep("and cross-country evidence on how long absences are distributed across economic sectors is limited.",
    "and cross-country evidence on how absences are distributed across sectors is limited.",
    "EN purpose trim")
rep("The long-term absence share (share21) was defined as the sum of the four absence bands of 21 days or more divided by the sum of all seven recorded absence bands.",
    "The long-term absence share (share21) was the four absence bands of 21 days or more divided by the sum of all seven bands.",
    "EN methods trim")
rep("with the conventional contrast against the national share reported alongside.",
    "with the conventional national-share contrast reported alongside.",
    "EN contrast trim")
rep("The highest median values were mining (59.30%), agriculture (54.73%), real estate (54.16%), arts and recreation (52.91%) and construction (50.51%), and the lowest were accommodation and food service (38.53%), health and social work (42.43%), international organisations (42.50%, n = 11), wholesale and retail trade (43.66%) and manufacturing (44.65%).",
    "The highest median values were mining (59.30%), agriculture (54.73%) and real estate (54.16%), and the lowest were accommodation and food service (38.53%), health and social work (42.43%) and international organisations (42.50%, n = 11).",
    "EN results trim")
rep("and lower in accommodation and food service, wholesale and retail trade and health and social work,",
    "and lower in accommodation and food service, health and social work and international organisations,",
    "EN conclusion align")

# 11. trims to keep the word-like total <= 8000
rep("2014年，Emegwa等在瑞典一个县级登记中报告两周以上病假与跌倒伤害及部分就业群体相关[5]。",
    "2014年，Emegwa等在瑞典县级登记中报告两周以上病假与跌倒伤害相关[5]。",
    "trim ref5 sentence")
rep("国内事故统计已按行业类别、事故类型与严重程度多要素刻画事故构成：",
    "国内事故统计多按行业类别、事故类型与严重程度刻画事故构成：",
    "trim sector literature sentence")
rep("行业横断面中国年-行业行入选需国年属主样本、行业sum7大于0且行业覆盖率不低于0.90，可报告行业指至少10国入选。",
    "行业横断面入选需国年属主样本、行业sum7大于0且行业覆盖率不低于0.90，可报告行业指至少10国入选。",
    "trim cross-section eligibility")
rep("其中BE、FR与NL属2014年国家主样本，2024年无旗标",
    "其中BE、FR与NL属2014年主样本，2024年无旗标",
    "trim break flag phrase")
rep("分析计划（2026-12-25，未公开注册）界定主要结局为国家share21（2014与2024年）、15个共同国家配对变化、2024年行业share21中位数与行业外对照及2014年20个可报告行业横断面。",
    "分析计划（2026-12-25，未公开注册）界定主要结局为国家share21（2014与2024年）、15国配对变化、2024年行业share21与行业外对照及2014年20个可报告行业横断面。",
    "trim analysis plan sentence")
rep("表1汇总样本流与报告完整性。2014年31国中18国进入国家主样本（13国低于0.90），2024年30国中18国进入（12国低于0.90），两年共同主样本15国。",
    "表1汇总样本流与报告完整性。2014年31国中18国、2024年30国中18国进入国家主样本，两年共同15国。",
    "trim 3.1 restatement")
rep("相对不要求国家TOTAL覆盖率的旧规则，统一规则剔除五国后E、J与P的中位变化变号（+0.08至−0.53、+0.39至−2.87、+0.33至−0.48）。",
    "相对不要求国家TOTAL覆盖率的旧规则，统一规则剔除五国后E、J与P的中位变化变号。",
    "trim old-rule parenthetical")
rep("补充表S4汇总敏感性分析：0.80、0.85、0.90与0.95阈值下国家share21中位2014年为44.33%、44.33%、40.36%与40.75%，2024年为47.64%、47.61%、47.61%与48.25%，可报告行业数20至21，行业外对照排序与0.90主分析的Spearman相关在0.80至0.90时为1.0000，0.95时为0.9805（2014年）与0.9412（2024年）。TOTAL分母下排序相关0.9925与0.9883，极端国家敏感性相关0.9895与0.9753。10%、20%与25%未指明阈值不改变样本。EU27_2020汇总与两位NACE探索性分析见补充表S4。",
    "补充表S4汇总敏感性分析：0.80至0.95阈值下国家share21中位2014年为40.36%至44.33%，2024年为47.61%至48.25%，行业外对照排序相关在0.80至0.90时为1.0000，0.95时为0.9805（2014年）与0.9412（2024年），TOTAL分母下为0.9925与0.9883，极端国家敏感性为0.9895与0.9753。10%、20%与25%未指明阈值不改变样本。EU27_2020汇总与两位NACE探索性分析见补充表S4。",
    "trim sensitivity details")
rep("同国同年内，行业外对照bootstrap 95% CI在8个行业为不含0正值，在3个行业为不含0负值，排序被常规对照高度重现且两年相似。",
    "行业外对照bootstrap 95% CI在8个行业为不含0正值，在3个行业为不含0负值，排序两年相似。",
    "trim conclusion phrase")

# 12. add references [18] and [19]
rep("[17] VON ELM E, ALTMAN D G, EGGER M, et al. The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement: guidelines for reporting observational studies[J]. The Lancet, 2007, 370(9596): 1453-1457. DOI:10.1016/S0140-6736(07)61602-X.",
    "[17] VON ELM E, ALTMAN D G, EGGER M, et al. The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement: guidelines for reporting observational studies[J]. The Lancet, 2007, 370(9596): 1453-1457. DOI:10.1016/S0140-6736(07)61602-X.\n\n"
    "[18] 中华人民共和国人力资源和社会保障部. 2024年度人力资源和社会保障事业发展统计公报[R/OL]. (2025-06-13)[2026-12-26]. https://www.mohrss.gov.cn/SYrlzyhshbzb/zwgk/szrs/tjgb/202506/t20250616_543689.html.\n\n"
    "[19] 中华人民共和国国务院. 工伤保险条例（2010年修订）[Z/OL]. (2010-12-24)[2026-12-26]. https://www.gov.cn/flfg/2010-12/24/content_1772226.htm.",
    "add refs 18-19")

for old, new, tag in REPL:
    c = T.count(old)
    if c != 1:
        print(f"FAIL replacement [{tag}] count={c}")
        sys.exit(1)
    T = T.replace(old, new)

# assertions on the result
checks = {}
checks["lines"] = len(T.splitlines())
checks["chars"] = len(T)
checks["nonws"] = len(re.sub(r"\s", "", T))
cjk = len(re.findall(r"[\u4e00-\u9fff]", T))
runs = len(re.findall(r"[A-Za-z0-9]+(?:[.\-%][A-Za-z0-9]+)*", T))
checks["cjk"] = cjk
checks["alnum_runs"] = runs
checks["word_like"] = cjk + runs
m = re.search(r"## 摘要\n\n(.+?)\n\n\*\*关键词", T, re.S)
ab = m.group(1)
checks["zh_abstract_word_like"] = len(re.findall(r"[\u4e00-\u9fff]", ab)) + len(re.findall(r"[A-Za-z0-9]+(?:[.\-%][A-Za-z0-9]+)*", ab))
checks["zh_abstract_nonws"] = len(re.sub(r"\s", "", ab))
me = re.search(r"## Abstract\n\n(.+?)\n\n\*\*Keywords", T, re.S)
checks["en_abstract_words"] = len(me.group(1).split())
checks["semicolons"] = T.count("；")
checks["dashes"] = T.count("——")
checks["cn_quotes"] = T.count("“")
checks["ellipsis"] = T.count("……")
checks["ref_nums"] = [int(x) for x in re.findall(r"^\[(\d+)\]", T[T.find("## 参考文献"):], re.M)]
checks["sha256"] = hashlib.sha256(T.encode("utf-8")).hexdigest()
checks["src_sha256"] = hashlib.sha256(orig.encode("utf-8")).hexdigest()
checks["replacements"] = [{"tag": t, "old_len": len(o), "new_len": len(n)} for o, n, t in REPL]

open(DST, "w", encoding="utf-8", newline="\n").write(T)
json.dump(checks, open(CHECK, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print(json.dumps({k: v for k, v in checks.items() if k != "replacements"}, ensure_ascii=False, indent=2))
print("WROTE", DST)

assert checks["lines"] == 237, f"line count changed: {checks['lines']}"
assert checks["word_like"] <= 8000, f"word_like {checks['word_like']} > 8000"
assert checks["zh_abstract_word_like"] <= 300, "zh abstract > 300"
assert checks["en_abstract_words"] >= 300, f"EN abstract {checks['en_abstract_words']} < 300"
assert checks["semicolons"] == 0 and checks["dashes"] == 0 and checks["cn_quotes"] == 0 and checks["ellipsis"] == 0
assert checks["ref_nums"] == list(range(1, 20)), f"refs {checks['ref_nums']}"
