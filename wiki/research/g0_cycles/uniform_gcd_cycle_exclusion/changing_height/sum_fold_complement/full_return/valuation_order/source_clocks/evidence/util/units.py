"""Closed ordinary pair clocks and the two-step reversal-unit recurrence.

Rational controls are explicitly distinguished from integer sources.  No
finite search here is an exclusion theorem.
"""
from fractions import Fraction as F

def val(x, p):
    x = F(x)
    if not x:
        raise ArithmeticError('Failed exact check: x')
    a, b = (abs(x.numerator), x.denominator)
    z = 0
    while a % p == 0:
        a //= p
        z += 1
    while b % p == 0:
        b //= p
        z -= 1
    return z

def build(H, blocks, multiplier=3, forcing=1):
    B = 1 << H
    p, f = (multiplier, forcing)
    if not len(blocks) % 2:
        raise ArithmeticError('Failed exact check: len(blocks) % 2')
    rho = val(B * B - 1, p)
    C = (B * B - 1) // p ** rho
    x, y = ([F(1), F(0), F(0)], [F(0), F(1), F(0)])
    info = []
    for word in blocks:
        if not (word[-1] > H and all((e >= 1 for e in word))):
            raise ArithmeticError('Failed exact check: word[-1] > H and all((e >= 1 for e in word))')
        R = A = 0
        for j, e in enumerate(word):
            R, A = (p * R + (1 << A), A + e)
            ex, ey = (e, e) if j < len(word) - 1 else (e + H, e - H)
            x = [p * z / (1 << ex) for z in x]
            y = [p * z / (1 << ey) for z in y]
            x[2] += F(f, 1 << ex)
            y[2] += F(f, 1 << ey)
            if j == len(word) - 1:
                x, y = (y, x)
        info.append(dict(m=len(word), A=A, T=A - H, R=R))
    if not x[0] == y[1] == 0:
        raise ArithmeticError('Failed exact check: x[0] == y[1] == 0')
    l = (x[1] * y[2] + x[2]) / (1 - x[1] * y[0])
    sig = y[0] * l + y[2]
    if l <= 0 or sig <= 0:
        return None
    first = (l, sig)
    vertices = []
    for word, z in zip(blocks, info):
        delta = l - sig
        if not delta > 0:
            raise ArithmeticError('Failed exact check: delta > 0')
        if not val(delta, p) == rho:
            raise ArithmeticError('Failed exact check: val(delta, p) == rho')
        if not val(delta, 2) == z['T']:
            raise ArithmeticError("Failed exact check: val(delta, 2) == z['T']")
        u = delta / (p ** rho * (1 << z['T']))
        if not val(u, p) == val(u, 2) == 0:
            raise ArithmeticError('Failed exact check: val(u, p) == val(u, 2) == 0')
        vertices.append(dict(l=l, sig=sig, u=u, W=l - B * sig))
        for j, e in enumerate(word):
            ex, ey = (e, e) if j < len(word) - 1 else (e + H, e - H)
            if not (val(p * l + f, 2) == ex and val(p * sig + f, 2) == ey):
                raise ArithmeticError('Failed exact check: val(p * l + f, 2) == ex and val(p * sig + f, 2) == ey')
            l, sig = ((p * l + f) / (1 << ex), (p * sig + f) / (1 << ey))
            if j == len(word) - 1:
                l, sig = (sig, l)
    if not (l, sig) == first:
        raise ArithmeticError('Failed exact check: (l, sig) == first')
    r = len(blocks)
    coefficients = []
    grids = []
    for i, z in enumerate(info):
        prev, nxt = ((i - 1) % r, (i + 1) % r)
        up, un = (vertices[prev]['u'], vertices[nxt]['u'])
        D = B * B * (1 << z['T'] + info[nxt]['T'])
        N = p ** (z['m'] + info[prev]['m'])
        if not D * un == N * up + f * C * z['R']:
            raise ArithmeticError("Failed exact check: D * un == N * up + f * C * z['R']")
        if not C * vertices[i]['sig'] == (1 << z['T']) * vertices[i]['u'] + p ** info[prev]['m'] * up:
            raise ArithmeticError("Failed exact check: C * vertices[i]['sig'] == (1 << z['T']) * vertices[i]['u'] + p ** info[prev]['m'] * up")
        coefficients.append(F(N, D))
        grids.append((1 << z['T']) * vertices[i]['u'] + p ** info[prev]['m'] * up)
    denominators = {v['u'].denominator for v in vertices}
    if not len(denominators) == 1:
        raise ArithmeticError('Failed exact check: len(denominators) == 1')
    common_denominator = denominators.pop()
    whole_denominator = abs((1 << 2 * sum((z['A'] for z in info))) - p ** (2 * sum((z['m'] for z in info))))
    if not whole_denominator % common_denominator == 0:
        raise ArithmeticError('Failed exact check: whole_denominator % common_denominator == 0')
    numerator_gain, denominator_gain, kernel = (1, 1, 0)
    vertex = 0
    for _ in range(r):
        i = (vertex + 1) % r
        nxt = (i + 1) % r
        D = B * B * (1 << info[i]['T'] + info[nxt]['T'])
        N = p ** (info[i]['m'] + info[vertex]['m'])
        kernel = N * kernel + denominator_gain * info[i]['R']
        numerator_gain *= N
        denominator_gain *= D
        vertex = nxt
    if not vertex == 0:
        raise ArithmeticError('Failed exact check: vertex == 0')
    if not vertices[0]['u'] == F(f * C * kernel, denominator_gain - numerator_gain):
        raise ArithmeticError("Failed exact check: vertices[0]['u'] == F(f * C * kernel, denominator_gain - numerator_gain)")
    for i, z in enumerate(info):
        nxt = (i + 1) % r
        if not ((1 << z['T']) * grids[nxt] - p ** z['m'] * grids[i]) / C == f * z['R'] - p ** rho * (1 << z['T'] + info[nxt]['T']) * vertices[nxt]['u']:
            raise ArithmeticError("Failed exact check: ((1 << z['T']) * grids[nxt] - p ** z['m'] * grids[i]) / C == f * z['R'] - p ** rho * (1 << z['T'] + info[nxt]['T']) * vertices[nxt]['u']")
    return dict(H=H, rho=rho, C=C, info=info, vertices=vertices, coefficients=coefficients)
