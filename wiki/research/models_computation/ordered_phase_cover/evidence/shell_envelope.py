# evidence: entry
"""Exact finite evidence for the shell-envelope implication and its obstructions.

Run with uv run --no-sync python followed by this repository-relative path.
Default recomputes all native classes and shells in 16 explicitly listed cells,
including the consecutive-upper-convergent nonmonotonicity witness; the finite
H8 comparisons; 35700 cardinality configurations; 1275 backward branches;
370 shell-weight checks; the retained taller-alphabet counts; exact common-height
failure; native control cycles and both complete long proper-denominator words.
Integers and fractions decide all checks. Decimal output is display only.
Inputs and helpers live beside this file. Expected runtime: about three minutes.
--quick omits the three largest shell cells and does not warrant the
upper-convergent counterexample. Neither mode proves H8, the uniform count,
all-height exclusion, or L526. The conditional implication has a separate proof.
"""
from tools import Checker, evidence_parser
from util.shell_envelope import tests


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    for name, run in tests(args.quick):
        try:
            run()
        except Exception as exc:
            checker.check(name, False, f'{type(exc).__name__}: {exc}')
        else:
            checker.check(name, True)
    if args.quick:
        print('QUICK: three largest shell cells omitted; no upper-convergent warrant.')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
