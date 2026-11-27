"""Rebuild dyadic residual recurrences and full paired critical pencils.

Default: exact integer resolvent polynomials through dyadic depth 15;
rational inverses and determinants through order 64; Taylor jets modulo
3^20 through depth 96; seven quadratic-ring identities; 130 binary
Hankel ranks; eight complete critical pencils and two literal cutoffs.
Exact Python/python-flint arithmetic, normally a few minutes. --quick
uses recurrence depth 8, jets through 40, ranks through 32 and pencils
of order <=6; it retains the depth-39 valuation-two counterexample.
The infinite selection and parity results require the written proof.
Every check survives python -O. Products go only to output/.
Run: uv run --no-sync python wiki/theory/g1_tower/L3983_cofinal_critical_faces/evidence/main.py
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

from tools import evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))
import residual_dyadic as dyadic
import residual_fraction as cf
import residual_jets as jets
from verification import expected, replay

dp = dyadic.dp


def main():
    args = evidence_parser(__doc__).parse_args()
    full = dyadic.recurrence(8 if args.quick else 15)
    jet = jets.recurrence(full, 40 if args.quick else 96)
    dp.check(jet[39]['omega3'] == 2, 'counterexample to valuation at most one')
    cf.exact_identities()
    ranks = []
    orders = list(range(1, 33)) if args.quick else list(range(1, 129)) + [130, 258]
    for n in orders:
        rank = cf.rank_two(n)
        dp.check(
            (rank == n) == (n % 6 in (0, 3, 4, 5)), 'exact binary parity criterion'
        )
        ranks.append(dict(N=n, rank=rank))
    parameters = json.loads((HERE / 'assets/parameters.json').read_text())
    records = []
    for group in parameters.values():
        for spec in group:
            n, _, a, _, _, _ = spec['args']
            if args.quick and n > 6:
                continue
            row = dp.run(*spec['args'])
            expected(row, spec)
            predicted = (
                (80 * n**3 + 81 * n * n - 128 * n) // 3 + 1
                if a == 0
                else (80 * n**3 + 201 * n * n + 13 * n) // 3
            )
            dp.check(row['H'] == predicted, 'exact critical source valuation')
            if a == 1:
                dp.check(
                    row['k3'] == -37 * n * n - 38 * n + 31,
                    'paired ternary coefficient face',
                )
            coeff = [int(c) for c in row['coefficients']]
            norm = sum(map(abs, coeff))
            dp.check(
                (1 << n) * abs(coeff[-1]) < norm < (1 << (2 * n)) * abs(coeff[-1]),
                'full norm over leading coefficient',
            )
            dp.check(
                row['positive_coefficient_guard'], 'all-positive coefficient guard'
            )
            dp.check(row['C6'] == '1', 'finite full content witnesses')
            records.append(row)
            print(f'checked critical pencil N={n}, a={a}', flush=True)
    q = dp.sh.csk.q
    off = 2 * q * q / (1 - q * q)
    dp.check(
        off < dp.Q(1, 16) and dp.Q(64, 35) * off < dp.Q(1, 8),
        'uniform real row-sum bounds',
    )
    dp.gd.guards()
    summary = replay(records)
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    (output / 'result.json').write_text(
        json.dumps(
            dict(
                quick=args.quick,
                summary=summary,
                recurrence=full,
                jets=jet,
                ranks=ranks,
                rows=records,
            ),
            indent=2,
        )
        + '\n'
    )
    print(json.dumps(summary), flush=True)
    return dp.gd.gp.checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
