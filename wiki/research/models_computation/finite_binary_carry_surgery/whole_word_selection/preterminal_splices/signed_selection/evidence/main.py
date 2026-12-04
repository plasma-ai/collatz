"""Check signed splice normalization, seed-cost bounds and exact native failures.

From the repository root:
  uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/evidence/main.py

Inputs: exact words and integers in util/; all 1 <= x < 2^21 for offset 149;
all 1533 primitive source/target cuts there; all declared finite control
signatures, source-only prefix families and offset-71 seed candidates.
Arithmetic: integers, Fraction and symbolic modular powers. Dependencies:
standard library, SymPy and the repository Checker. Expected runtime: under
30 seconds. The full check is the default, without a reduced quick mode.
Limits: author evidence only; no unit-source supplier, independent review,
or verification of L9583's imported effective measure. No huge seed is
expanded and no cache or private input is read. No output files are needed.
"""

from contextlib import redirect_stdout
from io import StringIO

from tools import Checker, evidence_parser
from util import arithmetic, fixtures, separation


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    checks = (
        (
            "full-modulus algebra, complete control signatures and all-r bases",
            arithmetic.main,
        ),
        ("arbitrary terminating endpoint certificates", fixtures.arbitrary_endpoints),
        ("complete capped source-only joins", fixtures.source_only_join),
        ("offset-71 separation with uncapped tails", separation.main),
        ("cost tail bases and maximum-cut controls", fixtures.cost_bases_and_controls),
        (
            "offset-149 graph, every cut and symbolic minimum seed",
            fixtures.long_native_certificate,
        ),
    )
    for label, check in checks:
        try:
            with redirect_stdout(StringIO()):
                check()
        except Exception as exc:
            checker.check(f"{label}: {exc}", False)
        else:
            checker.check(label, True)
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
