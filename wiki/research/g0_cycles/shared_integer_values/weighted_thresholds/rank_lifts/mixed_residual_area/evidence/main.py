"""Exact finite evidence for mixed residual area and its propagation gap.

From the repository root:
uv run --no-sync python -B wiki/research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/mixed_residual_area/evidence/main.py

Reconstructs 17 sources and 94 dyadic states, checks the Gram identity,
literal controls, twelve-digit normal form and exact sign counterexamples,
and replays the three bounded probes specified in evidence/_index.md.
Uses standard-library exact arithmetic, tools.Checker and the retained
rank-lift arithmetic helper. No private inputs or success caches are read.
Normally takes a few minutes and less than 4 GiB. Finite checks neither
prove universal propagation nor independently review the initial proof.
"""

from util import area, families, ledger, offsets, word_search

from tools import Checker, evidence_parser


def main() -> int:
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker()
    try:
        data = ledger.main()
        check.check('literal sources and both full forcing refinement orders', True)
        area.main(data)
        check.check('exact area identities, controls and deciding counterexamples', True)
        word_search.main()
        check.check('specified bounded composition domain', True)
        families.main()
        check.check('specified structured word families', True)
        offsets.main()
        check.check('specified low-denominator discovery and exact cycle tests', True)
    except (ValueError, TypeError, KeyError, IndexError, OSError, ZeroDivisionError) as exc:
        check.check('finite evidence obligation', False, str(exc))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
