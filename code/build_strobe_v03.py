# -*- coding: utf-8 -*-
"""Build STROBE_checklist_v0.3.md from v0.2 checklist: point to Manuscript_draft_v0.3.md,
update character/byte counts and the availability sentence (repository link now filled).
All 34 rows keep their status; only the v0.3-facing text changes."""
import hashlib
import json
import os

BASE = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线"
S3 = os.path.join(BASE, "阶段3-Eurostat缺勤时长行业")
SRC = r"C:\Users\ThinkBook\Desktop\MyAIWork\_src\round013_absence_industry\stage3"
OLD = os.path.join(S3, "STROBE_checklist_v0.2.md")
NEW = os.path.join(S3, "STROBE_checklist_v0.3.md")
MS = os.path.join(S3, "Manuscript_draft_v0.3.md")
REPO = "https://github.com/wangchengxuanjunhui/eurostat-esaw-absence-duration-industry"

t = open(OLD, encoding="utf-8").read()
ms = open(MS, encoding="utf-8").read()
ms_lines = ms.splitlines()
assert len(ms_lines) == 505
assert hashlib.sha256(ms.encode("utf-8")).hexdigest() == "ecfd38a589fc2dba58a7c0ebe14b8f034f04f3dc432fe21c57dbea6040d72d10"
chars = len(ms)
byts = len(ms.encode("utf-8"))
assert (chars, byts) == (75389, 75902), (chars, byts)

repl = [
    ("# STROBE checklist · Eurostat ESAW 行业×缺勤时长 manuscript v0.2",
     "# STROBE checklist · Eurostat ESAW 行业×缺勤时长 manuscript v0.3"),
    ("对应稿件 `Manuscript_draft_v0.2.md`（505 行，75,709 字符 / 76,230 字节，摘要 381 词，10 表，5 图注，21 条文献）",
     "对应稿件 `Manuscript_draft_v0.3.md`（505 行，75,389 字符 / 75,902 字节，摘要 381 词，10 表，5 图注，21 条文献）"),
    ("Data availability L153 与 Code availability L155 已写数据源 DOI 并注明仓库链接在投稿版插入",
     "Data availability L153 与 Code availability L155 已写数据源 DOI 并写入公开仓库链接 " + REPO),
    ("`Manuscript_draft_v0.2.md` 505 行（75,709 字符 / 76,230 字节，摘要 381 词，6 关键词，10 个表题含 Table 2B 与 Table 3B，5 条图注，21 条文献含 3 条《中国安全科学学报》本刊自引），行号由 `verify_strobe_v02.py` 断言。",
     "`Manuscript_draft_v0.3.md` 505 行（75,389 字符 / 75,902 字节，摘要 381 词，6 关键词，10 个表题含 Table 2B 与 Table 3B，5 条图注，21 条文献含 3 条《中国安全科学学报》本刊自引），行号由 `verify_strobe_v03.py` 断言。"),
]
for a, b in repl:
    assert a in t, a[:60]
    t = t.replace(a, b, 1)

tail_old = t[t.index("## 待办与未改项"):]
tail_new = """## v0.3 修订对应

- v0.3 相对 v0.2 仅改 4 行：L1 版本头、L153 Data availability 写入公开仓库链接与聚合格局说明、L155 Code availability 写入同一仓库链接、L505 页脚版本与图 4 与图 5 状态（v0.2 页脚仍写旧对照待重绘，与 v0.2 已重绘事实不符，v0.3 一并更正）。其余 501 行与 v0.2 逐字节一致，行号不变，34 个子项的行号映射与状态全部沿用 v0.2 与 verify_strobe_v03.py 的断言。
- 公开 GitHub 仓库 https://github.com/wangchengxuanjunhui/eurostat-esaw-absence-duration-industry 已含 61 个文件（v0.2 快照），L153 与 L155 的仓库链接与 公开仓库与数据可得性_v0.2.md 一致。

## 待办与未改项

- 对照 v0.3 稿件更新本清单，未改 `Manuscript_draft_v0.2.md` 与 `Manuscript_draft_v0.3.md` 正文结果、Tables 1 至 8 与 Figure 1 至 5 及源数据、阶段 1 与阶段 2 任何文件、文献、创新性评估、修订说明、其他门禁记录、在投稿件、投稿台账与 `_ops/submission-locks.json`，未推飞书。
- 公开仓库已建且 v0.3 未同步（仓库当前为 v0.2 的 61 个文件），待下一轮同步 v0.3 与门禁核验 v0.3，`分析计划.md` 仍在阶段 2 目录待随投稿补充材料打包。
- 下一步：公开仓库同步 v0.3，按《中国安全科学学报》须知写中文投稿稿并补写中国职业伤害统计联系，随后门 B v0.2 复评（至少 2 家含 1 家新厂商，P0 清零）与三道门禁复跑。

（本表 2026-12-26 自动事件轮次对照 `Manuscript_draft_v0.3.md` 更新自 v0.2 清单，稿件数据、表图与统计结果未改。）
"""
t = t[:t.index("## 待办与未改项")] + tail_new
with open(NEW, "w", encoding="utf-8", newline="\n") as fh:
    fh.write(t)

info = {
    "source": "STROBE_checklist_v0.2.md",
    "output": "STROBE_checklist_v0.3.md",
    "sha256": hashlib.sha256(t.encode("utf-8")).hexdigest(),
    "chars": len(t),
    "bytes": len(t.encode("utf-8")),
    "manuscript_sha256": hashlib.sha256(ms.encode("utf-8")).hexdigest(),
}
with open(os.path.join(SRC, "build_strobe_v03_check.json"), "w", encoding="utf-8", newline="\n") as fh:
    json.dump(info, fh, ensure_ascii=False, indent=1)
print(json.dumps(info, ensure_ascii=False, indent=1))
