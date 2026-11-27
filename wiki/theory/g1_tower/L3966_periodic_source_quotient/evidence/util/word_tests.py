"""Residue freedom, rational-realizer bound, and finite real-tail identities.

No independently chosen finite realizer is treated as an infinite orbit.
"""

import json
import math
from fractions import Fraction as Q
from pathlib import Path

from repair_tests import old

require = old.require
HERE = Path(__file__).resolve().parents[1] / 'output'


def parity_word(p, q, N):
    out = []
    for _ in range(N):
        bit = p % 2
        out.append(bit)
        p = (3 * p + q) // 2 if bit else p // 2
    return out


def prefix_data(w):
    o = C = 0
    out = [(0, 0)]
    for t, bit in enumerate(w):
        if bit:
            C = 3 * C + 2**t
            o += 1
        out.append((o, C))
    return out


def anchors(w):
    out = []
    for c in range(len(w)):
        if w[c] and (c == 0 or not w[c - 1]):
            d = 0
            while c + d < len(w) and w[c + d]:
                d += 1
            if c + d < len(w):
                out.append((c, d))
    return out


def distance(x):
    n = x.numerator % x.denominator
    return Q(min(n, x.denominator - n), x.denominator)


def tail_check(M, w, label):
    data = prefix_data(w)
    on, Cn = data[-1]
    sigmaN = Q(Cn, 3**on)
    Y = M + sigmaN
    wrong_example = None
    for c, d in anchors(w):
        o, C = data[c]
        A = Q(3**o, 2**c)
        sigma = Q(C, 3**o)
        x = A * (M + sigma)
        require(
            (x + 1).denominator == 1 and int(x + 1) % 2**d == 0,
            '(x + 1).denominator == 1 and int(x + 1) % 2 ** d == 0',
        )
        epsilon = A * (sigmaN - sigma)
        left = distance(A * Y / 2**d)
        right = distance((epsilon - 1) / 2**d)
        require(left == right, 'left == right')
        if wrong_example is None and left != distance(epsilon / 2**d):
            wrong_example = dict(
                c=c,
                d=d,
                left=float(left),
                with_missing_plus_one=float(distance(epsilon / 2**d)),
            )
    return dict(
        label=label,
        letters=len(w),
        sigma_log2=math.log2(sigmaN.numerator) - math.log2(sigmaN.denominator),
        wrong_plus_one=wrong_example,
        seed_bits=abs(M.numerator).bit_length(),
    )


def main():
    residue = []
    for r in (2, 3, 5, 7):
        prescribed = [(i * i + 3 * i + i.bit_count()) % r for i in range(300)]
        ds = [4 + (prescribed[0] - 4) % r]
        for value in prescribed[1:]:
            step = (value - ds[-1]) % r or r
            ds.append(ds[-1] + step)
        require(
            all((d % r == v for d, v in zip(ds, prescribed))),
            'all((d % r == v for d, v in zip(ds, prescribed)))',
        )
        require(
            all((1 <= b - a <= r for a, b in zip(ds, ds[1:]))),
            'all((1 <= b - a <= r for a, b in zip(ds, ds[1:])))',
        )
        pd_floor = []
        for a, b in zip(ds, ds[1:]):
            drop = 5 * a + 2 - 3 * b
            if 2 * a + 2 > 3 * r:
                require(drop > 0, 'drop > 0')
                floor = a - drop // 5
                require(floor >= Q(3 * a - 2, 5), 'floor >= Q(3 * a - 2, 5)')
                pd_floor.append(floor)
        residue.append(
            dict(
                modulus=r,
                last_depth=ds[-1],
                last_pd_minimum=pd_floor[-1],
                residues=prescribed[:20],
                depths=ds[:20],
            )
        )
    rational = []
    for p, q in ((7, 1), (27, 1), (-17, 1), (1, 3)):
        w = parity_word(p, q, 300)
        data = prefix_data(w)
        worst = Q(0)
        for c, d in anchors(w):
            o, C = data[c]
            A = Q(3**o, 2**c)
            K = A + Q(C, 2**c) + 1
            number = Q(3**o * p + q * C, 2**c) + q
            require(
                number.denominator == 1 and number and (old.v2(number) == d),
                'number.denominator == 1 and number and (old.v2(number) == d)',
            )
            require(
                2**d <= abs(number) <= (abs(p) + q) * K,
                '2 ** d <= abs(number) <= (abs(p) + q) * K',
            )
            worst = max(worst, Q(2**d) / K)
        rational.append(
            dict(
                source=f'{p}/{q}',
                largest_certified_height=float(worst),
                source_height=abs(p) + q,
            )
        )
    tails = []
    for M in (7, -17):
        for N in (80, 160):
            tails.append(tail_check(Q(M), parity_word(M, 1, N), f'integer {M}'))
    ds, gs = old.tm(25)
    word = []
    for d, g in zip(ds, gs):
        word.extend([1] * d + [0] * g)
    for blocks in (12, 24):
        N = sum((ds[i] + gs[i] for i in range(blocks)))
        w = word[:N]
        o, C = prefix_data(w)[-1]
        M = -C * pow(3**o, -1, 2**N) % 2**N
        require(parity_word(M, 1, N) == w, 'parity_word(M, 1, N) == w')
        tails.append(
            tail_check(Q(M), w, f'TM independent finite realizer, {blocks} blocks')
        )
    result = dict(residue_freedom=residue, rational_bound=rational, finite_tail=tails)
    (HERE / 'word_tests.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2), flush=True)
