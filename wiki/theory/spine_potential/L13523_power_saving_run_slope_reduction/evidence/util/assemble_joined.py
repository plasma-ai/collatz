"""Join an assembled Lean file with the Lean file of L13522 and closing parts.

Usage: python3 assemble_joined.py <assembled file> <LinkDeduction.lean> <closing parts> <output file>

The output is: the two imports, of Mathlib and of the outside development; a
head comment for the joined file; the assembled file without its own import
line and its own head comment; the head comment of `LinkDeduction.lean`, kept
as a comment; its namespace, from `namespace LinkDeduction` to
`end LinkDeduction`; and then the closing parts, a comma-separated list of
files, in order.

The namespace is verbatim but for one name. `LinkDeduction.lean` is compiled
on the outside development's imports alone, where `conductor` names a constant
of that development. With the whole of Mathlib imported the bare name is
ambiguous, since Mathlib has a `conductor` of its own, so each bare `conductor`
is written `CollatzPosDens.conductor`. The script reports the number of
replacements.

This is the record of how `assets/Joined.lean` was put together. The assembled
file and the closing parts are not kept as separate files; their text is in
`assets/Joined.lean`. The evidence program does not run this script.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

IMPORTS = 'import Mathlib\nimport CollatzPosDens'
FIRST = 'namespace LinkDeduction'
LAST = 'end LinkDeduction'
HEAD = """/-!
A power saving for the count gives the formal statement of L527.

This file is compiled on the Lean version of an outside development; it is
not part of the corpus's Lean tree. Its parts, in order:

1. Text copied from the corpus's Lean tree, verbatim: the shortcut map with
   its two unfolding lemmas (`lean/Collatz/Core/Maps.lean`), the definition
   of a divergent orbit
   (`lean/Collatz/SpinePotential/L529_NoDivergentOrbit/Statement.lean`) and
   the whole of `lean/Collatz/SpinePotential/L527_G1TowerKill/Statement.lean`.
2. Clause (a), in the namespace `Reduction`: `l527_of_admissible`, an
   admissible slope at most 7/3 gives the formal statement of L527.
3. Clause (b) from a hypothesis: `Reduction.clauseB_of_link` gives it from
   `Reduction.Link D`, which is the statement of the counted predecessor
   paths with a constant `D`.
4. The namespace `LinkDeduction`, which proves that statement from the
   outside development, and `Reduction.link`, which gives the hypothesis.
5. The goal: `Reduction.admissible_of_powerSaving`, which is clause (b), and
   `Reduction.l527_of_powerSaving`: a power saving for the count at
   `(9/4, 32)` gives the formal statement of L527.
6. Commands that print the definitions of the statements. They prove nothing.
-/"""


def without_head(lines: list[str], path: str) -> list[str]:
    """Return the lines of an assembled file after its import and its head comment."""
    if lines[0] != 'import Mathlib' or lines[1] != '' or lines[2] != '/-!':
        raise ValueError(f'{path}: expected the import, a blank line and a head comment')
    end = lines.index('-/')
    return lines[end + 1 :]


def main() -> int:
    """Write the joined file and report the replacements and its number of lines."""
    assembled, link, closing, output = sys.argv[1:5]
    main_lines = Path(assembled).read_text(encoding='utf-8').split('\n')
    rest = without_head(main_lines, assembled)
    link_lines = Path(link).read_text(encoding='utf-8').split('\n')
    imports = [i for i, line in enumerate(link_lines) if line.startswith('import ')]
    if len(imports) != 1 or link_lines[imports[0]] != 'import CollatzPosDens':
        raise ValueError(f'{link}: expected the single import of CollatzPosDens')
    head = '\n'.join(link_lines[: imports[0]]).strip()
    if not (head.startswith('/-') and head.endswith('-/')):
        raise ValueError(f'{link}: the head is not one comment')
    first = link_lines.index(FIRST)
    last = link_lines.index(LAST)
    body = '\n'.join(link_lines[first : last + 1])
    body, replaced = re.subn(
        r'(?<![\w.])conductor(?!\w)', 'CollatzPosDens.conductor', body
    )
    print(f'{link}: {replaced} bare uses of `conductor` qualified')
    closing_text = ''.join(
        Path(part).read_text(encoding='utf-8') for part in closing.split(',')
    )
    text = '\n'.join(
        [IMPORTS, '', HEAD, '\n'.join(rest).rstrip('\n'), '', head, '', body, closing_text]
    )
    if not text.endswith('\n'):
        text += '\n'
    Path(output).write_text(text, encoding='utf-8')
    print(f'{output}: {text.count(chr(10)) + 1} lines')
    return 0


if __name__ == '__main__':
    sys.exit(main())
