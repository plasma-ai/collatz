"""Reproduce the sparse-support, finite-automaton and carry-elimination first tests.

Scope: unordered 3x3 row-NZ binary supports with irreducible union, no
positive product and at least two used columns per letter; all row-NZ
ternary supports; 296 strongly connected labeled three-state DFAs with
prefix integers 1..255 and periods 2..6; six specified positive carry
support tuples. Boolean/integer/rational arithmetic, exact symbolic
elimination, and Z3 QF_LRA. UNKNOWN fails. Runtime: about one minute.
These finite checks do not prove a general matrix or automaton theorem.
"""

from __future__ import annotations

import json
from pathlib import Path

from util import automata, elimination, supports

from tools import Checker, evidence_parser


def main() -> int:
    """Run every retained finite check and write disposable reconstructed data."""
    evidence_parser(__doc__ or '', quick=False).parse_args()
    check = Checker(quiet=True)
    data = {
        'supports': supports.census(check),
        'automata': automata.verify(check),
        'elimination': elimination.verify(check),
    }
    assets = Path(__file__).resolve().parent / 'assets'
    retained = json.loads((assets / 'support_frontier.json').read_text())
    reconstructed = json.loads(json.dumps(data['supports']))
    check.check(
        'retained support frontier is the complete census', retained == reconstructed
    )
    output = Path(__file__).resolve().parent / 'output'
    output.mkdir(exist_ok=True)
    for name, value in data.items():
        (output / f'{name}.json').write_text(json.dumps(value, indent=2) + '\n')
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
