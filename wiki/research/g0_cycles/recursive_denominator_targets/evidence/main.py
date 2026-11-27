"""Replay exact witnesses, recursions, signed tails and the four-run remainder.

Run from the repository root with:
uv run --no-sync python -O wiki/research/g0_cycles/recursive_denominator_targets/evidence/main.py

Uses Python integers/Fractions and the installed tools.Checker only. Full mode
includes every K<450000 in the four-run reduction; allow several minutes and
less than 4 GiB. --quick omits that reduction, and proves no four-run exclusion.
Finite witnesses do not establish the open ordinary-source selector.
"""

from tools import Checker, evidence_parser

from util.four_runs import check_four_runs
from util.recursions import check_groups, check_long
from util.resonant import resonant
from util.extensions import check_extensions
from util.size_supplement import check_size_supplement
from util.witnesses import check_controls, check_exchange_formal, check_targets, check_tails, check_limitations


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    stages = [
        ('native controls and boundary', check_controls),
        ('isolated-one exchange and formal obstruction', check_exchange_formal),
        ('206 full-gcd targets and complete prime-power transport', check_targets),
        ('unbounded long-run formulas: finite literal replay', check_long),
        ('group recursions and source-conditioned normalizer: finite replay', check_groups),
        ('signed-tail constructors on all 206 sources and residual presentations', check_tails),
        ('rational counterexamples and their restricted scope', check_limitations),
        ('supplementary resonant A/B necklaces', resonant),
        ('source quotient bounds, literal dictionaries and exact supplier failures', check_extensions),
        ('complete divisor-conditioned 29-letter cell and large zero-pulse witness', check_size_supplement),
    ]
    if not args.quick:
        stages.append(('complete four-run finite remainder', check_four_runs))
    else:
        print('REDUCED COVERAGE: four-run finite reduction omitted', flush=True)
    for name, run in stages:
        print('Checking:', name, flush=True)
        try:
            run()
        except Exception as exc:
            checker.check(name, False, repr(exc))
        else:
            checker.check(name, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
