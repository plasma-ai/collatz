"""Check that each rerun output in the grader's scratch folder appears verbatim as a fenced block of report.md.

Grader's own program.  Usage: compare_outputs.py <report.md> <output file> ...
"""

import re
import sys
from pathlib import Path

report = Path(sys.argv[1]).read_text()
blocks, current = [], None
for line in report.splitlines():
    if current is None and re.fullmatch(r'```\w*', line):
        current = []
    elif current is not None and line == '```':
        blocks.append('\n'.join(current))
        current = None
    elif current is not None:
        current.append(line)
failures = []
for name in sys.argv[2:]:
    text = Path(name).read_text().rstrip('\n')
    same = text in blocks
    print(('ok    ' if same else 'FAIL  ') + f'{Path(name).name}: identical to a printed block of the report ({len(text.splitlines())} lines)')
    if not same:
        failures.append(name)
print('FAILURES:', failures if failures else 'none')
raise SystemExit(1 if failures else 0)
