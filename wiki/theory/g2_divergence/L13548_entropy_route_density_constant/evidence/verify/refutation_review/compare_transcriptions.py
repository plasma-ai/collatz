"""Compare the reviewer's programs as written to the grader's scratch folder with the fenced blocks of report.md.

Grader's own program.  Usage: compare_transcriptions.py <report.md> <folder> <kernel record>.
For each heading "### Program N: `name`" it takes the next ```python block and
compares it byte for byte with <folder>/<name>.  It also checks that every
kernel fraction hard-coded in those programs equals the line of the frozen
kernel record small_digit_information_results_17.txt for the same level.
"""

import re
import sys
from pathlib import Path

report = Path(sys.argv[1]).read_text()
folder = Path(sys.argv[2])
record = Path(sys.argv[3]).read_text()
failures = []
pattern = re.compile(r'### Program \d+: `([^`]+)`\n\n```python\n(.*?)\n```\n', re.S)
found = pattern.findall(report)
print('programs found in the report:', [name for name, _ in found])
for name, body in found:
    written = (folder / name).read_text()
    same = written == body + '\n'
    print(('ok    ' if same else 'FAIL  ') + f'{name}: transcription identical ({len(body.splitlines())} lines)')
    if not same:
        failures.append(name)

levels = {int(h): (int(n), int(d)) for h, n, d in re.findall(r'level=(\d+) J_upper=(\d+)/(\d+)', record)}
for name, body in found:
    pairs = re.findall(r'(\d+): \((\d+), (\d+)\)', body) + re.findall(r'(\d+): F\((\d+), (\d+)\)', body)
    for h, n, d in pairs:
        h, n, d = int(h), int(n), int(d)
        if h in levels and n > 10**10:
            if levels[h] != (n, d):
                failures.append(f'{name} level {h}')
                print(f'FAIL  {name}: kernel fraction at level {h} differs from the record')
    if pairs:
        print(f'ok    {name}: {sum(1 for h, n, d in pairs if int(n) > 10**10)} kernel fractions checked against the record')
print('FAILURES:', failures if failures else 'none')
raise SystemExit(1 if failures else 0)
