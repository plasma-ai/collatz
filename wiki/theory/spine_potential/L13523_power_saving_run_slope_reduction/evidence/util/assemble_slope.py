"""Assemble a Lean file from the corpus's Lean text and proof parts.

Usage: python3 assemble_slope.py <corpus lean directory> <proof parts> <output file>

The output is: a header; the corpus's definition of the shortcut map with its
two unfolding lemmas; its definition of a divergent orbit; the whole body of
its statement file of L527, from `namespace Collatz.L527` to
`end Collatz.L527`, verbatim; and then the proof parts, a comma-separated list
of files, in order.

This is the record of how `assets/Slope.lean` and the first part of
`assets/Joined.lean` were put together: which text is copied from the corpus's
Lean tree, and in what order. The proof parts are not kept as separate files;
their text is in the assembled files. The evidence program does not run this
script.
"""

from __future__ import annotations

import sys
from pathlib import Path

HEADER = '''import Mathlib

/-!
An admissible slope at most 7/3 gives the formal statement of L527.

This file is a side project compiled on the Lean version of an outside
development; it is not part of the corpus's Lean tree. Its first part is
copied from that tree, verbatim: the shortcut map with its two unfolding
lemmas (`lean/Collatz/Core/Maps.lean`), the definition of a divergent orbit
(`lean/Collatz/SpinePotential/L529_NoDivergentOrbit/Statement.lean`) and the
whole of `lean/Collatz/SpinePotential/L527_G1TowerKill/Statement.lean`. Its
second part, the namespace `Reduction`, is the proof.
-/

'''


def block(path: str, first: str, last: str) -> str:
    """Return the lines of a file from the line starting with `first` through the line equal to `last`."""
    with open(path) as handle:
        lines = handle.read().split('\n')
    starts = [i for i, line in enumerate(lines) if line.startswith(first)]
    if len(starts) != 1:
        raise ValueError(f'{path}: {len(starts)} lines start with {first!r}')
    end = starts[0]
    while lines[end] != last:
        end += 1
    return '\n'.join(lines[starts[0] : end + 1])


def paragraph(path: str, first: str) -> str:
    """Return the lines from the line starting with `first` to the next blank line."""
    with open(path) as handle:
        lines = handle.read().split('\n')
    starts = [i for i, line in enumerate(lines) if line.startswith(first)]
    if len(starts) != 1:
        raise ValueError(f'{path}: {len(starts)} lines start with {first!r}')
    end = starts[0]
    while end < len(lines) and lines[end].strip():
        end += 1
    return '\n'.join(lines[starts[0] : end])


def main() -> int:
    """Write the assembled file and report its number of lines."""
    corpus, part, output = sys.argv[1].rstrip('/'), sys.argv[2], sys.argv[3]
    maps = f'{corpus}/Collatz/Core/Maps.lean'
    l529 = f'{corpus}/Collatz/SpinePotential/L529_NoDivergentOrbit/Statement.lean'
    l527 = f'{corpus}/Collatz/SpinePotential/L527_G1TowerKill/Statement.lean'
    pieces = [
        HEADER,
        '/-! ### Copied from the corpus -/\n',
        'namespace Collatz\n',
        paragraph(maps, 'def collatzT '),
        '',
        paragraph(maps, 'theorem collatzT_of_even '),
        '',
        paragraph(maps, 'theorem collatzT_of_odd '),
        '',
        'end Collatz\n',
        'namespace Collatz.L529\n',
        paragraph(l529, 'def DivergentOrbit '),
        '',
        'end Collatz.L529\n',
        block(l527, 'namespace Collatz.L527', 'end Collatz.L527'),
        '',
    ]
    for name in part.split(','):
        pieces.append(Path(name).read_text(encoding='utf-8').rstrip('\n'))
    text = '\n'.join(pieces)
    Path(output).write_text(text, encoding='utf-8')
    print(f'{len(text.splitlines())} lines written')
    return 0


if __name__ == '__main__':
    sys.exit(main())
