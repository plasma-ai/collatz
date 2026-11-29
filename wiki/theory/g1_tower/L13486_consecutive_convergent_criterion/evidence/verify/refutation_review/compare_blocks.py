"""Compare the python fenced blocks of the report with the transcribed files."""

import sys
from pathlib import Path

report = Path(sys.argv[1]).read_text()
folder = Path(sys.argv[2])
names = ["table_exact.py", "convergents_independent.py", "orbits_independent.py", "mutate_evidence.py"]

blocks = []
lines = report.split("\n")
i = 0
while i < len(lines):
    if lines[i].strip() == "```python":
        j = i + 1
        body = []
        while lines[j].strip() != "```":
            body.append(lines[j])
            j += 1
        blocks.append("\n".join(body) + "\n")
        i = j
    i += 1

print(f"python blocks in the report: {len(blocks)}")
ok = len(blocks) == len(names)
for name, block in zip(names, blocks):
    text = (folder / name).read_text()
    same = text == block
    ok &= same
    print(f"{name}: identical to its block: {same} ({len(block.splitlines())} lines)")
print("ALL IDENTICAL" if ok else "MISMATCH")
