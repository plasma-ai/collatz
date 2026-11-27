"""Rebuild complete pencils, singular exceptions and paid operator repairs.

Exact Python/python-flint arithmetic. Parameters and expected integer norm
intervals are in assets/parameters.json. Every polynomial, coefficient gcd
and source value is rebuilt, then replayed using literal shortcut letters.
Also checks 21 complete Schur remainders, the 45 optimal exponent pairs,
the uniform price in exact integer units, and the sign/multiplier controls.
Default covers all retained parameters, normally a few minutes.
--quick restricts the paid-operator grid to N<=4, retaining both singular
exceptions and every Schur test. All checks survive python -O.
No finite check establishes an infinite content estimate or L527.
Run: uv run --no-sync python wiki/theory/g1_tower/L3981_two_prime_complete_price/evidence/main.py
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

from tools import evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))
import digit_price as dp
import prime_faces as pf
from verification import expected, replay, two_prime_bill


def main():
    args = evidence_parser(__doc__).parse_args()
    data = json.loads((HERE / 'assets/parameters.json').read_text())
    cache, records = {}, []

    def get(parameters):
        key = tuple(parameters)
        if key not in cache:
            cache[key] = dp.run(*key)
            print(f'checked complete pencil {key}', flush=True)
        return cache[key]

    for group in data.values():
        for spec in group:
            if args.quick and spec['args'][0] > 4:
                continue
            row = get(spec['args'])
            expected(row, spec)
            records.append(row)
    # Independent-prime and singular-face tests are rebuilt, never read from
    # an earlier success transcript.
    for n, a, p, ell in (
        (2, 1, -37, 31),
        (4, 1, -37, 31),
        (4, 1, -43, 30),
        (6, 5, -40, 32),
        (10, 8, -40, 32),
    ):
        records.append(get((n, 1, a, p, ell, 0)))
    bills = []
    for row in cache.values():
        if (
            row['b'] == 1
            and row['a'] >= 1
            and isinstance(row['p'], int)
            and row['p'] < 0
            and row['ell'] > 0
            and row['gamma'] == 0
        ):
            bills.append(two_prime_bill(row))
        if (row['b'], row['p'], row['ell'], row['gamma']) != (1, -40, 32, 0):
            continue
        n, a = row['N'], row['a']
        w = int(pf.det_word(a - 1, n - 2)) if a >= 1 else 0
        baseline = -53 * n * (a + n - 1) + 16 * n * n + (16 * a - 54) * n + 57 - 26 * a
        if w and dp.sh.valuation(w, 3) < 10:
            dp.check(
                row['k3'] == baseline + dp.sh.valuation(w, 3),
                'conditional full ternary coefficient face',
            )
        if (a, n) in ((5, 6), (8, 10)):
            dp.check(w == 0, 'singular residual witness')
            dp.check(
                row['k3'] - baseline == (20 if a == 5 else 104),
                'singular extra valuation',
            )
    schur = []
    for a, n in ((1, 4), (1, 6), (1, 8), (2, 4), (3, 5), (4, 4), (8, 6)):
        for x in (0, 1, 2):
            schur.append(dict(a=a, N=n, X=x, min_v3=pf.check_remainder(a, n, dp.Q(x))))
    plateau = [
        (-x, ell) for ell in range(1, 33) for x in range(40, 51) if 2**x <= 3**ell
    ]
    dp.check(len(plateau) == 45 and (-43, 30) in plateau, 'exact exponent plateau')
    dp.gd.guards()
    summary = replay(records)
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    (output / 'result.json').write_text(
        json.dumps(
            dict(
                quick=args.quick,
                summary=summary,
                rows=records,
                schur=schur,
                plateau=plateau,
                uniform_bills=bills,
            ),
            indent=2,
        )
        + '\n'
    )
    print(json.dumps(summary), flush=True)
    return dp.gd.gp.checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
