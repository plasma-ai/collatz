"""Run the reviewer's startup_profile.py (Program 6 of the report) with one kernel level removed from the bootstrap.

Grader's own program.  Usage: drop_one_level.py <path to startup_profile.py> <level h, 3..17>.
It changes exactly two lines of the reviewer's program in memory, so that the
variant drop-h keeps the kernel bounds J_h < 2/p_h for every level 3..17 except h,
and then runs it unchanged otherwise.  The reviewer's file is not modified.
"""

import sys
from pathlib import Path

path, level = sys.argv[1], int(sys.argv[2])
source = Path(path).read_text()
edits = [
    ("assert VARIANT in ('spec', 'no-bootstrap', 'old-row') or VARIANT.startswith('bootstrap-')",
     "assert VARIANT.startswith('drop-')"),
    ("elif VARIANT.startswith('bootstrap-'):\n"
     "    BOOTSTRAP = {h: p for h, p in PAGE_TABLE.items() if h <= int(VARIANT.split('-')[1])}",
     "elif VARIANT.startswith('drop-'):\n"
     "    BOOTSTRAP = {h: p for h, p in PAGE_TABLE.items() if h != int(VARIANT.split('-')[1])}"),
]
for old, new in edits:
    assert source.count(old) == 1, old
    source = source.replace(old, new)
assert 3 <= level <= 17
sys.argv = [path, f'drop-{level}']
exec(compile(source, path, 'exec'), {'__name__': '__main__'})
