#!/usr/bin/env python3
"""Check that the filed report.md is the reviewer's returned text, verbatim.

The reviewer could not write report.md and returned the report as text; the
commissioner filed it. This leg reads the reviewer's returned record
(a JSON object whose ``problems`` field carries the report text after a
preamble) and the filed report.md, and checks that report.md equals the text
from the report's title line to the end of that field, plus one final
newline, byte for byte, with the title occurring once. It also checks that
the returned record's verdict field is refutation-failed, spelled in full,
and that the report's verdict section carries the same words.

Rerun:  python3 filing_integrity_check.py <review folder>
Exit 0 iff every check passes.
"""

import json
import os
import sys

TITLE = '# L1 Cycle Bijection: Refutation-Charge Review'


def main():
    folder = sys.argv[1]
    with open(os.path.join(folder, 'reviewer_return.json'),
              encoding='utf-8') as handle:
        returned = json.load(handle)
    with open(os.path.join(folder, 'report.md'), 'rb') as handle:
        filed = handle.read()
    text = returned['problems']
    start = text.find(TITLE)
    checks = [
        ('title line occurs exactly once in the returned text',
         text.count(TITLE) == 1),
        ('report.md equals the returned text from the title on, plus one '
         'final newline, byte for byte',
         start >= 0 and filed == (text[start:] + '\n').encode('utf-8')),
        ('returned verdict field is refutation-failed',
         returned.get('verdict') == 'refutation-failed'),
        ('report verdict section reads refutation-failed in full',
         b'## Verdict\n\n**refutation-failed.**' in filed),
    ]
    for name, ok in checks:
        print(f'  [{"ok" if ok else "FAIL"}] {name}')
    print(f'returned text before the title: {start} characters (preamble '
          f'to the commissioner, not part of report.md)')
    failed = [name for name, ok in checks if not ok]
    print('ALL CHECKS PASS' if not failed else f'FAILURES: {failed}')
    return 1 if failed else 0


if __name__ == '__main__':
    sys.exit(main())
