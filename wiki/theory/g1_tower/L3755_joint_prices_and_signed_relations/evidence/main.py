"""Exact evidence for L3755--L3757; no numerical integration.

From the repository root:
uv run --no-sync python -O wiki/theory/g1_tower/L3755_joint_prices_and_signed_relations/evidence/main.py

Default and --quick have the same finite coverage. Uses Python integers,
Fractions, and SymPy for exact lattice ranks and small factorizations.
NumPy/SciPy are imported by a shared module but no numerical price or
floating-point bound is consumed. Typical runtime is a few seconds.
Outputs are disposable JSON under ignored output/. The proofs, not these
finite examples, establish the universal identities and limit statements.
"""

import json
from pathlib import Path

from tools import Checker, evidence_parser
from util import concentration, frozen, ranks, relations


def main():
    evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    data = relations.main()
    expected = {
        54: (0, 0), 56: (0, 0), 59: (0, 0), 63: (0, 0),
        64: (0, 0), 65: (0, 288), 66: (0, 0), 68: (0, 0),
        70: (0, 18), 80: (300, 411894), 94: (1728, 3427116),
    }
    actual = {
        row['start']: tuple(x['defect'] for x in row['moments'])
        for row in data['orbit_rows'] if row['n'] == 27
    }
    check.check('complete source-27 mixed moments and coverage', actual == expected)
    row65 = next(r for r in data['orbit_rows'] if r['n'] == 27 and r['start'] == 65)
    check.check('positive cubic example has order one', row65['fibre_order'] == 1)
    signed = frozen.main()
    check.check(
        'rational signed certificates, including the complete actual prefix',
        [r['sign'] for r in signed['weak_signs']] == ['negative', 'positive', 'positive'],
    )
    check.check('complete frozen identities on four sources', len(signed['frozen_identities']) == 4)
    asset = Path(__file__).resolve().parents[2] / 'L3751_deep_return_positive_cost/evidence/assets/source.json'
    witness = json.loads(asset.read_text())
    x, seen, t = int(witness['n']), {}, 0
    while x not in seen and t <= 1866:
        seen[x] = t
        x = (3 * x + 1) // 2 if x % 2 else x // 2
        t += 1
    check.check(
        'retained deep witness is eventually periodic, not an infinite-tail example',
        x in seen and seen[x] == witness['preperiod'] == 1864
        and t - seen[x] == witness['period'] == 2,
    )
    check.check('ten complete phase-kernel polynomial trials', concentration.main())
    arithmetic = ranks.main()
    census = next(r for r in arithmetic['rank_census'] if r['n'] == 27)
    check.check(
        'rank birth without a new prime',
        any(r['time'] == 33 and r['head'] == 320 and r['previous_rank'] == 10
            for r in census['rank_growth_without_new_prime']),
    )
    deep = next(r for r in arithmetic['deep_family'] if r['D'] == 5)
    check.check(
        'deep source-41 complete covariance energies',
        [r['energy'] for r in deep['complete_trials']] == ['10/3', '120/23', '407/61'],
    )
    check.check(
        'finite family coverage and all periodic full-energy controls',
        len(arithmetic['deep_family']) == 5
        and len(arithmetic['smooth_preheads']) == 5
        and len(arithmetic['periodic_controls']) == 9,
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
