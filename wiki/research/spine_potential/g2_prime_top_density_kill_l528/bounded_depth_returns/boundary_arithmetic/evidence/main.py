"""Exact finite evidence for dense P5 boundaries and runwise bounds.

The default runs the complete parameter cover through 10**19, algebraic
specialization checks, literal histories and control counterexamples.
Only the standard library and the shared tools harness are needed. This
single-process check writes no files and does not verify the published
Bugeaud--Laurent proof. Every finite-cover obligation is recomputed.
"""

from tools import Checker, evidence_parser
from util import cover, dense, failures, runwise
from util.core import need


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    for name, check in (
        ("dense boundary histories and parameter lifts", dense.run),
        ("runwise identities and rational constants", runwise.run),
        ("control cycles and failed separators", failures.run),
        ("complete finite parameter cover through 10**19", cover.run),
    ):
        try:
            result = check()
            need(bool(result), "nonempty check coverage")
            checker.check(name, True)
        except Exception as error:
            checker.check(name, False, f"{type(error).__name__}: {error}")
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
