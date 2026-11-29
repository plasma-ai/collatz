"""Copy the reviewer's two programs out of the report's fenced python blocks."""

import sys
from pathlib import Path

report = Path(sys.argv[1]).read_text()
out_dir = Path(sys.argv[2])
names = ["l13484_chain_independent.py", "l13484_census_rigidity.py"]
blocks = []
lines = report.split("\n")
i = 0
while i < len(lines):
    if lines[i].strip() == "```python":
        j = i + 1
        while lines[j].strip() != "```":
            j += 1
        blocks.append("\n".join(lines[i + 1 : j]) + "\n")
        i = j
    i += 1
assert len(blocks) == 2, len(blocks)
for name, body in zip(names, blocks):
    (out_dir / name).write_text(body)
    print(name, len(body.splitlines()), "lines")
