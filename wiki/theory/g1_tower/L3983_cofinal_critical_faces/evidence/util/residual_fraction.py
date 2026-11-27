"""Exact binary continued-fraction identities for shifted residuals."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = next(
    p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file()
)
sys.path.insert(
    0, str(ROOT / 'wiki/theory/g1_tower/L3981_two_prime_complete_price/evidence/util')
)
import digit_price as dp

check = dp.gd.check

from pathlib import Path

import digit_price as dp

HERE = Path(__file__).resolve().parent


def pmul(a, b):
    out = 0
    while b:
        if b & 1:
            out ^= a
        a <<= 1
        b >>= 1
    return out


def add(a, b):
    return (a[0] ^ b[0], a[1] ^ b[1])


def mul(a, b):
    bd = pmul(a[1], b[1])
    extra = pmul(bd, 3)
    return (pmul(a[0], b[0]) ^ extra, pmul(a[0], b[1]) ^ pmul(a[1], b[0]) ^ extra)


def exact_identities():
    one = (1, 0)
    x = (2, 0)
    y = (0, 1)
    v = add(y, one)
    x2 = mul(x, x)
    y2 = mul(y, y)
    v2 = mul(v, v)
    check(mul(add(y, x), v) == one, 'continued_fraction.py: mul(add(y,x),v)==one')
    check(
        add(add(v2, mul(add(x, one), v)), one) == (0, 0),
        'continued_fraction.py: add(add(v2,mul(add(x,one),v)),one)==(0,0)',
    )
    h = add(mul(mul(x, add(x, one)), y), mul(add(x, one), add(x, one)))
    A1 = (11, 0)
    A5 = (10, 0)
    check(mul(add(h, A1), v2) == x, 'continued_fraction.py: mul(add(h,A1),v2)==x')
    check(mul(add(v2, x2), v2) == y2, 'continued_fraction.py: mul(add(v2,x2),v2)==y2')
    check(
        add(mul(x, v2), mul(x, y2)) == x, 'continued_fraction.py: add(mul(x,v2),mul(x,y2))==x'
    )
    check(mul(add(y2, x2), v2) == one, 'continued_fraction.py: mul(add(y2,x2),v2)==one')
    check(
        mul(add(mul(x, v2), A5), v2) == x,
        'continued_fraction.py: mul(add(mul(x,v2),A5),v2)==x',
    )


def rank_two(n):
    rows = [
        sum((3 - (1 + i + j).bit_count() % 2 & 1) << j for j in range(n))
        for i in range(n)
    ]
    rank = 0
    for col in range(n):
        pivot = next((i for i in range(rank, n) if rows[i] >> col & 1), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = (rows[pivot], rows[rank])
        for i in range(rank + 1, n):
            if rows[i] >> col & 1:
                rows[i] ^= rows[rank]
        rank += 1
    return rank
