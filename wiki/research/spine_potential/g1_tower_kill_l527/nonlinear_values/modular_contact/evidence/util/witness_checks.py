"""Check ten literal modular-contact witnesses, without the discovery lattice.

Uses standard-library exact integers and fractions. The requested T is a
certified lower order, not an exact valuation. The checker reconstructs the
word, all numerator terms, coefficient content, full norm and sign bound.
It also finds the first nonzero formal coefficient, so high formal contact
is never inferred from contact at 2/p. Expected runtime: a few seconds.
"""
from __future__ import annotations

import json
from fractions import Fraction as F
from math import gcd
from pathlib import Path


def require(ok, message):
    if not ok:
        raise ArithmeticError(message)


def coefficients(kind, cutoff):
    if kind == 'digit_bank_7':
        state = -7
        out = []
        for _ in range(cutoff + 1):
            digit = state % 2
            out.append(digit)
            state = 3 * (state - digit) // 2
        return out

    def blocks():
        if kind in ('plus_cycle', 'minus_cycle', 'five_cycle'):
            block = {'plus_cycle': (1, 1), 'minus_cycle': (2, 1), 'five_cycle': (2, 3)}[
                kind
            ]
            while True:
                yield block
        elif kind == 'strict':
            depth = 2
            j = 0
            while True:
                yield depth, 1
                depth += 1 + (j.bit_count() % 2)
                j += 1
        elif kind in ('critical_floor', 'critical_ceil'):
            depth = 4
            while True:
                gap = (3**depth).bit_length() - 1 - depth + int(kind == 'critical_ceil')
                yield depth, gap
                depth += 1
        else:
            require(kind in ('TM', 'rough_filler'), 'known filler')
            s = 1
            while True:
                shallow = 2 * s + (
                    (s - 1).bit_count() % 2
                    if kind == 'TM'
                    else (s.bit_count() ** 2) % (s // 2 + 1)
                )
                yield 4 * s, 1
                for _ in range(shallow):
                    yield 1, 1
                s += 1

    out = [0] * (cutoff + 1)
    out[0] = 1
    odd = even = 0
    for depth, gap in blocks():
        odd += depth
        if odd > cutoff:
            break
        out[odd] = 2**even * (2**gap - 1)
        even += gap
    return out


def product(a, b, cutoff):
    out = [0] * (cutoff + 1)
    for i, c in enumerate(a):
        if c:
            for j, d in enumerate(b[: cutoff + 1 - i]):
                out[i + j] += c * d
    return out


def value(a, x):
    out = 0
    for c in reversed(a):
        out = out * x + c
    return out


def order2(n):
    require(n != 0, 'finite valuation has nonzero argument')
    return (abs(n) & -abs(n)).bit_length() - 1


def verify(w):
    p, L, D, T, J, b = (w[k] for k in ('p', 'L', 'D', 'T', 'J', 'b'))
    source = w['source']
    q = F(2, p)
    require(
        len(source) == D + 1 and all(len(row) == L + 1 for row in source),
        'full dimensions',
    )
    fs = coefficients(w['label'], T)
    powers = [[1] + [0] * T]
    for _ in range(D):
        powers.append(product(powers[-1], fs, T))
    residual = [
        sum(
            c * powers[k][n - i]
            for k, row in enumerate(source)
            for i, c in enumerate(row)
            if i <= n
        )
        for n in range(T + 1)
    ]
    require(not any(residual[: L + 1]), 'literal numerator truncation')
    first = next((n for n, c in enumerate(residual) if c), None)
    require(
        all(
            source[k][j] == 0
            for k in range(1, D + 1)
            for j in range(J)
            if (k, j) != (1, 0)
        ),
        'low jet',
    )
    raw = [sum(c * 2**i * p ** (L - i) for i, c in enumerate(row)) for row in source]
    image = [c * w['sign'] ** k for k, c in enumerate(raw)]
    require(image == w['bank_polynomial'], 'signed bank image')
    g = gcd(*image)
    require(g > 0 and g == w['content'], 'entire image content')
    cost = sum(
        abs(c) * 2**i * p ** (L - i) * b**k
        for k, row in enumerate(source)
        for i, c in enumerate(row)
    )
    require(cost == w['cost'], 'full literal source cost')
    # The omitted series terms start at x^T and are integral, hence have
    # order >=T. This finite rational calculation certifies the whole word.
    prefix = value(fs[:T], q)
    r = value(raw, prefix)
    require(
        not r or order2(r.numerator) - order2(r.denominator) >= T,
        'requested prefix contact',
    )
    gain = F(2**T * (g >> order2(g)), cost)
    h = w['gain_floor']
    lo = F(2**h) if h >= 0 else F(1, 2 ** (-h))
    require(lo <= gain < 2 * lo and (gain > 1) == w['good'], 'primitive gain floor')
    c = source[1][0]
    total = value(fs[: L + 1], q)
    correction = sum(
        abs(source[k][j]) * q**j * (b**k + value(powers[k][: L - j + 1], q))
        for k in range(1, D + 1)
        for j in range(J, L + 1)
    )
    base = abs(c) * (1 + total)
    ratio = None if not base else correction / base
    require(
        (None if ratio is None else [ratio.numerator, ratio.denominator])
        == w['correction_ratio'],
        'exact sign ratio',
    )
    guard = bool(w['sign'] == -1 and c and correction < base)
    require(guard == w['guard'], 'claimed guard standing')
    roots = [z for z in range(1, b + 1) if value(image, z) == 0]
    require(roots == w['roots'] and (not guard or not roots), 'admissible roots')
    ctrl = {'plus_cycle': 1, 'minus_cycle': 5, 'five_cycle': 3, 'digit_bank_7': 7}.get(
        w['label']
    )
    if ctrl:
        v = value(image, ctrl)
        require(not v or (order2(v) >= T and gain <= 1), 'ordinary integer ceiling')
        require(not w['good'] or ctrl in roots, 'good control retains its bank')
    return dict(
        label=w['label'],
        role=w['role'],
        T=T,
        formal_order=first,
        c=c,
        gain_floor=h,
        guard=guard,
        roots=roots,
    )


def main():
    home = Path(__file__).resolve().parent.parent
    witnesses = json.loads((home / 'assets/witnesses.json').read_text())
    require(len(witnesses) == 10, 'specified ten inputs')
    checked = [verify(w) for w in witnesses]
    require(
        all(
            z['formal_order'] is not None and z['formal_order'] < 180
            for z in checked[:5]
        ),
        'modular witnesses do not silently have the old high formal contact',
    )
    for z in (1, 3, 5, 7, 9, 16):
        require((F(9 * (z - 7), 4096) == 0) == (z == 7), 'Delta retains bank seven')
    print(json.dumps(checked, indent=2))


if __name__ == '__main__':
    main()
