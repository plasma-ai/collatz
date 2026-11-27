"""Exact rectangular filters, complete odd gcds, jets and integer controls.

The default run checks four one-deposit cuts for both multipliers and
source signs; four residue/metric examples; fixed-contact inclusions;
45 jet cases; eight optimal filters; and two retained integer lifts.
--quick reduces the cut and jet grids, but still checks both integer lifts.
No finite calculation claims a cofinal size estimate.
"""

from __future__ import annotations

import importlib.util
import json
from fractions import Fraction as F
from math import gcd
from pathlib import Path

from tools import evidence_parser

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location('rectangular_core', HERE / 'util/core.py')
c = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(c)


def contains(triple, w):
    h, b, v = triple
    return w[0] % h == 0 and (w[1] - w[0] // h * b) % v == 0


def one_deposit(quick):
    cuts = ((10, 18, 8), (20, 36, 16), (40, 72, 32), (64, 115, 51))
    for n, N, m in cuts[:2] if quick else cuts:
        word = [1] * m + [0] + [1] * (4 * N)
        for a in (3, 5):
            for eta in (1, -1):
                r = c.exact_quotient(word, n, N, a=a, eta=eta, Y=2**m, raw=True)
                c.check(
                    F(r['odd']['mu2']) == F(a ** (2 * m), n - m + 1),
                    'one-deposit guarded minimum with sign and multiplier controls',
                )
                form = [[F(x) for x in row] for row in r['metric']]
                for U, V in ((0, 1), (1, 0), (2, -3)):
                    w = [a**m * V + 2 ** (N - m) * U, eta * 2**m * V]
                    expected = F((a**m * V) ** 2, n - m + 1) + F(
                        (2 ** (N - m) * U) ** 2, n - N + m + 1
                    )
                    c.check(
                        contains(r['triple'], w),
                        'complete one-deposit image generators',
                    )
                    c.check(
                        c.Q.quadratic(w, w, form) == expected,
                        'one-deposit metric identity',
                    )


def residue_examples():
    for e, expected in ((1, F(9)), (2, F(5)), (3, F(72, 49)), (4, F(8, 25))):
        r = c.exact_quotient([1] + [0] * e + [1] * 100, 1, 2, Y=2, raw=True)
        c.check(
            r['triple'] == [1, 2, 4] and r['residue'] == '2',
            'same finite image lattice and residue',
        )
        c.check(
            F(r['odd']['mu2']) == expected,
            'different source metrics at the same residue',
        )
        b = 2**e - 1
        for u, v in ((3, 2), (0, 4), (6, 0)):
            form = [[F(x) for x in row] for row in r['metric']]
            t = F(3 * v, 2 * b)
            c.check(
                c.Q.quadratic([u, v], [u, v], form) == t * t + (u - t) ** 2,
                'explicit residue-family metric',
            )
    word = ([1] * 8 + [0]) * 9 + [1] * 16 + [0, 1] + [0] * 7 + [1] * 16
    depths = [0] * (len(word) + 1)
    for t in range(len(word) - 1, -1, -1):
        depths[t] = depths[t + 1] + 1 if word[t] else 0
    s = 0
    for t, bit in enumerate(word):
        c.check(
            2 ** (t + depths[t]) <= 256 * 3**s,
            'finite real envelope at an incompatible bank',
        )
        s += bit
    value = (3**8 - 2**9) * 256 + 2**8
    c.check(
        value == 1548800 and c.Q.val(value, 2) == 9 < 89,
        'telescoping pencil rejects the real envelope bank',
    )


def controls(count=4000):
    return [
        ('coded1', c.coded_word(count, 1)[0], 3, 1, 2**46),
        ('clock', c.critical_clock(count)[0], 3, 1, 512),
        ('seed27', c.Q.word_integer(27, count), 3, 1, 28),
        ('five7', c.Q.word_integer(7, count, 5, 1), 5, 1, 22),
        ('minus17', c.Q.word_integer(17, count, 3, -1), 3, -1, 16),
    ]


def ladder(quick):
    for label, word, a, eta, Y in controls()[:4]:
        for N in (48,) if quick else (48, 80):
            previous = None
            for n in sorted({N // 2, 3 * N // 5, 7 * N // 10, 4 * N // 5, N - 2}):
                r = c.exact_quotient(word, n, N, a, eta, Y, raw=True)
                if r.get('image_rank') != 2:
                    continue
                if previous is not None:
                    h, b, v = previous['triple']
                    c.check(
                        contains(r['triple'], [h, b]) and contains(r['triple'], [0, v]),
                        'degree enlargement preserves complete images',
                    )
                    old = [[F(x) for x in row] for row in previous['metric']]
                    new = [[F(x) for x in row] for row in r['metric']]
                    d = [[old[i][j] - new[i][j] for j in range(2)] for i in range(2)]
                    c.check(
                        d[0][0] >= 0
                        and d[1][1] >= 0
                        and d[0][0] * d[1][1] >= d[0][1] ** 2,
                        'fibre metric contracts as a quadratic form',
                    )
                    c.check(
                        F(r['odd']['mu2']) <= F(previous['odd']['mu2']),
                        'guarded minimum contracts',
                    )
                previous = r
        print('fixed-contact inclusion checked:', label)


def full_filters():
    for saved in json.loads((HERE / 'assets/integer_lifts.json').read_text()):
        n, N, a, Y = saved['n'], saved['N'], saved['a'], int(saved['bank'])
        word = (
            c.coded_word(4000, 1)[0]
            if saved['label'] == 'coded1'
            else c.Q.word_integer(27, 4000)
        )
        f, J, _ = c.source_data(word, N + 1)
        P = list(map(int, saved['P']))
        d, D = 9, 2**80 + 1
        coeff = [0] * (d + 1)
        for j in range(1, d + 1):
            target = F(D, (d + 1) * 2**j) + F(1, 2)
            coeff[j] = target.numerator // target.denominator
        coeff[0] = D - sum(2**j * coeff[j] for j in range(1, d + 1))
        R = [a**j * coeff[j] for j in range(d + 1)]
        Pnew = [int(v) for v in c.convolution(P, R)]

        def evaluate(poly, degree):
            pf = [
                sum(poly[l] * f[j - l] for l in range(min(j, degree) + 1))
                for j in range(N)
            ]
            c.check(not any(pf[degree + 1 :]), 'complete integer lift has contact')
            u = sum(poly[l] * 2**l * a ** (degree - l) for l in range(degree + 1))
            v = sum(pf[j] * 2**j * a ** (degree - j) for j in range(degree + 1))
            g = gcd(u, v)
            odd = g // 2 ** c.Q.val(g, 2)
            x = [F(poly[l] * 2**l * a ** (degree - l), odd) for l in range(degree + 1)]
            return [u, v], odd, x

        oldimage, oldodd, x = evaluate(P, n)
        newimage, newodd, y = evaluate(Pnew, n + d)
        c.check(
            newimage == [a**d * D * v for v in oldimage],
            'both endpoints acquire the exact scalar',
        )
        c.check(
            newodd == a**d * D * oldodd, 'complete endpoint gcd pays the exact scalar'
        )
        b = [F(2**j * coeff[j], D) for j in range(d + 1)]
        c.check(
            y == c.convolution(x, b) and sum(b) == 1 and all(v >= 0 for v in b),
            'odd-paid scalar convolution',
        )
        oldnorm, newnorm = sum(map(abs, x)), sum(map(abs, y))
        c.check(newnorm <= oldnorm, 'actual integer scalar filter contracts one-norm')
        w = [v // newodd for v in newimage]
        c.check(w[0] % a == 0 and w[1] % a != 0, 'primitive image retains root guard')
        M = N + J[N - n - 1]
        rho = c.Q.bank_residue(word, M + 8, a, 1)
        c.check(
            (w[0] * rho + w[1]) % 2**M == 0,
            'old source precision survives degree increase',
        )
        price = Y + sum(F(f[j] * 2**j, a**j) for j in range(n + d + 1))
        strict = newnorm * price < 2**M
        c.check(
            strict == (saved['label'] == 'coded1'),
            'formal bank excluded, actual integer control retained',
        )
        c.check(
            not strict or (Y - rho) % 2**M != 0,
            'strict finite certificate implies existing congruence mismatch',
        )
        print(
            'integer filter:',
            saved['label'],
            'final degree',
            n + d,
            'precision',
            M,
            'strict',
            strict,
        )


def main():
    args = evidence_parser(__doc__).parse_args()
    one_deposit(args.quick)
    residue_examples()
    ladder(args.quick)
    full_filters()
    for label, word, a, eta, Y in controls():
        for n in (24,) if args.quick else (24, 48, 64):
            N = 9 * n // 5
            r = 2 * n - N + 2
            for k in sorted({1, r // 2, r - 1}):
                result = c.flat_jet_quotient(word, n, N, k, a, eta, Y)
                if label in ('seed27', 'five7', 'minus17'):
                    c.check(
                        not result.get('filtered', {}).get('cert', False),
                        'jet filter does not exclude actual control',
                    )
        print('affine jets checked:', label)
    for label, word, a, eta, Y in controls()[:4]:
        for n in (24,) if args.quick else (24, 48):
            N = 9 * n // 5
            result = c.flat_jet_quotient(
                word, n, N, 2 * n - N + 1, a, eta, Y, do_opt=True
            )
            if label in ('seed27', 'five7'):
                c.check(
                    not result.get('optimal_scalar', {}).get('cert', False),
                    'optimal scalar filter retains actual integer control',
                )
        print('optimal filters checked:', label)
    return c.CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
