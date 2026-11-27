"""All-order lower-bound construction and finite exact identity checks."""

from __future__ import annotations

from math import gcd, lcm, prod

from flint import fmpq, fmpq_mat

from .centered import extension, vp
from .exact import require


def q_bound(n, s):
    orders = [
        min(j // 2, max(0, (2 * (s + n - 1 + 9 * j) - 1) // 42)) for j in range(n)
    ]
    require(
        all((orders[j] <= orders[j + 1] for j in range(n - 1))),
        'exact obligation: all((orders[j] <= orders[j + 1] for j in range(n - 1)))',
    )
    return sum(
        (
            l * (s + n - 1 + 9 * j) - (21 * l * l + l) // 2 - 45
            for j, l in enumerate(orders)
        )
    )


def divisor(n, a):
    return prod(
        (
            (a ** (10 * m) - 2 ** (13 * m)) ** (n - 3 * m)
            for m in range(1, (n - 1) // 3 + 1)
        )
    )


def check(n, s, a=3, eta=1):
    A, B = extension(s, s + 11 * (n - 1), a, eta)
    am = fmpq_mat([[A[s + i + 10 * j] for j in range(n)] for i in range(n)])
    bm = fmpq_mat([[B[s + i + 10 * j] for j in range(n)] for i in range(n)])
    raw = list((-am.solve(bm)).charpoly() * am.det())
    den = lcm(*(int(c.denominator) for c in raw))
    ints = [int(c * den) for c in raw]
    content = gcd(*ints)
    d = divisor(n, a)
    c2, ca = (vp(content, 2), vp(content, a))
    odd = content // (2**c2 * a**ca)
    require(odd % d == 0, 'exact obligation: odd % d == 0')
    require(
        ca - vp(den, a) >= q_bound(n, s),
        'exact obligation: ca - vp(den, a) >= q_bound(n, s)',
    )
    diagonal = prod((A[s + 11 * i] for i in range(n)))
    norm = sum((abs(c) for c in raw))
    if a == 3:
        require(
            diagonal * fmpq(5, 24) ** n <= norm,
            'exact obligation: diagonal * fmpq(5, 24) ** n <= norm',
        )
        require(
            norm <= diagonal * fmpq(473, 192) ** n,
            'exact obligation: norm <= diagonal * fmpq(473, 192) ** n',
        )
    return dict(
        n=n,
        s=s,
        a=a,
        eta=eta,
        q_bound=q_bound(n, s),
        actual_a_order=ca - vp(den, a),
        cyclotomic_bits=d.bit_length(),
        odd_content_bits=odd.bit_length(),
        extra_odd_bits=(odd // d).bit_length(),
        den_a=vp(den, a),
    )
