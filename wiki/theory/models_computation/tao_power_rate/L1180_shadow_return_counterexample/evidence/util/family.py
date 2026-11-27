"""An exact shadow return with log2(u)=n/2+O(1), for every even n>=64.

The quotient adjustment fixes both parity and the ordinary core size.
"""
from __future__ import annotations

from .checks import require


def centered(a, q):
    a %= q
    return a if 2 * a < q else a - q


def build(n, E=7):
    require(n % 2 == 0 and n >= 64, 'n % 2 == 0 and n >= 64')
    k, h = (n - 4, n // 2 - 3)
    q = 3**k
    Q = q // 2**h
    m = next((j for j in range(1, 5) if (Q - j) % 6 in [1, 5]))
    v = Q - m
    u = q - 2**h * v
    require(
        2**h <= u < 5 * 2**h < 2 ** (n // 2), '2 ** h <= u < 5 * 2 ** h < 2 ** (n // 2)'
    )
    require(u % 2 and u % 3 and v % 2 and v % 3, 'u % 2 and u % 3 and v % 2 and v % 3')
    require(q == u + 2**h * v and q > 2 * u, 'q == u + 2 ** h * v and q > 2 * u')
    old_q = 3**n
    require(u * 2**E <= old_q, 'u * 2 ** E <= old_q')
    require(
        abs(centered(u * pow(2, -1, old_q), old_q)) * 2**E > old_q,
        'abs(centered(u * pow(2, -1, old_q), old_q)) * 2 ** E > old_q',
    )
    require(
        centered(u * pow(2, -h, q), q) == -v, 'centered(u * pow(2, -h, q), q) == -v'
    )
    require(v * 2**E <= q, 'v * 2 ** E <= q')
    require(
        abs(centered(u * pow(2, -h - 1, q), q)) * 2**E > q,
        'abs(centered(u * pow(2, -h - 1, q), q)) * 2 ** E > q',
    )
    require(
        abs(centered(u * pow(2, -h, 9 * q), 9 * q)) * 2**E > 9 * q,
        'abs(centered(u * pow(2, -h, 9 * q), 9 * q)) * 2 ** E > 9 * q',
    )
    white_marks = []
    marks = 0
    e = 0
    last_p = 0
    for p in range(1, n // 2):
        b = 3 if p % 2 else 5
        e += b
        if e > h:
            break
        last_p = p
        qp = 3 ** (n - 2 * p)
        z = centered(u * pow(2, -e, qp), qp)
        black = abs(z) * 2**E <= qp
        require(black == (p >= 2), 'black == (p >= 2)')
        require(qp >= 2 * u, 'qp >= 2 * u')
        if b == 3:
            marks += 1
            if not black:
                white_marks.append(p)
    require(white_marks == [1], 'white_marks == [1]')
    last_e = 4 * last_p - last_p % 2
    require(
        2 * n - (3 + last_e) >= n - 2 * (1 + last_p),
        '2 * n - (3 + last_e) >= n - 2 * (1 + last_p)',
    )
    if n >= 128:
        require(u * 2 ** (n + 10) <= 3 ** (n + 2), 'u * 2 ** (n + 10) <= 3 ** (n + 2)')
        require(
            2 ** (2 * n + 2) * u * pow(2, 1 - (2 * n + 3), 3**n) % 3**n == u,
            '2 ** (2 * n + 2) * u * pow(2, 1 - (2 * n + 3), 3 ** n) % 3 ** n == u',
        )
    return dict(n=n, k=k, h=h, m=m, u=u, v=v, marks=marks, white_marks=white_marks)
