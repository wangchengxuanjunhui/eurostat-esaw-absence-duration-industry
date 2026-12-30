# 投稿包内容一致性核验 · Injury Epidemiology v7（2026-12-31）

- 投稿包：`投稿包_InjuryEpidemiology_v7`，8 项上传件加 `UPLOAD_MANIFEST.json`：Cover Letter v7 DOCX、Manuscript v7 DOCX、Additional file 1 v7 DOCX、Figure 1 至 Figure 5 600 dpi TIFF（附 PNG 备份）。
- 构建：`_src/round013_absence_industry/em_sub_20261228/build_submission_package_v7.py` 由 v6 构建脚本改写，主稿由 `GateA_proof_Manuscript_en_v7` 门 A 校样 DOCX 复制并清理核心属性，Additional file 1 由 v6 源文件重建为 v7 命名，Cover Letter v7 由 v7 Markdown 构建。
- 校验脚本：`verify_submission_package_v7.py`，结果 `verify_submission_package_v7_result.json`，72 项检查 0 失败 PASS。

## 一、清单与哈希

- `UPLOAD_MANIFEST.json` 8 项 SHA-256 逐项复算 8/8 一致，清单字段 manuscript_version 为 v7。
- 主稿 DOCX SHA-256 前缀 1474db3cd0be，Cover Letter v7 DOCX SHA-256 前缀 263e48cb27dd，Additional file 1 v7 DOCX SHA-256 前缀 6dcc80307d90。记录写入 `submission_package_manifest_v7.json`。

## 二、主稿与源 Markdown 一致

- 题名一致，摘要 345 词，关键词 6，参考文献 22 条，中含 4 条 Injury Epidemiology 本刊自引。
- Markdown 段落句子 432 条在 DOCX 正文可查，缺失 0。表格单元格 747 个在 DOCX 表格可查，缺失 0。
- 15 个表对象，2 条显示公式对应 OMML 节点，无原始 LaTeX 残留。
- 作者身份：DOCX 文字层 Weihua 0 命中、the authors 0 命中、Both authors 0 命中，Chengxuan Wang 4 次，核心作者属性 Chengxuan Wang，对应源稿 v7 的 Author 行与 Corresponding author 行。

## 三、Additional file 1 与 Cover Letter

- Additional file 1 v7 DOCX 与 v6 源文件内容一致，单元格 2,591 个可查缺失 0，句子 74 条可查缺失 0，14 张表，S1 至 S9 全部在位，Weihua 0 命中，核心作者属性 Chengxuan Wang。
- Cover Letter v7 DOCX 全部段落可查，Weihua 0 命中，Chengxuan Wang (corresponding author) 在位，核心作者属性 Chengxuan Wang (corresponding author)。

## 四、图件与 PDF 抽查

- Figure 1 至 Figure 5 TIFF 均 600 dpi RGB LZW，尺寸与清单一致，PNG 备份齐全，SHA-256 与清单一致。
- Word 导出的 PDF 检查件在主稿 42 页、Additional file 14 页、Cover Letter 3 页，页数与门 A 校样一致。
- 结论：投稿包 v7 内容一致、作者字段合规，可随门户恢复提交，未投稿未上锁。
