"""Exact finite window identities and ordinary-source controls."""

from fractions import Fraction as F
from itertools import product
import math
import random
from .checks import require
from .contact_lattice import contact, evaluate, bill


def realized(p, q, word, chart=(1, 0, 1)):
    c, modulus = p - q, q ** len(word)
    residue = (
        -c
        * sum(e * q**i * pow(p, -i - 1, modulus) for i, e in enumerate(word))
        % modulus
    )
    a, b, h = chart
    target = b * pow(h, -1, a) % a if a > 1 else 0
    y0 = (
        residue + ((target - residue) * pow(modulus, -1, a) % a) * modulus
        if a > 1
        else residue
    )
    while h * y0 <= b:
        y0 += a * modulus
    ys = [y0]
    for e in word:
        num = p * ys[-1] + c * e
        require(num % q == 0, 'integral endpoint')
        ys.append(num // q)
    return ys


def parity_det(word, d):
    rows = [sum(word[i + j + 1] << j for j in range(d)) for i in range(d)]
    for j in range(d):
        hit = next((i for i in range(j, d) if (rows[i] >> j) & 1), None)
        if hit is None:
            return 0
        rows[j], rows[hit] = rows[hit], rows[j]
        for i in range(j + 1, d):
            if (rows[i] >> j) & 1:
                rows[i] ^= rows[j]
    return 1


def path(p, q, y, length):
    ys, es = [y], []
    for _ in range(length):
        require(y % q in (0, q - 1), 'binary guard')
        e = int(y % q == q - 1)
        y = (p * y + (p - q) * e) // q
        es.append(e)
        ys.append(y)
    return ys, es


def window_checks():
    rng = random.Random(1729)
    count = 0
    refund_examples = []
    for p, q, chart in [
        (9, 8, (1, 5, 2)),
        (243, 128, (115, 251, 36)),
        (2187, 2048, (139, 2363, 128)),
        (3, 2, (1, 0, 1)),
    ]:
        c = p - q
        for _ in range(8):
            word = [rng.randrange(2) for _ in range(24)]
            ys = realized(p, q, word, chart)
            a, b, h = chart
            N = (h * ys[0] - b) // a
            for s in (0, 1, 3):
                for d in (2, 3, 5, 8):
                    for row in contact(word[s : s + 2 * d], d):
                        A = row[: d + 1]
                        alpha, eta = evaluate(row, p, q, c, d)
                        phi = sum(A[i] * ys[s + d + 1 - i] for i in range(d + 1))
                        price = sum(abs(A[i]) * ys[s + d + 1 - i] for i in range(d + 1))
                        require(
                            alpha * ys[s] + eta == q ** (d + 1) * phi,
                            'window value identity',
                        )
                        require(phi % q ** (d - 1) == 0, 'window divisibility')
                        poly_price = bill(row, p, q, c, ys[s], d)
                        require(
                            poly_price <= q ** (d + 1) * price, 'lower norm comparison'
                        )
                        require(
                            q ** (d + 1) * price * ys[s] <= (ys[s] + 1) * poly_price,
                            'upper norm comparison',
                        )
                        C = q**s * ys[s] - p**s * ys[0]
                        ao = a * p**s * alpha
                        bo = alpha * (p**s * b + h * C) + eta * h * q**s
                        g = math.gcd(ao, bo)
                        require(
                            ao * N + bo == h * q ** (s + d + 1) * phi,
                            'full original bank',
                        )
                        if g:
                            paid = F(h * q**s * poly_price, g)
                            winpaid = F(h * q ** (s + d + 1) * price, g)
                            require(
                                paid <= winpaid <= F(ys[s] + 1, ys[s]) * paid,
                                'full refund comparison',
                            )
                            if len(refund_examples) < 4 and g % 2 and g > 1:
                                refund_examples.append(
                                    {
                                        'p': p,
                                        'q': q,
                                        's': s,
                                        'd': d,
                                        'N': str(N),
                                        'g': str(g),
                                    }
                                )
                        count += 1
    return {'checked_rows': count, 'odd_refund_examples': refund_examples}


def corrected_regime_fixture():
    ys, es = path(9, 8, 7, 2)
    require(ys == [7, 8, 9] and es == [1, 0], 'native regime fixture')
    require(2 * ys[0] - 5 == 9 and 7 < 8, 'positive physical original and regime')
    lam = [0, 1]
    require(sum(lam[r] * es[r] for r in range(2)) == 0, 'length-one window relation')
    require(sum(lam[r] * ys[r] for r in range(2)) == 8, 'exact floor')
    return {
        'p': 9,
        'q': 8,
        'N': 9,
        'ys': ys,
        'digits': es,
        'n': 2,
        'k': 1,
        'price': 8,
        'floor': 8,
    }


def rational_mass_counterexample():
    ys, es = path(3, 2, 1, 8)
    lam = {1: F(-4, 101), 4: F(1, 101)}
    phi = sum(v * ys[r] for r, v in lam.items())
    massp = sum(v for v in lam.values() if v > 0)
    massm = sum(-v for v in lam.values() if v < 0)
    price = sum(abs(v) * ys[r] for r, v in lam.items())
    require(
        phi == 0 and sum(v * es[r] for r, v in lam.items()) == 0,
        'rational zero relation',
    )
    require(max(massp, massm) < 1 and price < 2, 'rational small-mass failure')
    require(
        sum(v * es[r + 1] for r, v in lam.items()) == F(-4, 101),
        'nonzero next convolution',
    )
    return {
        'p': 3,
        'q': 2,
        'y0': 1,
        'ys': ys,
        'digits': es,
        'lambda': {str(r): str(v) for r, v in lam.items()},
        'price': str(price),
        'next_convolution': '-4/101',
    }


def content_and_cycles():
    ys, es = path(9, 8, 56, 2)
    row = [-8, 9, 0, -8]
    alpha, eta = evaluate(row, 9, 8, 1, 1)
    N = 107
    ao, bo = alpha, 5 * alpha + 2 * eta
    g = math.gcd(ao, bo)
    require(
        (alpha, eta) == (0, -64) and (ao, bo, g) == (0, -128, 128),
        'even full-content fixture',
    )
    require((ao * N + bo) // g == -1, 'conductor lost outside selected odd coset')
    controls = [
        (3, -1, [5, 7], [1, 2]),
        (3, -1, [17, 25, 37, 55, 41, 61, 91], [1, 1, 1, 2, 1, 1, 4]),
        (5, 1, [13, 33, 83], [1, 1, 5]),
        (5, 1, [17, 43, 27], [1, 3, 3]),
    ]
    for mult, offset, cycle, vals in controls:
        for i, (n, v) in enumerate(zip(cycle, vals)):
            numerator = mult * n + offset
            require(
                numerator % 2**v == 0 and (numerator // 2**v) % 2 == 1,
                'exact cycle valuation',
            )
            require(
                numerator // 2**v == cycle[(i + 1) % len(cycle)],
                'exact signed/quinary cycle',
            )
    return {
        'content': {
            'N': N,
            'ys': ys,
            'digits': es,
            'row': row,
            'original': [ao, bo],
            'g': g,
            'primitive': [0, -1],
        },
        'cycles': controls,
    }


def finite_native_regime_scan():
    out = []
    for p, q, chart in [
        (9, 8, (1, 5, 2)),
        (243, 128, (115, 251, 36)),
        (2187, 2048, (139, 2363, 128)),
    ]:
        counts = []
        a, b, h = chart
        hodd = h // (h & -h)
        for d in range(1, 8):
            m, modulus = 2 * d, q ** (2 * d)
            weights = [
                -(p - q) * q**i * pow(p, -i - 1, modulus) % modulus for i in range(m)
            ]
            candidates = []
            seen = 0
            for word in product((0, 1), repeat=m):
                residue = sum(e * w for e, w in zip(word, weights)) % modulus
                target = b * pow(h, -1, a) % a if a > 1 else 0
                y = (
                    residue + ((target - residue) * pow(modulus, -1, a) % a) * modulus
                    if a > 1
                    else residue
                )
                while h * y <= b:
                    y += a * modulus
                seen += 1
                if hodd * y * p**d <= q ** (2 * d):
                    candidates.append(
                        {
                            'y0': str(y),
                            'digits': ''.join(map(str, word)),
                            'odd': bool(parity_det(word, d)),
                        }
                    )
            counts.append({'d': d, 'words': seen, 'regime_candidates': candidates})
        out.append({'p': p, 'q': q, 'counts': counts})
    return out


def rank_mod(rows, ell):
    rows = [[v % ell for v in r] for r in rows]
    rank = 0
    for col in range(len(rows[0])):
        hit = next((i for i in range(rank, len(rows)) if rows[i][col]), None)
        if hit is None:
            continue
        rows[rank], rows[hit] = rows[hit], rows[rank]
        inv = pow(rows[rank][col], -1, ell)
        rows[rank] = [(x * inv) % ell for x in rows[rank]]
        for i in range(rank + 1, len(rows)):
            mult = rows[i][col]
            rows[i] = [(x - mult * y) % ell for x, y in zip(rows[i], rows[rank])]
        rank += 1
        if rank == len(rows):
            break
    return rank
