"""Compare the grader's transcriptions with the python blocks of report.md."""

import sys
from pathlib import Path

report = Path(sys.argv[1]).read_text()
scratch = Path(sys.argv[2])
blocks = []
lines = report.split('\n')
i = 0
while i < len(lines):
    if lines[i].strip() == '```python':
        j = i + 1
        while lines[j].strip() != '```':
            j += 1
        blocks.append('\n'.join(lines[i + 1:j]) + '\n')
        i = j
    i += 1
print('python blocks:', len(blocks))
for name, block in zip(('certificate_forward.py', 'finite_model.py'), blocks, strict=True):
    path = scratch / name
    if path.exists():
        print(name, 'identical to report block:', path.read_text() == block)
    else:
        print(name, 'not yet written')
