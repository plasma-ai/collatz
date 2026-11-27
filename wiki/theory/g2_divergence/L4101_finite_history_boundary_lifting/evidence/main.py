"""Finite evidence for rooted P5 boundary realization.

Checks the three named integer histories, coefficient residue sets, all
thirteen rational interval margins, 728 simultaneous all-class constructions,
1440 arbitrary-prefix constructions (147 literal histories), and 124
last-three constructions with the fixed-m failure. No large exponential
endpoint is materialized except in the explicitly bounded literal tests.
Standard library plus the repository harness; no files are written. The
universal theorem rests on the proof, not these finite ranges.
"""

from tools import Checker, evidence_parser
from util import all_classes, benchmarks, last_three, prefix


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    for name, run in (
        ('literal roots and residue coverage', benchmarks.run),
        ('all 26 boundary classes with finite futures', all_classes.run),
        ('arbitrary-prefix narrow-tail realization', prefix.run),
        ('last-three realization and fixed-m obstruction', last_three.run),
    ):
        try:
            result = run()
            checker.check(name, bool(result), str(result))
        except Exception as error:
            checker.check(name, False, f'{type(error).__name__}: {error}')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
