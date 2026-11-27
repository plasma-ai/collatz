"""Exact author evidence for arithmetic of closed return codes.

Checks finite guards, native controls, TM product identities, q-binomial
forms, denominator degrees, evaluated nonzero valuations, unchanged-source
window inequalities, and the specified failed primitive Padé margins.
All arithmetic is integer or Fraction; the irregular code is retained in
assets/pade_witnesses.json. No cached result is an input. Default and --quick
run the same suite, normally under a minute. The universal exclusions rest
on the mathematical proofs, not these finite checks. Run from the repository
root with uv run --no-sync python and this script's path.
"""

from util import adaptive, paired, positive, structured, windows
from util.common import bind

from tools import Checker, evidence_parser


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker(quiet=True)
    bind(checker)
    for module in (structured, adaptive, paired, windows, positive):
        module.run_suite()
        print(module.__name__ + ": exact finite checks completed")
    print(
        "Scope: author finite checks; no all-code, convergence or occupation theorem."
    )
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
