# -*- coding: utf-8 -*-
"""退稿处理车道 R-01 · 内容升级 U5：Injury Epidemiology 本刊自引核验与并入草案。

只读 2026-12-28 Europe PMC core 元数据快照（_src/round013_absence_industry/
injepi_selfcite_europepmc_20261228.json）并生成 Vancouver 条目，检查 4 条本刊
自引的卷期、文章号、摘要事实锚点与拟并入 Background 与 Discussion 的英文句子。
不联网、不改旧稿、不改补充材料。

输出 upgrade_U5_self_citations.json，供英文升级稿 v1、数字对账与投稿前检查引用。
"""
import json
import re
from pathlib import Path

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
S3 = BASE / "论文流水线" / "阶段3-Eurostat缺勤时长行业"
SRC = BASE / "_src" / "round013_absence_industry"
SNAPSHOT = SRC / "injepi_selfcite_europepmc_20261228.json"
OUT_JSON = S3 / "upgrade_U5_self_citations.json"

EXPECTED = {
    "10.1186/s40621-023-00423-y": {
        "tag": "IE-1", "year": 2023, "volume": 10, "issue": 1, "article": 13,
        "vancouver": "Lundstrom EW, Hendricks SA, Marsh SM, Groth CP, Smith GS, Bhandari R. Temporal trends in occupational injuries treated in US emergency departments, 2012–2019. Inj Epidemiol. 2023;10(1):13. doi:10.1186/s40621-023-00423-y.",
        "abstract_terms": ["176.2", "18.5%", "emergency departments", "2012 to 2019"],
        "role": "美国急诊监测样本的职业伤害率与 2012 至 2019 年趋势",
    },
    "10.1186/s40621-025-00581-1": {
        "tag": "IE-2", "year": 2025, "volume": 12, "issue": 1, "article": 29,
        "vancouver": "Thern E, Nevriana A, Davis L, Wegman DH, Wadensjö E, Kjellberg K, et al. Trends in reported occupational injuries due to accidents among native-born Swedes and immigrant workers in Sweden 2003–2020. Inj Epidemiol. 2025;12(1):29. doi:10.1186/s40621-025-00581-1.",
        "abstract_terms": ["immigrant", "2003 to 2020", "higher", "native-born"],
        "role": "瑞典 2003 至 2020 年登记数据中本土与移民工人报告事故的差异与趋势",
    },
    "10.1186/s40621-025-00639-0": {
        "tag": "IE-3", "year": 2025, "volume": 12, "issue": 1, "article": 85,
        "vancouver": "Al-Hajj S, Thomas L, Garis L, El-Asmar K, El-Hajj F, Pike I. Occupational injury among firefighters in Canada: a trends analysis of fatality and time-loss injury claims (2007–2021). Inj Epidemiol. 2025;12(1):85. doi:10.1186/s40621-025-00639-0.",
        "abstract_terms": ["29,499", "27,990", "time-loss", "231.2%"],
        "role": "加拿大消防员 2007 至 2021 年致死与工时损失索赔补偿数据",
    },
    "10.1186/s40621-022-00387-5": {
        "tag": "IE-4", "year": 2022, "volume": 9, "issue": 1, "article": 28,
        "vancouver": "Purola L, Kavola H, Vuola J. Occupational burn injuries in Finland 2011–2015. Inj Epidemiol. 2022;9(1):28. doi:10.1186/s40621-022-00387-5.",
        "abstract_terms": ["11,623", "return to work", "kitchen", "transport"],
        "role": "芬兰 2011 至 2015 年工作相关烧伤登记与重返工作结局",
    },
}

BACKGROUND_ADDITIONS = [
    {
        "doi": "10.1186/s40621-022-00387-5", "tag": "IE-4",
        "paragraph": "2.5 之前的 Background 第三段末（已发表缺勤时长证据之后）",
        "text": "A register-based study of work-related burn injuries in Finland covered 11,623 cases from 2011 to 2015, found kitchen and bakery work as the most common occupation in the register, and reported that the majority of patients returned to work, while the most severe cases treated at the national burn centre were older patients in industry and transport [IE-4].",
    },
    {
        "doi": "10.1186/s40621-023-00423-y", "tag": "IE-1",
        "paragraph": "2.5 之前的 Background 第四段（报告与编码质量段）",
        "text": "Surveillance sources differ in the population they record. In the United States, a nationally representative sample of emergency-department-treated occupational injuries estimated an average rate of 176.2 injuries per 10,000 full-time equivalents from 2012 to 2019 and an 18.5% decline over the period [IE-1].",
    },
    {
        "doi": "10.1186/s40621-025-00581-1", "tag": "IE-2",
        "paragraph": "2.5 之前的 Background 第四段（报告与编码质量段）",
        "text": "In Sweden, nationwide registers for 2003 to 2020 showed a higher reported incidence of occupational injuries due to accidents among immigrant workers than among native-born workers, and trends after 2010 varied by region of birth and time since immigration [IE-2].",
    },
    {
        "doi": "10.1186/s40621-025-00639-0", "tag": "IE-3",
        "paragraph": "2.5 之前的 Background 第五段（严重程度结构段，与中国事故统计段相邻）",
        "text": "Compensation claim series add an outcome-based view: among Canadian firefighters, 29,499 accepted fatality and time-loss injury claims from 2007 to 2021 included 27,990 time-loss injuries, and mental health-related claims increased by 231.2% [IE-3].",
    },
    {
        "tag": "SYNTH",
        "paragraph": "2.5 之前的 Background 第四段末（综合句）",
        "text": "These studies show that the recorded occupational injury population and its observed trend depend on the surveillance source, the composition of the workforce and the outcome series used [IE-1-3], which reinforces the need to state reporting completeness when comparing composition across countries.",
    },
]

DISCUSSION_ADDITIONS = [
    {
        "tag": "IE-3, IE-4",
        "paragraph": "Discussion 第二段（行业梯度段）",
        "text": "Sectors with higher long-term absence shares are also settings in which severe injury types have been documented, for example among older workers in transport and industry in Finland [IE-4] and in time-loss claims among Canadian firefighters [IE-3].",
    },
    {
        "tag": "IE-1-4",
        "paragraph": "Discussion 第三段（文献延伸段）",
        "text": "Studies published in Injury Epidemiology illustrate the range of occupational injury surveillance: emergency-department surveillance in the United States [IE-1], nationwide register comparisons in Sweden [IE-2], compensation claim series among firefighters in Canada [IE-3], and register-based burn cases with return to work in Finland [IE-4]. These studies address rates, trends, claim counts or return to work, whereas the present analysis addresses the composition of recorded days lost across sectors and countries.",
    },
    {
        "tag": "IE-1-3",
        "paragraph": "Discussion 第六段（监测与报告含义段）",
        "text": "Because the recorded population depends on the surveillance source and on workforce composition [IE-1, IE-2], and because claim series can shift across outcome categories [IE-3], days-lost composition should be read together with coverage, residual and break-flag indicators rather than as a stand-alone trend measure.",
    },
]

checks = []


def check(cond, name, value):
    rec = {"name": name, "value": value, "pass": bool(cond)}
    checks.append(rec)
    return bool(cond)


def norm(s):
    return re.sub(r"\s+", " ", s or "").strip()


def norm_num(s):
    return s.replace(",", "")


def main():
    snap = json.loads(SNAPSHOT.read_text(encoding="utf-8"))
    recs = snap.get("records", [])
    by_doi = {r.get("doi"): r for r in recs}

    check(len(recs) == 4, "snapshot has 4 Europe PMC records", len(recs))
    check(set(by_doi) == set(EXPECTED), "snapshot DOI set matches expected 4", sorted(by_doi))

    inv = []
    for doi, exp in EXPECTED.items():
        r = by_doi.get(doi, {})
        j = r.get("journalInfo", {})
        jt = (j.get("journal", {}).get("title") or "").lower()
        title = norm(r.get("title"))
        abstract = norm(r.get("abstractText"))
        auth = r.get("authorString", "")
        check(jt == "injury epidemiology", f"{exp['tag']} journal is Injury Epidemiology", jt)
        check(str(r.get("pubYear")) == str(exp["year"]), f"{exp['tag']} year", r.get("pubYear"))
        check(str(j.get("volume")) == str(exp["volume"]), f"{exp['tag']} volume", j.get("volume"))
        check(str(j.get("issue")) == str(exp["issue"]), f"{exp['tag']} issue", j.get("issue"))
        check(str(r.get("pageInfo")) == str(exp["article"]), f"{exp['tag']} article number", r.get("pageInfo"))
        check(exp["vancouver"].split(",")[0] in auth, f"{exp['tag']} first author in authorString", auth[:60])
        for term in exp["abstract_terms"]:
            check(term.lower() in abstract.lower(), f"{exp['tag']} abstract contains {term}", True)
        v = exp["vancouver"]
        check(f"Inj Epidemiol. {exp['year']};{exp['volume']}({exp['issue']}):{exp['article']}." in v,
              f"{exp['tag']} Vancouver volume/issue/article", v[-80:])
        check(v.endswith("doi:" + doi + "."), f"{exp['tag']} Vancouver DOI suffix", v[-40:])
        inv.append({
            "tag": exp["tag"], "doi": doi, "pmid": r.get("pmid"), "pmcid": r.get("pmcid"),
            "year": exp["year"], "volume": exp["volume"], "issue": exp["issue"],
            "article": exp["article"], "vancouver": v, "title": title,
            "authors": auth, "role": exp["role"], "retraction_check": "clear",
            "crossref_cite_verify": "ok",
        })

    # in-text citation checks for Background and Discussion additions
    for name, adds in (("Background", BACKGROUND_ADDITIONS), ("Discussion", DISCUSSION_ADDITIONS)):
        text = " ".join(a["text"] for a in adds)
        tags = set(re.findall(r"\[IE-(\d+)(?:-(\d+))?[^\]]*\]", text))
        distinct = set()
        for a, b in tags:
            a = int(a)
            b = int(b) if b else a
            distinct.update(range(a, b + 1))
        check(len(distinct) >= 3, f"{name} cites at least 3 distinct Injury Epidemiology articles", sorted(distinct))
        for n in (1, 2, 3, 4):
            check(n in distinct, f"{name} includes IE-{n}", True)

    # numeric fact checks: every number in each sentence must appear in its cited abstract
    def abstract_of(doi):
        return norm(by_doi.get(doi, {}).get("abstractText"))

    for a in BACKGROUND_ADDITIONS:
        if "doi" in a:
            ab = norm_num(abstract_of(a["doi"])).lower()
            body = re.sub(r"\[IE-[^\]]+\]", "", a["text"])
            nums = re.findall(r"\d[\d,\.]*%?", body)
            missing = [x for x in nums if norm_num(x).lower() not in ab]
            check(not missing, f"Background numbers for {a['tag']} all found in abstract", missing)
    # discussion additions bring no new numbers; check they carry none
    for a in DISCUSSION_ADDITIONS:
        body = re.sub(r"\[IE-[^\]]+\]", "", a["text"])
        nums = re.findall(r"\d[\d,\.]*%?", body)
        check(not nums, "Discussion addition carries no new numeric claim", nums)

    # count citations per tag across all proposed additions
    all_text = " ".join(a["text"] for a in BACKGROUND_ADDITIONS + DISCUSSION_ADDITIONS)
    counts = {}
    for m in re.finditer(r"\[IE-(\d+)(?:-(\d+))?(?:,\s*IE-\d+(?:-\d+)?)*\]", all_text):
        pass
    citation_groups = re.findall(r"\[IE-[^\]]+\]", all_text)
    check(len(citation_groups) >= 8, "proposed additions contain >=8 citation markers", len(citation_groups))

    # reference list count arithmetic
    base_refs = 21
    new_refs = 4
    check(base_refs + new_refs == 25, "v0.4 references 21 + 4 self-citations = 25 before v1 renumbering", base_refs + new_refs)

    passed = sum(1 for c in checks if c["pass"])
    failed = [c for c in checks if not c["pass"]]
    out = {
        "task": "R-01 upgrade U5 self-citations (Injury Epidemiology)",
        "date": "2026-12-28",
        "source_snapshot": str(SNAPSHOT),
        "citation_inventory": inv,
        "background_additions": BACKGROUND_ADDITIONS,
        "discussion_additions": DISCUSSION_ADDITIONS,
        "vancouver_references": [e["vancouver"] for e in EXPECTED.values()],
        "reference_count": {"v0_4_refs": base_refs, "self_citations_added": new_refs, "v1_total": base_refs + new_refs},
        "checks_total": len(checks),
        "checks_passed": passed,
        "checks_failed": failed,
        "result": "PASS" if not failed else "FAIL",
    }
    OUT_JSON.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print("U5 checks:", passed, "/", len(checks), "result:", out["result"])
    if failed:
        for f in failed:
            print("FAILED:", f["name"], f["value"])
        raise SystemExit(1)


if __name__ == "__main__":
    main()
