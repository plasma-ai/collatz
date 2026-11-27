"""Exact evidence for L5497 paired recursive guards.

Uses Python integers/Fraction and the repository Checker. Checks four
decreasing G returns, complete stated successor formulas, g=3..60,
234 actual original parameter instances, both counterexamples and native
control cycles. Tests prospective expansive ordered affine G returns
through length24 by exact word constants. Expected runtime: a few seconds;
peak memory below1 GiB. No external data or theorem is used. Universal
claims require the owning proof; these finite checks give no global coverage.
"""
from tools import Checker, evidence_parser
from util import paired_guards, word_constants


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker(quiet=True)

    def check(ok, name):
        if not checker.check(name, bool(ok)):
            raise RuntimeError(name)

    paired_guards.run(check)
    word_constants.run(check)
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
