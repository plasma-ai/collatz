"""Recompute exact sign-cut evidence; no cached success input is consumed.

Full scope: native controls and 2520 parity cells; adjacent recursion through
j=43 and exact GMP comparison through j=14; all L576 two-seam configurations
j=4..8; L717 K<=16 with h,h'<=16; fixed-block formulas and two unbounded-family
residue classifications checked through n=257; a common-gcd cancellation
repair; complete small positive necklace cells until the retained prime
counterexample. The infinite statements are proved in the accompanying prose.

Dependencies: repository tools, gmpy2, sympy. Run from the repository root
with `uv run --no-sync python <owner>/evidence/main.py`. Single threaded;
expected to finish in a few minutes below 2 GiB. Writes only evidence/output/.
All obligations remain active under python -O. A reduced run is not provided.
"""

from __future__ import annotations

import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / 'util'))

from census import run as census_run
from checking import CHECKER, OUTPUT, require
from construction import run as construction_run
from search import finite_one_defect, finite_two_defects
from sign_cut import controls, ladder
from validation import validate_sparse, validate_witnesses

from tools import evidence_parser


def save(name, data):
    (OUTPUT / (name + '.json')).write_text(json.dumps(data, indent=2) + '\n')


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    OUTPUT.mkdir(parents=True, exist_ok=True)
    started = time.monotonic()
    native = controls()
    require(native['parity_cells'] == 2520)
    save('controls', native)
    adjacent = ladder()
    require(
        [adjacent[-1][key] for key in ('J_rho_prev_rho', 'J_D_prev_D', 'J_D_rho')]
        == [-1, 1, -1]
    )
    save('ladder', adjacent)
    checks = validate_sparse()
    require(checks == 19104, ('sparse direct comparison domain', checks))
    print('direct sparse-update comparisons:', checks, flush=True)
    two = finite_two_defects()
    expected = [
        (92, 172),
        (1131, 2149),
        (1895, 3617),
        (63926, 122734),
        (302303, 580817),
    ]
    for row, (valid, invalid) in zip(two['levels'], expected):
        counts = row['counts']
        require(counts['valid'] == counts['valid_rejected'] == valid)
        require(
            counts['formal_invalid'] == counts['formal_invalid_rejected'] == invalid
        )
        require(not row['passing_witnesses'])
    save('two', two)
    one = finite_one_defect()
    require(
        one['counts']
        == {
            'plus': 76947,
            'plus_rejected': 76733,
            'plus_passes': 214,
            'minus': 2893,
            'minus_rejected': 2891,
            'minus_passes': 2,
        }
    )
    require(len(one['passing_examples']) == 216)
    require(
        [one['by_K'][k].get('plus_passes', 0) for k in range(2, 17)]
        == [112, 83, 13, 6] + [0] * 11
    )
    minus = [row for row in one['passing_examples'] if row['category'] == 'minus']
    require(
        [tuple(row['word']) for row in minus]
        == [(1, 1, 1, 2, 1, 1, 4), (1, 1, 4, 1, 1, 1, 2)]
    )
    save('one', one)
    construction = construction_run()
    require(construction['general_formula_checks'] == 445)
    require(len(construction['family']) == 257)
    require(len(construction['corner_family']) == 256)
    exceptional = [
        row for row in construction['family'] if row['n'] >= 2 and row['n'] % 12 == 5
    ]
    require(len(exceptional) == 22)
    require(sum(row['shift_prefix_by_C']['pass'] for row in exceptional) == 16)
    require(all(row['deflated_same_cut']['pass'] for row in exceptional))
    for row in exceptional:
        failure = row['any_cut_first_failure']
        require(failure is not None, ('internal rejection', row['n']))
        require(failure['cut'][1] == 1 and 0 <= failure['cut'][0] <= 4)
    require(
        sum(r['deflated_pass'] for r in construction['L717_survivor_repairs']) == 209
    )
    save('construction_repair', construction)
    census = census_run()
    require(len(census['cells']) == 40)
    require((census['stop']['K'], census['stop']['A']) == (5, 12))
    require(
        census['stop']['counts']
        == {
            'necklaces': 66,
            'not_oddrad_saturated': 66,
            'not_oddrad_saturated_passes': 1,
        }
    )
    save('census', census)
    save('prime_witnesses', validate_witnesses())
    print('elapsed seconds:', round(time.monotonic() - started, 3), flush=True)
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
