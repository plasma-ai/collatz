"""Index one and full conductor need not pay a prescribed polynomial lift."""

from .checks import require
import json
from fractions import Fraction as F
from pathlib import Path
from . import bordered_carries as ac
from . import contact_lattice as pl

OUT = Path(__file__).resolve().parents[1] / 'output'


def main():
    rows = []
    p, q = (9, 8)
    for d in [1, 2, 3, 4, 8, 16, 32, 64, 128]:
        m = 2 * d
        e = [0] * m
        e[d] = 1
        t = -pow(p, -d - 1, q**d) % q**d
        require(t > 0 and t % 2, 't > 0 and t % 2')
        source = q**d * t
        y = [source]
        for digit in e:
            num = p * y[-1] + digit
            require(num % q == 0, 'num % q == 0')
            y.append(num // q)
        require(y == ac.lift(e, p, q, 0), 'y == ac.lift(e, p, q, 0)')
        x = q**d - p * t
        z = (1 - p**d * x) // q**d
        require(x and p**d * x + q**d * z == 1, 'x and p ** d * x + q ** d * z == 1')
        A = [x] + [0] * (d - 1) + [z]
        P = [0] * d + [x]
        pair = A + P
        require(
            pl.evaluate(pair, p, q, 1, d) == (p, q**m - p * source),
            'pl.evaluate(pair, p, q, 1, d) == (p, q ** m - p * source)',
        )
        require(
            p * source + q**m - p * source == q**m,
            'p * source + q ** m - p * source == q ** m',
        )
        price = pl.bill(pair, p, q, 1, source, d)
        affine = abs(p * source) + abs(q**m - p * source)
        ratio = F(price, affine)
        lower = F(p ** (d + 1), q**d + 2 * p)
        require(ratio >= lower, 'ratio >= lower')
        rows.append(
            dict(
                d=d,
                source=str(source),
                t=str(t),
                index=1,
                K=3 * m,
                primitive_affine_pair=[str(p), str(q**m - p * source)],
                polynomial_pair=pair,
                exact_lift_bill=str(price),
                affine_bill=str(affine),
                ratio=str(ratio),
                lower_bound=str(lower),
            )
        )
    (OUT / 'prescribed_lift.json').write_text(json.dumps(rows, indent=2) + '\n')
    print(
        json.dumps(
            dict(
                cases=len(rows),
                largest_d=rows[-1]['d'],
                largest_ratio=str(rows[-1]['ratio']),
                scope='growing source; prescribed full-conductor projection',
            )
        )
    )


if __name__ == '__main__':
    main()
