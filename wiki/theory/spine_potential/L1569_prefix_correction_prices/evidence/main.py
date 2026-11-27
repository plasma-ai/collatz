"""Check L1569's conductors, complete correction prices and source controls.

Run from the repository root with uv run --no-sync python and this path.
Exact integers/fractions; deterministic finite panels, normally under five
seconds. The only mathematical code dependency is the retained L1568
polynomial/source evidence. No private input or external package is needed.
Checks finite scopes only; the written proof supplies the unbounded claims.
"""

from pathlib import Path
import sys

from tools import evidence_parser

sys.path.insert(0, str(Path(__file__).resolve().parent / 'util'))
import prefix_compression as formal
import value_compression as evaluated


def main() -> int:
    evidence_parser(__doc__ or '', quick=False).parse_args()
    first = formal.run()
    second = evaluated.run()
    print(f'Exact literal conductors: {len(first["literal_cases"])}')
    print(f'Formal correction minors: {len(first["rows"])}')
    print(f'Evaluated congruence panels: {len(second["records"])}')
    print(f'Inadmissible positive-source panels: {len(second["nonadmissible_sources"])}')
    return max(formal.CHECKER.finish(), formal.c.CHECKER.finish())


if __name__ == '__main__':
    raise SystemExit(main())
