#!/usr/bin/env python3
"""Check the assignment's verbatim quotations against the pinned contract pages.

The assignment marks each quotation with
``<!-- begin verbatim: docs/<page>.md lines A-B -->`` ... ``<!-- end verbatim ... -->``.
This leg reads the assignment and the quoted pages (passed as files), and
checks that each quoted block equals lines A-B of its page exactly, after
stripping one leading and one trailing blank line that the assignment adds
around each block.

Rerun (pages read at the pinned revision, written to files first):
    python3 assignment_quotation_check.py <assignment.md> \
        docs/verification.md=<file> docs/anatomy.md=<file> \
        docs/approach_vetting.md=<file>
Exit 0 iff every quotation matches.
"""

import re
import sys


def main():
    assignment = open(sys.argv[1], encoding='utf-8').read()
    pages = {}
    for argument in sys.argv[2:]:
        name, path = argument.split('=', 1)
        pages[name] = open(path, encoding='utf-8').read().split('\n')
    pattern = re.compile(
        r'<!-- begin verbatim: (\S+) lines (\d+)-(\d+) -->\n(.*?)'
        r'<!-- end verbatim: \S+ -->', re.S)
    failures = 0
    count = 0
    for match in pattern.finditer(assignment):
        page, first, last, body = match.groups()
        first, last = int(first), int(last)
        lines = body.split('\n')
        # strip the blank separator lines the assignment adds
        while lines and lines[0] == '':
            lines.pop(0)
        while lines and lines[-1] == '':
            lines.pop()
        source = pages[page][first - 1:last]
        while source and source[0] == '':
            source.pop(0)
        while source and source[-1] == '':
            source.pop()
        count += 1
        ok = lines == source
        failures += not ok
        print(f'  [{"ok" if ok else "FAIL"}] {page} lines {first}-{last} '
              f'({len(lines)} quoted lines)')
    print(f'{count} quotations, {failures} mismatches')
    return 1 if failures or count == 0 else 0


if __name__ == '__main__':
    sys.exit(main())
