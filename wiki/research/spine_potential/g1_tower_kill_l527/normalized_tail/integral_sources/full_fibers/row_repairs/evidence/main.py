"""Finite exact checks of cumulative transport, paid tails and repetitions.

Run with uv run --no-sync python followed by this path. The full domain is
specified in _index.md. --quick reduces the degrees and repetition horizon.
All obligations remain active under python -O. Integer and rational arithmetic
uses the installed python-flint dependency. Outputs are disposable diagnostics;
no cached success is read and no cofinal estimate follows from these checks.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

from tools import evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / 'evidence/util'))
import boundary
from checks import CHECKER, require

sys.path.insert(0, str(HERE / 'util'))
import cumulative
import repetitions
import tails


def exceptional_control():
    """One exposed literal counterexample; no discovery search is required."""
    from flint import fmpq_poly

    A = [1, 0, -2, 0, 4, 0, -10]
    B = [1, 0, -2, 0, 4, 0, -12]
    gaps = [6, 2, 4, 4, 3, 3, 2, 5]
    c = [0] * 80
    p = j = 0
    while p < len(c):
        c[p] = 2**j
        p += gaps[j] if j < len(gaps) else 2 + j - len(gaps)
        j += 1
    residual = boundary.conv(B, c, len(c))
    for j, a in enumerate(A):
        residual[j] -= a
    require(not any(residual[:14]), 'exceptional contact through degree thirteen')
    require(residual[14] == -64, 'first nonzero coefficient at degree fourteen')
    require(fmpq_poly(A).gcd(fmpq_poly(B)).degree() == 0, 'coprime exceptional pair')
    rec = boundary.pair_record(B, c, 6, 14, 2, (0, 0, 2, [0], None))
    require(rec['image'] == [-999, 68], 'positive nonintegral root 68/999')
    require(int(rec['gcd']) == 1, 'primitive exceptional image')
    require(int(rec['raw_cost']) == 34861, 'complete exceptional graph price')
    return rec


def run(quick):
    out = {'exceptional_control': exceptional_control()}
    out['cumulative'] = [
        cumulative.case(kind, degree, anchor)
        for degree in ((16,) if quick else (16, 32))
        for kind, anchor in [
            ('thue', 0),
            ('shallow', 0),
            ('shallow', 8),
            ('shallow', 9),
            ('control', 0),
            ('seed7', 0),
        ]
    ]
    print(
        'Cumulative bijection, full price, Gram/Smith data and roots checked.',
        flush=True,
    )
    out['tails'] = []
    for kind in ('thue', 'critical', 'control', 'seed7'):
        for degree in (16,) if quick else (16, 32, 64):
            rec = tails.first_rows(kind, degree)
            if kind in ('thue', 'critical'):
                first = rec['selected'][0]
                require(
                    first['slope_nonroot'], 'actual-slope tail bound passes literal row'
                )
                require(
                    not first['shifted_nonroot'], 'unit tail bound fails literal row'
                )
            elif kind == 'control':
                first = rec['selected'][0]
                require(first['root'] == '8', 'fixed-bank control keeps root eight')
                require(
                    not first['slope_nonroot'], 'tail bound retains admissible root'
                )
            else:
                require(
                    rec['image_rank'] == 1, 'seed-seven source keeps rank-one image'
                )
            out['tails'].append(rec)
    print('Paid odd lifts and certified real tails checked.', flush=True)
    out['functional_controls'] = repetitions.identities()
    out['truncations'] = [
        repetitions.truncation(thue, m)
        for thue in (False, True)
        for m in ((8,) if quick else (4, 8, 16, 32))
    ]
    out['repetitions'] = [
        repetitions.repeat_test(kind, 600 if quick else 1800)
        for kind in ('thue', 'slow_thue', 'plateau', 'shallow', 'stages')
    ]
    print(
        'Fully paid repetitions, finite-horizon positions and cyclic roots checked.',
        flush=True,
    )
    return out


def main():
    args = evidence_parser(__doc__).parse_args()
    sys.set_int_max_str_digits(0)
    if args.quick:
        print('QUICK: degree 16 and 600 parity steps only.', flush=True)
    data = run(args.quick)
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    (output / ('quick.json' if args.quick else 'full.json')).write_text(
        json.dumps(data, indent=2) + '\n'
    )
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
