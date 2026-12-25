# -*- coding: utf-8 -*-
"""Run writing_check / gate_text / writing-gate / paper_quality_gate for v0.3 and
STROBE checklist v0.3; write UTF-8 logs in the stage-3 directory and _src."""
import os
import subprocess
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

BASE = r"C:\Users\ThinkBook\Desktop\MyAIWork"
S3 = os.path.join(BASE, "论文流水线", "阶段3-Eurostat缺勤时长行业")
SRC = os.path.join(BASE, "_src", "round013_absence_industry", "stage3")
PY = sys.executable

WC = os.path.join(BASE, "_ops", "scripts", "writing_check.py")
GT = r"C:\Users\ThinkBook\.dsh\skills\submission-gate\scripts\gate_text.py"
WG = r"C:\Users\ThinkBook\.dsh\tools\writing-gate\writing-gate.py"
PQ = os.path.join(BASE, "_ops", "scripts", "paper_quality_gate.py")

MS = os.path.join(S3, "Manuscript_draft_v0.3.md")
ST = os.path.join(S3, "STROBE_checklist_v0.3.md")

jobs = [
    ([PY, WC, MS], "writing_check_v0.3.txt"),
    ([PY, GT, MS], "gate_text_v0.3.txt"),
    ([PY, WG, MS], "_writing_gate_v0.3.txt"),
    ([PY, WC, ST], "writing_check_strobe_v0.3.txt"),
    ([PY, GT, ST], "gate_text_strobe_v0.3.txt"),
    ([PY, WG, ST], "_writing_gate_strobe_v0.3.txt"),
    ([PY, PQ, S3], "_paper_quality_gate_v0.3.txt"),
]

for cmd, logname in jobs:
    p = subprocess.run(cmd, capture_output=True)
    out = (p.stdout or b"") + (p.stderr or b"")
    try:
        txt = out.decode("utf-8")
    except UnicodeDecodeError:
        txt = out.decode("gbk", errors="replace")
    with open(os.path.join(S3, logname), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(txt)
    tail = " | ".join(txt.strip().splitlines()[-3:])[:300]
    print(f"{logname}: exit={p.returncode} :: {tail}")
