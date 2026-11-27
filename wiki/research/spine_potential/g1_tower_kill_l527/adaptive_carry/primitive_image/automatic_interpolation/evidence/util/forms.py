"""Exact first tests. Exploratory heights are displayed, never universal bounds."""
from fractions import Fraction as F
from math import gcd, log2
import json
from pathlib import Path
from flint import fmpq, fmpq_mat
Q = F(2, 3)
OUT = Path(__file__).resolve().parents[1] / 'output'

def v2(n):
    if not n:
        raise ValueError('valuation of zero')
    n = abs(n)
    return (n & -n).bit_length() - 1

def vq(x):
    return v2(x.numerator) - v2(x.denominator)

def lg(n):
    n = abs(n)
    b = n.bit_length()
    return log2(n) if b < 1000 else b - 60 + log2(n >> b - 60)

def tm(i):
    return i.bit_count() & 1

def depths(kind, count=1500):
    d = [4]
    for i in range(count - 1):
        inc = 1 if kind == 'ap' else 1 + (i % 2 if kind == 'period2' else tm(i))
        d.append(d[-1] + inc)
    return d

def clocks(d, n, count):
    k = [0]
    for j in range(1, count):
        k.append(k[-1] + d[n + j])
    return k

def residue(k, g, prec):
    mod = 1 << prec
    val = 0
    for j, kj in enumerate(k):
        if kj + g * j >= prec:
            return val % mod
        val += (1 << kj + g * j) * pow(pow(3, kj, mod), -1, mod)
    raise ValueError('insufficient suffix')

def primitive(u, v):
    den = u.denominator * v.denominator // gcd(u.denominator, v.denominator)
    a, b = (int(u * den), int(v * den))
    content = gcd(a, b)
    return (a // content, b // content, den, content)

def solve(a, b):
    m = fmpq_mat([[fmpq(x.numerator, x.denominator) for x in row] for row in a])
    rhs = fmpq_mat([[fmpq(x.numerator, x.denominator)] for x in b])
    s = m.solve(rhs)
    return [F(int(s[i, 0].numerator), int(s[i, 0].denominator)) for i in range(len(b))]

def pade(e, degree):
    n = degree
    b = [F(1)] + solve([[e[k - i] for i in range(1, n + 1)] for k in range(n + 1, 2 * n + 1)], [-e[k] for k in range(n + 1, 2 * n + 1)])
    if not all((sum((b[i] * e[k - i] for i in range(n + 1))) == 0 for k in range(n + 1, 2 * n + 1))):
        raise RuntimeError('exact check failed')
    a = [sum((b[i] * e[k - i] for i in range(k + 1))) for k in range(n + 1)]
    return primitive(sum(b), -sum(a))

def pullback(d, n, g, u, v, local_val):
    s = t = e = 0
    for j in range(n):
        e = 3 ** d[j] * e + (2 ** g - 1) * 2 ** t
        s += d[j]
        t += g + d[j + 1]
    a = -u * 3 ** (d[n] + s)
    b = v * (2 ** g - 1) * 2 ** t - u * 3 ** d[n] * e
    a, b = (a, a + 2 ** d[0] * b)
    content = gcd(a, b)
    a //= content
    b //= content
    val = local_val + t + d[0] - v2(content)
    height = abs(a) + abs(b)
    return dict(global_v=val, global_h_bits=height.bit_length(), global_margin=round(val - lg(height), 3), pullback_content_bits=content.bit_length(), root_positive_integer=a != 0 and -b % a == 0 and (-b // a > 0))

def record(d, n, g, u, v, k, tag, prec=None):
    prec = prec or k[-2] + g * (len(k) - 2)
    al = residue(k, g, prec)
    r = (u * al + v) % (1 << prec)
    if r == 0:
        raise RuntimeError((tag, 'precision cap'))
    val = v2(r)
    row = dict(tag=tag, anchor=n, depth=d[n], valuation=val, local_h_bits=(abs(u) + abs(v)).bit_length(), local_margin=round(val - lg(abs(u) + abs(v)), 3))
    row.update(pullback(d, n, g, u, v, val))
    return row

def poly_product(roots):
    b = [F(1)]
    for z in roots:
        c = [F(0)] * (len(b) + 1)
        for i, bi in enumerate(b):
            c[i] += bi
            c[i + 1] -= z * bi
        b = c
    return b

def hp_period2(d, n, g, N):
    D = d[n]
    q = Q ** 6
    x = 2 ** (2 * g) * Q ** (2 * D - 2)
    xs = [x, x * Q ** 3]
    c = 2 ** g * Q ** (D + 1)
    beta = poly_product([xr * q ** k for xr in xs for k in range(2 * N + 1, 3 * N + 1)])
    b = [bi / q ** (i * (i - 1) // 2) for i, bi in enumerate(beta)]
    ee = [[q ** (j * (j + 1) // 2) * xr ** j for j in range(3 * N + 2)] for xr in xs]
    for e in ee:
        if not all((sum((b[i] * e[k - i] for i in range(2 * N + 1))) == 0 for k in range(2 * N + 1, 3 * N + 1))):
            raise RuntimeError('exact check failed')
    a = [sum((b[i] * (ee[0][k - i] + c * ee[1][k - i]) for i in range(k + 1))) for k in range(2 * N + 1)]
    u, v, den, content = primitive(sum(b), -sum(a))
    if not (den % 2 == 1 and content % 2 == 1):
        raise RuntimeError('exact check failed')
    k = clocks(d, n, 6 * N + 60)
    row = record(d, n, g, u, v, k, f'period2_hp_N{N}', k[6 * N + 8] + g * (6 * N + 8))
    predicted = 21 * N * N + (6 * D + 18 + 6 * g) * N + 2 * D + 4 + 2 * g
    if not row['valuation'] == predicted:
        raise RuntimeError((row, predicted))
    row['local_odd_content_bits'] = content.bit_length()
    return row

def direct_tests():
    out = []
    for kind in ('ap', 'period2'):
        d = depths(kind)
        for n in (4, 8, 12):
            for N in (4, 8, 12, 16):
                k = clocks(d, n, 2 * N + 60)
                e = [2 ** j * Q ** k[j] for j in range(2 * N + 1)]
                u, v, den, content = pade(e, N)
                row = record(d, n, 1, u, v, k, f'{kind}_scalar_N{N}', k[2 * N + 8] + 2 * N + 8)
                row['local_content_bits'] = content.bit_length()
                out.append(row)
    d = depths('period2')
    for n in (4, 8, 12):
        for N in (1, 2, 4, 8):
            out.append(hp_period2(d, n, 1, N))
    return out

def tm_blocks():
    d = depths('tm')
    for n in (0, 12, 20, 40):
        D = d[n]
        s = n // 4
        k = clocks(d, n, 401)
        for l in range(100):
            vals = [12 * l * l + (4 * D + 3) * l, 12 * l * l + (4 * D + 9) * l + D + 1 + tm(s + l), 12 * l * l + (4 * D + 15) * l + 2 * D + 4 + tm(s + l), 12 * l * l + (4 * D + 21) * l + 3 * D + 9]
            if not k[4 * l:4 * l + 4] == vals:
                raise RuntimeError('exact check failed')
    out = []
    for n in (12, 20, 40):
        for block in (2, 4):
            for N in (2, 4, 8, 12):
                k = clocks(d, n, block * (2 * N + 16) + 1)
                e = [sum((2 ** j * Q ** k[j] for j in range(block * l, block * (l + 1)))) for l in range(2 * N + 1)]
                u, v, den, content = pade(e, N)
                row = record(d, n, 1, u, v, k, f'tm_block{block}_N{N}', k[block * (2 * N + 8)] + block * (2 * N + 8))
                row['local_content_bits'] = content.bit_length()
                out.append(row)
    return out

def perturbative():
    out = []
    d = depths('tm')
    for n in (12, 20, 40):
        D = d[n]
        for h in (1, 2):
            actual = clocks(d, n, 180)
            template = [j * D + h * j * (j + 1) // 2 for j in range(180)]
            j = next((j for j in range(1, 10) if actual[j] != template[j]))
            delta_v = j + min(actual[j], template[j])
            if not j <= 3:
                raise RuntimeError('exact check failed')
            for N in (2, 4, 8, 16):
                q = Q ** h
                x = 2 * Q ** D
                beta = poly_product([q ** k for k in range(N + 1, 2 * N + 1)])
                b = [bi / q ** (i * (i - 1) // 2) * x ** i for i, bi in enumerate(beta)]
                e = [q ** (j * (j + 1) // 2) * x ** j for j in range(N + 1)]
                a = [sum((b[i] * e[k - i] for i in range(k + 1))) for k in range(N + 1)]
                u, v, den, content = primitive(sum(b), -sum(a))
                row = record(d, n, 1, u, v, actual, f'tm_template_h{h}_N{N}', actual[80] + 80)
                if not row['valuation'] == delta_v:
                    raise RuntimeError('exact check failed')
                out.append(row)
    return out
if __name__ == '__main__':
    import sys
    mode = sys.argv[1]
    f = {'direct': direct_tests, 'blocks': tm_blocks, 'perturb': perturbative}[mode]
    result = f()
    (OUT / (mode + '.json')).write_text(json.dumps(result, indent=2) + '\n')
