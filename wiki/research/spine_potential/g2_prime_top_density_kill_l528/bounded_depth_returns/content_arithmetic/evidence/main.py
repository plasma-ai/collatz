"""Exact finite evidence for L1020--L1022 and supporting P5 content structure.

From the repository root run ``uv run --no-sync python`` followed by this path.
The full deterministic check uses integer arithmetic and the standard library,
plus the shared tools Checker/evidence_parser harness. It writes no files and
normally completes within two minutes in one process. It checks complementary
deposits and seed congruences, literal deep-return endpoints, control cycles,
signed dependency-graph rank, hierarchy constants, preperiod content and finite
mechanical words. The infinite claims rest on the written proofs, not samples.
"""

from tools import Checker, evidence_parser
from util import complement, content_split, deep_returns, p5, thresholds
from util.obligations import require


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    groups = (
        ('complementary forms and signed graph rank', complement.run),
        ('deep integer returns and all three cycle controls', deep_returns.run),
        ('hierarchy and original-seed constants', thresholds.run),
        ('preperiod content and primitive-period family', content_split.run),
        ('inverse transitions and mechanical words', p5.run),
    )
    for name, check in groups:
        try:
            result = check()
            require(bool(result), 'finite check returns its coverage')
            checker.check(name, True)
        except Exception as error:
            checker.check(name, False, f'{type(error).__name__}: {error}')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
