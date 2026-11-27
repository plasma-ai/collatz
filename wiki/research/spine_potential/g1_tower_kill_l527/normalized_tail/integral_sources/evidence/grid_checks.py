"""Reconstruct the finite grid tests; exact matrices and modular evaluation.

This module is called by main.py. It also runs alone for targeted verification.
The retained specification lists exact input cases and claimed V,H values;
every polynomial and its primitive normalization are recomputed.
"""

import json
import sys
from pathlib import Path

from tools import evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))
sys.path.append(str(HERE.parents[1] / 'pade_images/evidence/util'))

from checks import CHECKER, require
from hgrid import pencil, vp
from residue import residue
from grid_shift import pencil_shift
from grid_offset import run as offset_run
from cyclotomic_jets import run as jet_run


def evaluated(poly, h):
    height = sum(map(abs, poly)).bit_length()
    precision = max(1024, 2 * height + 512)
    modulus = 1 << precision
    bank = residue(3, 1, 1, h, precision)
    value = 0
    for coefficient in reversed(poly):
        value = (value * bank + coefficient) % modulus
    require(value != 0, 'grid value order lies inside retained precision')
    return vp(value, 2), height


def run(quick=False):
    cases = json.loads((HERE / 'assets/grid_cases.json').read_text())
    require(
        set(cases) == {'uniform', 'steps', 'shifts', 'offsets'}, 'grid input families'
    )
    results = []
    for family, records in cases.items():
        for record in records[:1] if quick else records:
            n, h = record['n'], record.get('h', 4)
            if family == 'offsets':
                result = offset_run(n, record['eps'], h)
                value, height = result['V'], result['H']
            else:
                if family == 'shifts':
                    poly = pencil_shift(n, 3, 1, 1, h, record['shift'])
                else:
                    built = pencil(
                        n, 3, 1, 1, h, record.get('ra', 1), record.get('cc', h)
                    )
                    require(
                        built is not None, 'specified mixed-grid matrix nonsingular'
                    )
                    poly = built[0]
                value, height = evaluated(poly, h)
            require(
                (value, height) == (record['V'], record['H']),
                f'exact primitive grid value and height: {family}, {record}',
            )
            results.append(dict(family=family, **record))
            print(f'grid {family}: h={h}, n={n}, V-H={value - height}', flush=True)
    jets = (
        (4, 16, 2),
        (4, 24, 3),
        (4, 24, 4),
        (4, 24, 6),
        (4, 24, 7),
        (4, 32, 3),
        (4, 32, 4),
        (4, 48, 7),
        (3, 24, 3),
        (3, 30, 2),
        (5, 35, 7),
        (1, 16, 2),
    )
    orders = (26, 36, 24, 12, 10, 73, 48, 60, 39, 108, 28, 32)
    checked = []
    for spec, expected in (
        list(zip(jets, orders, strict=True))[:1]
        if quick
        else zip(jets, orders, strict=True)
    ):
        result = jet_run(*spec, precision=max(140, expected + 20))
        require(
            result['orders'] == [expected] * 3, 'all three confluent specializations'
        )
        checked.append(result)
    return dict(grids=results, jets=checked)


if __name__ == '__main__':
    arguments = evidence_parser(__doc__).parse_args()
    sys.set_int_max_str_digits(0)
    run(arguments.quick)
    raise SystemExit(CHECKER.finish())
