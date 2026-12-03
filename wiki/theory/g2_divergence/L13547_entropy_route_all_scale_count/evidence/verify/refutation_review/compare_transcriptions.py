"""Compare the grader's transcribed copies of the reviewer's programs with report.md.

Each program in report.md is a ```python block under a line holding its file
name in backticks.  This prints, for every such block, whether the copy in
this folder is byte-identical (after the block's own trailing newline).
Usage: python compare_transcriptions.py <report.md> <folder>
"""

import sys
from pathlib import Path

report = Path(sys.argv[1]).read_text().splitlines()
folder = Path(sys.argv[2])
i = 0
found = 0
while i < len(report):
    line = report[i].strip()
    if line.startswith('`') and line.endswith('.py`') and i + 2 < len(report) and report[i + 2] == '```python':
        name = line.strip('`')
        j = i + 3
        body = []
        while report[j] != '```':
            body.append(report[j])
            j += 1
        text = '\n'.join(body) + '\n'
        copy = (folder / name).read_text()
        print(f'{name}: {len(body)} lines; identical: {copy == text}')
        found += 1
        i = j
    i += 1
print(f'{found} programs compared')
