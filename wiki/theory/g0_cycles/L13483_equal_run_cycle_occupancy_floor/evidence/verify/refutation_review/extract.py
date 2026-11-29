"""Copy the reviewer's three python blocks out of report.md, in order."""

import sys
from pathlib import Path

report = Path(sys.argv[1]).read_text().splitlines()
out_dir = Path(sys.argv[2])
names = ["indep_census.py", "map_search.py", "aux_checks.py"]
blocks = []
inside = False
for line in report:
    if not inside and line == "```python":
        inside = True
        current = []
    elif inside and line == "```":
        inside = False
        blocks.append("\n".join(current) + "\n")
    elif inside:
        current.append(line)
assert len(blocks) == 3, len(blocks)
for name, text in zip(names, blocks):
    (out_dir / name).write_text(text)
    print(name, len(text.splitlines()), "lines")
