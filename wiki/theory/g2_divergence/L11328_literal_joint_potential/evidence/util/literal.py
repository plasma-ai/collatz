"""Exact ordinary prefixes, literal partial clearings and complete contents.

Only integers and Fraction are used. A finite guard raises on exhaustion;
it never supplies a bound for an unexamined tail. The full-depth calculation
is restricted to positive 3x+1 sources actually reaching the known cycle.
"""

from fractions import Fraction as F
from math import gcd
from pathlib import Path


def need(condition, reason):
    if not condition:
        raise ArithmeticError(reason)


def order(value, prime):
    need(value != 0, 'valuation of a nonzero integer')
    value = abs(value)
    out = 0
    while value % prime == 0:
        value //= prime
        out += 1
    return out


def val2(value):
    return order(value, 2)


def history(n, length, native=3):
    need(native in (3, 5) and length >= 0, 'declared native map and length')
    x, s, C, floor = n, 0, 0, True
    result = []
    for t in range(length + 1):
        need(native**s * n + C == 2**t * x, 'complete affine prefix')
        result.append(dict(n=n, t=t, N=t, x=x, X=x, s=s, C=C, p=native, floor=floor))
        if x % 2:
            x = (native * x + 1) // 2
            C = native * C + 2**t
            s += 1
        else:
            x //= 2
        floor = floor and x >= n
    return result


def original(n, endpoint, native=3):
    z = history(n, endpoint, native)[-1]
    return {key: z[key] for key in ('n', 'N', 'X', 's', 'C', 'floor')}


def complete_history(n):
    need(n > 0, 'positive original for full depth')
    x, length = n, 0
    while x != 1:
        need(length < 20000, 'finite convergence guard exhausted')
        x = (3 * x + 1) // 2 if x % 2 else x // 2
        length += 1
    rows = history(n, length)
    # D(1)=3 on the exact 1,2 cycle; thereafter use the entire future suffix.
    depth = [0] * len(rows)
    depth[-1] = 3
    for t in range(length - 1, -1, -1):
        depth[t] = max(3 * order(rows[t]['x'] + 1, 2), depth[t + 1] - 2)
    return rows, depth


def partial_rows(z, offset, native=3):
    donor = z['N'] - offset
    if donor < 0:
        return {}
    cycle = (1, 2) if native == 3 else (1, 3, 8, 4, 2)
    rounds, position = divmod(donor, len(cycle))
    Y = cycle[position]
    r = rounds * sum(v % 2 for v in cycle) + sum(v % 2 for v in cycle[:position])
    a = z['s'] - r
    if a <= 0:
        return {}
    numerator = native**a * Y - z['X']
    if numerator <= 0:
        return {}
    need(numerator % native != 0, 'reduced positive initial center')
    center = F(numerator, native**a)
    q, k, Cw, word = a, 0, 0, []
    result = {}
    while True:
        if q:
            while numerator % 2 == 0:
                numerator //= 2
                k += 1
                word.append(0)
        need(k < 10000, 'finite clearing guard exhausted')
        need(
            2**k * numerator == native**a * Y - z['X'] + native**q * Cw,
            'entire partial clearing identity',
        )
        if q:
            need(numerator % 2 and numerator % native, 'positive conductor units')
        result[q] = dict(
            z,
            offset=offset,
            Y=Y,
            r=r,
            a=a,
            q=q,
            p=numerator,
            k=k,
            Cw=Cw,
            c=center,
            word=tuple(word),
            multiplier=native,
        )
        if q == 0:
            break
        need((numerator + native ** (q - 1)) % 2 == 0, 'literal odd clearing step')
        numerator = (numerator + native ** (q - 1)) // 2
        Cw = native * Cw + 2**k
        k += 1
        q -= 1
        word.append(1)
    for q in range(1, a + 1):
        before, after = result[q], result[q - 1]
        need(
            2 ** after['k'] * after['p']
            == 2 ** before['k'] * (before['p'] + native ** (q - 1)),
            'exact level weight',
        )
    return result


def level_row(left, right, native=3):
    need(
        left['n'] == right['n'] and left['q'] == right['q'], 'fixed original and level'
    )
    Wl = 2 ** (left['N'] + left['k']) * left['p']
    Wr = 2 ** (right['N'] + right['k']) * right['p']
    raw = (
        Wr * native ** left['s'] - Wl * native ** right['s'],
        Wr * left['C'] - Wl * right['C'],
    )
    divisor = native ** left['q']
    need(all(v % divisor == 0 for v in raw), 'full forced conductor divides')
    return tuple(v // divisor for v in raw)


def pair(left, right, z):
    raw = level_row(left, right, z['p'])
    need(raw[0] != 0, 'nonconstant original direction')
    G = gcd(*raw) * (1 if raw[0] > 0 else -1)
    A, B = (v // G for v in raw)
    E = A * left['n'] + B
    if E == 0:
        return None
    nu = val2(E)
    la, lb = 2 ** z['t'] * A, z['p'] ** z['s'] * B - A * z['C']
    g = gcd(la, lb)
    need(
        g == 2 ** min(z['t'] + val2(A), nu) * z['p'] ** min(z['s'], order(A, z['p'])),
        'complete local content formula',
    )
    return dict(
        G=G,
        ray=(A, B),
        E=E,
        nu=nu,
        H=A + abs(B),
        Q=F(2**nu, A + abs(B)),
        g=g,
        local=(la // g, lb // g),
        price=max(la // g, abs(lb // g)),
    )


def output_path(name):
    path = Path(__file__).resolve().parents[1] / 'output' / name
    path.parent.mkdir(parents=True, exist_ok=True)
    return path
