"""Finite signed-height and raw-form diagnostics for general P5 boundaries.

Reconstructs the complete a=40806 seed and accepted future; checks the
primitive forms on it and their pullback through its whole past. Replays
three modular-only residual occurrences and nine separate integer
control histories. Checks raw affine content on all 2046 words of one
through ten blocks and tests small degree-two relations on a 512-bit
Thue--Morse seed truncation. Only exact arithmetic is used. No output
files, parameter census, asymptotic estimate or infinite realizer.
"""

from tools import Checker, evidence_parser
from util import diagnostics


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    for name, run in (
        ('full signed fixture and complete past cost', diagnostics.signed_test),
        ('three modular residual occurrences', diagnostics.modular_test),
        ('nine separate ordinary integer controls', diagnostics.fixture_controls),
        ('raw norm and finite formal-word test', diagnostics.norm_and_tm),
    ):
        try:
            result = run()
            checker.check(name, bool(result))
        except Exception as error:
            checker.check(name, False, f'{type(error).__name__}: {error}')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
