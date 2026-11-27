"""Exact first tests of conductor-aware affine reconstruction and zero charts.
Author exploratory evidence, not a uniform ordinary-source selector.
"""

from __future__ import annotations

from collections import deque
from fractions import Fraction as F

from .closed_arithmetic import T_word, primitive, rho, src_counts, src_cycle_w
from .extension_support import require


def seven_word(K, A):
    B = A - K
    if K % 6 == 0:
        v = [1] * (K - 1) + [B + 1]
    elif K % 6 == 2:
        v = [2] + [1] * (K - 2) + [B]
    elif K % 6 == 4:
        v = [1] * 4 + [3] + [1] * (K - 6) + [B - 1]
    else:
        raise ValueError('even counts needed')
    require(
        len(v) == K and sum(v) == A and (max(v) >= 3) and (rho(v) % 7 == 0),
        'len(v) == K and sum(v) == A and (max(v) >= 3) and (rho(v) % 7 == 0)',
    )
    return v


def affine(lab, v):
    K, A = src_counts(lab)
    delta = 2**A - 3**K
    ws = src_cycle_w(lab)
    require(
        len(v) == K and sum(v) == A and all((e >= 1 for e in v)),
        'len(v) == K and sum(v) == A and all((e >= 1 for e in v))',
    )
    w = ws[0]
    n, q = (w.numerator, w.denominator)
    g = delta // q
    require(delta % q == 0, 'delta % q == 0')
    rv = rho(v)
    require(rv % g == 0, 'rv % g == 0')
    p = rv // g * pow(n, -1, q) % q if q != 1 else 1
    if p == 0:
        p = q
    p += ((1 - p) * pow(q, -1, 6) % 6) * q
    require(p % 6 == 1, 'initial slope class is prime to six with h=j=0')
    b = F(rv, delta) - p * w
    require(b.denominator == 1, 'b.denominator == 1')
    y = p * w + b
    y0 = y
    b0 = b
    h = j = 0
    C = p
    target_pos = 0
    out = []
    for i, s in enumerate(lab):
        k = s + 2
        chunk = v[target_pos : target_pos + k]
        target_pos += k
        yn, actual = T_word(y, k)
        require(actual == chunk, 'actual == chunk')
        anew = sum(chunk)
        pnew = p * F(2) ** (s + 4 - anew)
        bnew = F(3**k * b + rho(chunk), 2**anew) - F(pnew * (0, 1, 5)[s], 2 ** (s + 4))
        require(
            yn == pnew * ws[(i + 1) % len(lab)] + bnew,
            'yn == pnew * ws[(i + 1) % len(lab)] + bnew',
        )
        h += s + 4 - anew
        out.append([s, chunk, str(pnew), str(bnew), h])
        y, p, b = (yn, pnew, bnew)
    require(
        y == y0 and h == 0 and (p == C) and (b == b0) and (b.denominator == 1),
        'y == y0 and h == 0 and (p == C) and (b == b0) and (b.denominator == 1)',
    )
    require(y == F(rv, delta), 'y == F(rv, delta)')
    return {
        'lab': ''.join(map(str, lab)),
        'K': K,
        'A': A,
        'g': g,
        'q': q,
        'slope': str(C),
        'intercept': str(b),
        'target': v,
        'target_primitive_length': len(primitive(v)),
        'target_blocks': sum((e > 1 for e in v)),
        'source_blocks': A - K,
        'rows': out,
    }


def zerochart(lab, v):
    """BFS in inverse exponents 2,3 mod smooth-free numerator of w."""
    K, A = src_counts(lab)
    delta = 2**A - 3**K
    w = src_cycle_w(lab)[0]
    n, q = (w.numerator, w.denominator)
    m = n
    for prime in (2, 3):
        while m % prime == 0:
            m //= prime
    y = F(rho(v), delta)
    for _ in range(K):
        if y > 1:
            break
        y, _ = T_word(y, 1)
        v = v[1:] + v[:1]
    require(y > 1, 'y > 1')
    if m == 1:
        path = []
    else:
        start = y.numerator * pow(y.denominator, -1, m) % m
        queue = deque([start])
        prev = {start: None}
        in3 = pow(3, -1, m)
        while queue and 1 not in prev:
            x = queue.popleft()
            for e in (2, 3):
                z = (2**e * x - 1) * in3 % m
                if z not in prev:
                    prev[z] = (x, e)
                    queue.append(z)
        require(1 in prev, '1 in prev')
        path = []
        x = 1
        while prev[x] is not None:
            x, e = prev[x]
            path.append(e)
        path = path[::-1]
    yy = y
    for e in path:
        yy = (2**e * yy - 1) / 3
    p = (yy - 1) / w
    den = p.denominator
    for prime in (2, 3):
        while den % prime == 0:
            den //= prime
    require(den == 1 and p > 0, 'den == 1 and p > 0')
    hit, word = T_word(yy, len(path))
    require(hit == y and word == path[::-1], 'hit == y and word == path[::-1]')
    hit, word = T_word(y, K)
    require(hit == y and word == v, 'hit == y and word == v')
    return {
        'modulus': m,
        'inverse_path': path,
        'preperiod': list(reversed(path)),
        'zero_slope': str(p),
        'zero_start': str(yy),
        'period': v,
    }
