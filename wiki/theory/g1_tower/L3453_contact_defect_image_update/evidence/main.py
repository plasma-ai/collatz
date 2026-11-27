# evidence: full
"""Check complete contact updates, integral lifts and the source-phase control."""

import json
import math
from pathlib import Path

from flint import fmpz_mat
from tools import Checker, evidence_parser
from util import exact as ex


def egcd(a, b):
    aa, bb = abs(a), abs(b)
    x0, x1, y0, y1 = 1, 0, 0, 1
    while bb:
        q, rem = divmod(aa, bb)
        aa, bb = bb, rem
        x0, x1, y0, y1 = x1, x0 - q * x1, y1, y0 - q * y1
    return aa, x0 * (1 if a >= 0 else -1), y0 * (1 if b >= 0 else -1)


def update(c, D, L, expected):
    K, J, Kn = ex.kernel(c, D, L), ex.kernel(c, D - 1, L), ex.kernel(c, D, L + 1)
    for rows, degree, order in ((K, D, L), (J, D - 1, L), (Kn, D, L + 1)):
        if rows:
            ex.full_check(rows, c, degree, order)
    alpha = math.gcd(*(ex.defect(r, c, D, L) for r in K))
    beta = 2 * math.gcd(*(ex.defect(r, c, D - 1, L) for r in J))
    im, imn = ex.image(K, D), ex.image(Kn, D)
    ex.check((alpha, beta) == expected, 'declared exact scalar defects')
    if not alpha:
        ex.check(beta == 0 and im == imn, 'zero-defect unchanged image')
    elif not beta:
        ex.check(len(imn) == len(im) - 1, 'zero lower defect gives rank drop')
    else:
        ex.check(
            beta % alpha == 0 and ex.index(imn) == ex.index(im) * (beta // alpha),
            'full contact quotient index',
        )
        # Build an actual Bezout correction, then verify the complete next image.
        g, t = 0, [0] * (2 * D)
        for row in J:
            gnew, u, v = egcd(g, ex.defect(row, c, D - 1, L))
            t = [u * x + v * y for x, y in zip(t, row)]
            g = gnew
        z = ex.times_factor(t, D)
        ex.check(
            ex.evaluate(z, D) == [0, 0] and ex.defect(z, c, D, L) == beta,
            'integral zero-image correction',
        )
        ex.check(max(map(abs, z)) <= 5 * max(map(abs, t)), 'factor height bound')
        H, U = fmpz_mat([ex.evaluate(r, D) for r in K]).hnf(transform=True)
        ids = [i for i in range(H.nrows()) if any(H[i, j] for j in range(2))]
        lifts = [
            [
                sum(int(U[i, k]) * K[k][j] for k in range(len(K)))
                for j in range(2 * D + 2)
            ]
            for i in ids
        ]
        a, b = [ex.defect(r, c, D, L) for r in lifts]
        h = math.gcd(a, beta)
        ex.check(
            math.gcd(a, b, beta) == alpha, 'basis defects retain the quotient phase'
        )
        y0, modulus = h // alpha, beta // h
        x0 = (-(b * y0 // h) * pow(a // h, -1, modulus)) % modulus if modulus > 1 else 0
        new = []
        for k, l in ((modulus, 0), (x0, y0)):
            ep = k * a + l * b
            ex.check(ep % beta == 0, 'phase-congruence membership')
            row = [k * x + l * y - (ep // beta) * zz for x, y, zz in zip(*lifts, z)]
            bound = (
                abs(k) * max(map(abs, lifts[0]))
                + abs(l) * max(map(abs, lifts[1]))
                + abs(ep // beta) * max(map(abs, z))
            )
            ex.pair_check(row, c, D, L + 1)
            ex.check(max(map(abs, row)) <= bound, 'explicit paid lift upper bound')
            new.append(ex.evaluate(row, D))
        ex.check(
            ex.index(new) == ex.index(imn),
            'lift construction spans the full next image',
        )


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker(quiet=True)
    ex.CHECKER = checker
    for kind, D, L, ab in [
        ('binary', 37, 73, (32, 320)),
        ('binary', 80, 156, (128, 256)),
        ('binary', 160, 316, (2048, 4096)),
        ('burst', 80, 152, (2**26, 2**27)),
    ]:
        update(ex.source(kind, 2 * L + 100), D, L, ab)
    for r in (3, 4, 7):
        c = [0] * 200
        for j in range(150):
            e = j + j // r
            if e < len(c):
                c[e] = 2**j
        update(c, r + 1, 2 * r + 1, (2**r, 2 ** (2 * r) * (2**r - 1)))
    update([1, 0, 0, 0, 0], 1, 2, (0, 0))
    update([1, 1, 0, 0, 0], 1, 2, (1, 0))
    z = json.loads((Path(__file__).parent / 'assets/phase.json').read_text())
    ex.full_check(z['rows'], z['source'], 9, 17)
    im = ex.image(z['rows'], 9)
    ex.check(
        im == z['image'] and ex.index(im) == 9 * 2**25,
        'actual nonsaturated source image',
    )
    ex.check(
        ex.precision(z['source'], im) == 24, 'graph exponent exceeds actual precision'
    )
    w = ex.realize([3, 7, 4, 6, 5], [4, 2, 1, 2])
    ex.check(
        w == dict(M=3627409635, x0=29019277079, S=20, T=31, E=2445782637),
        'phase-control actual bank',
    )
    c = ex.prefix_series([3, 7, 4, 6, 5], [4, 2, 1, 2], 21)
    ex.check(c == z['source'][:22], 'phase source consists of the actual tolls')
    ex.check(
        min(ex.v2(A + 27 * w['M'] * B) for A, B in im) == 24,
        'source precision at its positive original bank',
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
