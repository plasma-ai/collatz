"""An infinite source-conditioned first-merger family, tested exactly.

No fixed extra-odd bound captures every first actual paid meeting, even at
source time one. This is a local obstruction and an explicit paid family,
not acquisition from an arbitrary divergent H2 source.
"""
from fractions import Fraction
from pathlib import Path
import json

def vq(n, q):
    d = 0
    while n % q == 0:
        n //= q
        d += 1
    return d

def step(x, q=3, c=1):
    return (q * x + c) // 2 if x % 2 else x // 2

def family(v, c=1):
    B = 3 ** v
    d = (2 ** B + 1) // 3
    require(vq(d, 3) == v, 'Failed obligation: vq(d, 3) == v')
    a = 2
    while 3 ** (a - 1) <= 2 ** (a + B):
        a += 1
    M = 2 ** (B + 3)
    u = (3 * 2 ** B + c * d) * pow(3 ** (a - 1), -1, M) % M
    if u == 0:
        u = M
    if c == -1:
        while (3 ** (a - 1) - 2 ** (a + B)) * u <= 2 ** B - d:
            u += M
    n = (3 ** (a - 1) * u - c * d) // 2 ** B
    m = 2 ** a * u - c
    require(u % 2 and n % 8 == 3 and (vq(n, 3) == v) and (0 < m < n), 'Failed obligation: u % 2 and n % 8 == 3 and (vq(n, 3) == v) and (0 < m < n)')
    r = step(n, 3, c)
    word = '1' * a + '0' * (B + 1)
    y = m
    for bit in word:
        require(y % 2 == int(bit), 'Failed obligation: y % 2 == int(bit)')
        y = step(y, 3, c)
    require(y == r, 'Failed obligation: y == r')
    y = r
    for _ in range(B + 1):
        y *= 2
    require(y == 3 ** a * u - c, 'Failed obligation: y == 3 ** a * u - c')
    guards = []
    for j in range(1, a + 1):
        require((2 * y - c) % 3 == 0, 'Failed obligation: (2 * y - c) % 3 == 0')
        y = (2 * y - c) // 3
        require(y == 2 ** j * 3 ** (a - j) * u - c > 0, 'Failed obligation: y == 2 ** j * 3 ** (a - j) * u - c > 0')
        if j > 1:
            modulus = 3 ** (j - 1)
            residue = -c * d * pow(2 ** B, -1, modulus) % modulus
            require(n % modulus == residue, 'Failed obligation: n % modulus == residue')
            guards.append(dict(extra=j - 1, residue=residue, modulus=modulus))
    require(y == m, 'Failed obligation: y == m')
    lam = Fraction(2 ** (a + B), 3 ** (a - 1))
    offset = Fraction(c * (2 ** a * d - 3 ** (a - 1)), 3 ** (a - 1))
    require(lam < 1 and m == lam * n + offset, 'Failed obligation: lam < 1 and m == lam * n + offset')
    row = dict(v=v, c=c, B=B, d=d, a=a, u=u, n=n, m=m, meet=r, source_time=1, output_time=len(word), extra=a - 1, no_paid_output_odds_at_most=v + 1, word=word, slope=str(lam), offset=str(offset), guards=guards)
    if c == 1:
        path, seen = ([], set())
        x = n
        for _ in range(100000):
            if x in seen:
                break
            path.append(x)
            seen.add(x)
            x = step(x)
        else:
            row['future_status'] = 'finite runtime ceiling reached'
            return row
        require(x in [1, 2] and set(path[-2:]) == {1, 2}, ('unexpected cycle', v, x))
        depth = lambda z: (z + 1 & -(z + 1)).bit_length() - 1
        row.update(future_status='complete 1,2 tail', trajectory=path, first_descent=next((t for t, z in enumerate(path) if z < n)), source_depth=depth(n), source_envelope=max((3 * depth(z) - 2 * t for t, z in enumerate(path))), return_depth=depth(r), return_envelope=max((3 * depth(z) - 2 * (t - 1) for t, z in enumerate(path) if t >= 1)))
    return row

def finite_reserve_check(n, q, c):
    v = vq(n, q)
    r = step(n, q, c)
    stack = [(r, 0)]
    visited = set()
    while stack:
        y, A = stack.pop()
        if (y, A) in visited:
            continue
        visited.add((y, A))
        require(y >= n, ('reserve theorem counterexample', n, q, c, y, A))
        rem = v + 1 - A
        optimistic = Fraction(2 ** rem * ((q - 2) * y + c), q ** rem * (q - 2)) - Fraction(c, q - 2)
        if optimistic >= n:
            continue
        stack.append((2 * y, A))
        if A < v + 1 and (2 * y - c) % q == 0:
            z = (2 * y - c) // q
            if z > 0:
                stack.append((z, A + 1))
    return len(visited)

def require(condition, message):
    if not condition:
        raise RuntimeError(message)
