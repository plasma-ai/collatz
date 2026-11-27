"""Author evidence for cyclic factors, denominator shadows and literal carries.

From the repository root:
uv run --no-sync python -O
wiki/research/g0_cycles/shared_integer_values/residual_shadows/evidence/main.py

Exact integers, fractions and python-flint; no external data or cached success.
Default checks all retained witnesses, the 20 cofactor records and six zero-block
sources; allow several minutes. --quick omits those two finite grids, retaining
every claim's decisive witnesses, controls and large modular power certificates.
Finite checks do not establish a uniform strict supplier or independent review.
"""

from util.checks import (
    carry_checks,
    coupled_checks,
    family_checks,
    finite_grids,
    rotation_and_controls,
    zero_blocks,
)

from tools import Checker, evidence_parser


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    checks = [
        ('all-phase ramification and physical controls', rotation_and_controls),
        ('literal logarithm family and exact residual bound', family_checks),
        ('two-state prime powers and maximal exact common factors', coupled_checks),
        ('finite persistent carry and actual least closed odometer', carry_checks),
        ('zero-block derivative identity and normalization witness', zero_blocks),
    ]
    if args.quick:
        print('REDUCED COVERAGE: 20 cofactor records and six-source grid omitted.', flush=True)
    else:
        checks.append(('complete retained cofactor and zero-block grids', finite_grids))
    for name, run in checks:
        print('CHECK:', name, flush=True)
        try:
            run()
            checker.check(name, True)
        except (ValueError, ArithmeticError, OSError) as error:
            checker.check(name, False, str(error))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
