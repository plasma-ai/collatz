"""Exact evidence for signed sums, winding divisors and lattice reductions.

Run from the repository root:
uv run --no-sync python wiki/research/g0_cycles/global_large_reversal_returns/signed_sum_lattice/evidence/main.py

Full deterministic suite; no quick subset. Exact Python integers and Fraction.
Checks six retained local words with both ordinary trajectories, a finite-residue
obstruction, two H37 rational families, H31 short certificates conditional on
L2002, the forcing-59 winding families, literal control cycles, and all ordinary
cycles in the bounded forcing-59 component. Expected runtime under one minute.
No arbitrary-height graph classification or unit-forcing exclusion is claimed.
"""

from pathlib import Path
import json
import sys
from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    from checking import CHECKER, require
    import local_cost
    import winding
    import paired
    import alternating
    import component

    summary = Checker()
    try:
        rows = json.loads((HERE / 'assets' / 'local_cost_words.json').read_text())
        require(len(rows) == 6, 'six local witnesses')
        require(
            {(r['H'], r['power']) for r in rows}
            == {(h, j) for h in (11, 47) for j in (0, 1, 2)},
            'local witness domain',
        )
        expected = {
            (11, 0): (49, 95, 438379, 1),
            (11, 1): (133, 234, 20361215, 1),
            (11, 2): (213, 365, 50419327, 1),
            (47, 0): (171, 334, 22600798096547830783, 1),
            (47, 1): (520, 920, 174614945937520315361716994543, 1),
            (47, 2): (
                1349,
                2304,
                215926845380509121201048798382523597978071245631559,
                1,
            ),
        }
        for row in rows:
            require(
                all(isinstance(e, int) and e >= 1 for e in row['word']),
                'positive exponents',
            )
            require(row['word'][-1] == row['H'] + 1, 'final reversal threshold')
            require(
                (len(row['word']), sum(row['word']), row['u'], row['v'])
                == expected[row['H'], row['power']],
                'exact counterexample table',
            )
            local_cost.local_witness(row)
        summary.check(
            'six exact local potential failures and ordinary integer lifts', True
        )
        local_cost.congruence_control()
        summary.check('finite-residue negative-cost cycle and local lifts', True)
        local_cost.height31()
        winding.height31()
        summary.check(
            'two short H31 certificates, conditional on L2002 classification', True
        )
        paired.minimum_obstruction()
        alternating.test()
        summary.check(
            'paired signed identity and two exact rational obstructions at H37', True
        )
        winding.control59()
        winding.signed_local_edges()
        summary.check(
            'winding families, signed local reversals and literal controls', True
        )
        component.certify(2, 59)
        summary.check(
            'full forcing-59 component: 134250 states, 44520 edges, one odd cycle', True
        )
        summary.check('all explicit arithmetic obligations', CHECKER.passed)
    except Exception as exc:
        summary.check('exact evidence completed', False, repr(exc))
    return summary.finish()


if __name__ == '__main__':
    raise SystemExit(main())
