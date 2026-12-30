# 门 A 逐页目检记录（英文升级稿 v7 · Injury Epidemiology · 2026-12-31）

- 稿件：`Manuscript_en_v7_InjuryEpidemiology.md`（518 行、98,655 字符、99,391 字节、SHA-256 86c6819bfcad3e45d82bda48d0e6070985aa091b1d533818bda541270242af5b）
- 校样：`Manuscript_en_v7_InjuryEpidemiology_门A校样.docx`（82,227 字节、SHA-256 a0b7e982744ea2bc…）与 `Manuscript_en_v7_InjuryEpidemiology_门A校样.pdf`（502,484 字节、SHA-256 64c4e6052542dfb5…，42 页）
- 构建与渲染：`_src/round013_absence_industry/stage3/build_en_v7_proof.py`（由 v6 校样构建脚本改写，源稿只读，构建前后 SHA-256 未变）、`build_en_v7_proof_meta.json`、`render_pages.py --dpi 110` 输出 `_src/round013_absence_industry/gateA_en_v7/p001.png` 至 `p042.png`、`make_plates_v7.py` 拼 21 张两页版图、`inspect_v7_proof.py` 结构检查输出 `v7_proof_inspect.json`
- 版式：A4，Times New Roman 12 pt，正文双倍行距，连续行号，页脚 Page X of 42，15 个表对象，6 个 OMML 节点（2 条显示公式）

## 一、结构核验

- 页数 42，页脚 42/42 正确且每页 1 次。
- 行号覆盖 1 至 972，无缺号，唯一行号 972 个（抽取计数 976，行号 2 至 5 各重复 1 次，与前版 v6 抽取结构相同）。
- 空页 0，Markdown 表格残留 0，LaTeX 命令残留 0。
- 身份词扫描：PDF 全文 Weihua 0 命中，Yang 0 命中，the authors 0 命中，Both authors 0 命中。
- 首页检查：Author: Chengxuan Wang¹*，\*Corresponding author: Chengxuan Wang，通讯邮箱 16263597@cumt.edu.cn，ORCID 0009-0002-9609-2968，摘要四标签与关键词均在位，星号显示正常无转义残留。

## 二、逐页目检

110 dpi 渲染 p001 至 p042，拼 21 张两页版图 pair_01 至 pair_21 全部 read_image 看完，结论 PASS。版式分布：正文 34 页纵向，表格 7 页横向（p35 至 p41：Table 1 至 Table 6，其中 Table 6 Panel C 与补充表列表在 p41），图注 1 页纵向（p42）。无溢出、无乱码、无表格跨页丢列、无空白页。

v7 六处作者相关改动的版面落点逐页核对（v6 对照）：

- 第 1 页 L5 为 Author: Chengxuan Wang¹*，L9 为 \*Corresponding author: Chengxuan Wang, School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China. Email: 16263597@cumt.edu.cn，两行均在页内正常换行。
- 第 14 页 L343 至 L346 的 Methods AI 责任句为 the author, who takes responsibility for the content。
- 第 32 页 L793 为 The author declares that they have no competing interests.，L798 至 L800 贡献段为 The author read and approved the final manuscript.。
- 第 33 页 L814 至 L816 的 Use of AI-assisted technologies 为 the author 单数表述。
- 相对 v6 行号终点由 973 变为 972，因 L240 贡献段压缩减少 1 行，其他结构与 v6 同页对齐。

## 三、结论

门 A v7 逐页目检 PASS，无阻断项，无版式破损。未改源稿、原始数据、v6 及更早版本、公开仓库与投稿锁台账，未投稿未上锁。
