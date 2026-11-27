"""Exact finite mathematical checks; see the owning evidence page."""

from checking import require
from fractions import Fraction as F
from importlib.util import module_from_spec, spec_from_file_location
from itertools import product
from math import gcd, lcm
from pathlib import Path
import json
import sys
from sympy import Matrix
from word import deposit, log2, prefix, realizes

def normalize(u, v, k):
    d = lcm(u.denominator, v.denominator)
    require(d & d - 1 == 0, 'd & d - 1 == 0')
    a, b = (int(u * d), int(v * d))
    g = gcd(a, b)
    p = k + d.bit_length() - 1
    h = g
    while h % 2 == 0:
        h //= 2
        p -= 1
    return (a // g, b // g, p)

def floor_log_rat(q):
    if q <= 0:
        return None
    j = q.numerator.bit_length() - q.denominator.bit_length()
    if j >= 0:
        return j if q.numerator >= q.denominator * 2 ** j else j - 1
    return j if q.numerator * 2 ** (-j) >= q.denominator else j - 1

def retained_forms():
    repo = next(p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').exists())
    path = repo / 'wiki/theory/g1_tower/L1451_affine_carry_certificates/evidence/main.py'
    spec = spec_from_file_location('retained_carry', path)
    m = module_from_spec(spec)
    spec.loader.exec_module(m)
    data = json.loads(path.with_name('witnesses.json').read_text())
    for rec in data:
        word = list(map(int, rec['word']))
        rows = m.anchors(word)
        wins = rec['windows']
        ds, ks, cs = zip(*(m.composed(rows, a, b) for a, b in wins))
        powers, carries = m.prefix_data(word)
        banks = [m.affine_bank(powers, carries, *rows[a][:2]) for a, b in wins]
        scales = [3 ** (d - min(ds)) for d in ds]
        results = []
        for vhex in rec['annihilators_hex']:
            vec = [int(s, 16) for s in vhex]
            require(sum((x * y for x, y in zip(vec, cs))) == 0, 'sum((x * y for x, y in zip(vec, cs))) == 0')
            u, v = m.affine_image(vec, scales, banks)
            a, b, k = normalize(u, v, min(ks))
            require(gcd(a, b) == 1, 'gcd(a, b) == 1')
            root_free = abs(a) >= 2
            require(root_free, 'retained form has noninteger root')
            bound = F(2 ** k - abs(b), abs(a))
            results.append(dict(slope_bits=abs(a).bit_length(), root_free=root_free, precision=k, surplus=round(k - log2(abs(a) + abs(b)), 3), single_floor_log2=floor_log_rat(bound)))
        print('retained', rec['family'], 'pair floor', rec['floor_log2'], results)

def weighted_phases(d0=12, r=3, k=3, start=0):
    word = sum(([1] * (d0 + i) + [0] for i in range(80)), [])
    length = d0 + 6
    total = r * k * length
    blocks = [word[start + j * length:start + (j + 1) * length] for j in range(r * k)]
    require(len({sum(w) for w in blocks}) == 1, 'len({sum(w) for w in blocks}) == 1')
    odd = sum(blocks[0])
    p, q = (3 ** odd, 2 ** length)
    deposits = [deposit(w)[1] for w in blocks]
    mat = Matrix([[deposits[j + h * k] - deposits[h * k] for h in range(r)] for j in range(1, k)])
    kernel = mat.nullspace()
    require(kernel, 'kernel')
    coeff = kernel[0]
    den = lcm(*(F(x).denominator for x in coeff))
    coeff = [int(x * den) for x in coeff]
    g = gcd(*coeff)
    coeff = [x // g for x in coeff]
    if coeff[0] < 0:
        coeff = [-x for x in coeff]
    require(coeff == [19683, 17710, 19683], 'three-phase weight fixture')
    sums = [sum((coeff[h] * deposits[j + h * k] for h in range(r))) for j in range(k)]
    require(len(set(sums)) == 1, 'len(set(sums)) == 1')
    u = v = F(0)
    for h in range(r):
        for j, sgn in [(k - 2, -1), (k - 1, 1)]:
            t = start + (j + h * k) * length
            o, e = deposit(word[:t])
            u += sgn * coeff[h] * F(3 ** o, 2 ** t)
            v += sgn * coeff[h] * F(3 ** o + e, 2 ** t)
    a, b, kprec = normalize(u, v, length)
    end = start + r * k * length
    end_odd, end_e = deposit(word[:end])
    m = (-1 - end_e * pow(3 ** end_odd, -1, 2 ** end)) % 2 ** end
    require(realizes(m, word[:end]), 'realizes(m, word[:end])')
    require((a * m + b) % 2 ** kprec == 0, '(a * m + b) % 2 ** kprec == 0')
    root_free = abs(a) >= 2 or -F(b, a) <= 0
    print('weighted phases', dict(d0=d0, L=length, r=r, k=k, offsets=[w.index(0) for w in blocks], weights=coeff, weight_height_bits=max((abs(x).bit_length() for x in coeff)), precision=kprec, surplus=round(kprec - log2(abs(a) + abs(b)), 3), root_free=root_free, root_sign=a * b < 0, slope_bits=abs(a).bit_length()))

def egcd(a, b):
    old_r, r = (a, b)
    old_s, s = (1, 0)
    old_t, t = (0, 1)
    while r:
        q = old_r // r
        old_r, r = (r, old_r - q * r)
        old_s, s = (s, old_s - q * s)
        old_t, t = (t, old_t - q * t)
    if old_r < 0:
        return (-old_r, -old_s, -old_t)
    return (old_r, old_s, old_t)

def integer_kernel(rows, n):
    basis = Matrix.eye(n)
    for row in rows:
        a = list(Matrix([row]) * basis)
        dim = len(a)
        transform = Matrix.eye(dim)
        for j in range(1, dim):
            x, y = (a[0], a[j])
            if x == 0 and y == 0:
                continue
            g, s, t = egcd(x, y)
            c0, cj = (transform[:, 0], transform[:, j])
            transform[:, 0] = s * c0 + t * cj
            transform[:, j] = -(y // g) * c0 + x // g * cj
            a[0], a[j] = (g, 0)
        if any(a):
            basis = basis * transform[:, 1:]
    require(Matrix(rows) * basis == Matrix.zeros(len(rows), basis.cols), 'Matrix(rows) * basis == Matrix.zeros(len(rows), basis.cols)')
    return basis

def gauss(basis):
    u, v = basis
    for _ in range(10000):
        if sum((x * x for x in v)) < sum((x * x for x in u)):
            u, v = (v, u)
        den = sum((x * x for x in u))
        dot = sum((x * y for x, y in zip(u, v)))
        q = (2 * dot + den) // (2 * den)
        if q == 0:
            return (u, v)
        v = tuple((y - q * x for x, y in zip(u, v)))
    raise RuntimeError('Gauss reduction did not terminate')

def four_phase_repair():
    word = sum(([1] * (4 + i) + [0] for i in range(150)), [])
    for i in [12, 20, 40]:
        depth = 4 + i
        start = 4 * i + i * (i - 1) // 2 + i
        length = depth + 7
        r, k = (4, 3)
        blocks = [word[start + j * length:start + (j + 1) * length] for j in range(r * k)]
        require(all((sum(b) == length - 1 for b in blocks)), 'all((sum(b) == length - 1 for b in blocks))')
        deposits = [deposit(b)[1] for b in blocks]
        rows = [[deposits[j + h * k] - deposits[h * k] for h in range(r)] for j in range(1, k)]
        ker = integer_kernel(rows, r)
        require(ker.cols == 2, 'ker.cols == 2')
        forms = []
        for col in range(ker.cols):
            u = v = F(0)
            for h in range(r):
                for j, sgn in [(k - 2, -1), (k - 1, 1)]:
                    t = start + (j + h * k) * length
                    o, e = deposit(word[:t])
                    u += int(sgn * ker[h, col]) * F(3 ** o, 2 ** t)
                    v += int(sgn * ker[h, col]) * F(3 ** o + e, 2 ** t)
            forms.append((u, v))
        denominator = lcm(*(z.denominator for pair in forms for z in pair))
        raw = [tuple((int(z * denominator) for z in pair)) for pair in forms]
        require(raw[0][0] * raw[1][1] - raw[0][1] * raw[1][0] != 0, 'raw[0][0] * raw[1][1] - raw[0][1] * raw[1][0] != 0')
        reduced = gauss(raw)
        require(abs(reduced[0][0] * reduced[1][1] - reduced[0][1] * reduced[1][0]) == abs(raw[0][0] * raw[1][1] - raw[0][1] * raw[1][0]), 'abs(reduced[0][0] * reduced[1][1] - reduced[0][1] * reduced[1][0]) == abs(raw[0][0] * raw[1][1] - raw[0][1] * raw[1][0])')
        end = start + r * k * length
        end_odd, end_e = deposit(word[:end])
        m = (-1 - end_e * pow(3 ** end_odd, -1, 2 ** end)) % 2 ** end
        require(realizes(m, word[:end]), 'realizes(m, word[:end])')
        answers = []
        for a, b in reduced:
            u, v, prec = normalize(F(a, denominator), F(b, denominator), length)
            require((u * m + v) % 2 ** prec == 0, '(u * m + v) % 2 ** prec == 0')
            answers.append(dict(precision=prec, surplus=round(prec - log2(abs(u) + abs(v)), 3), root_free=abs(u) >= 2 or F(-v, u) <= 0, slope_bits=abs(u).bit_length()))
        print('four-phase whole integer kernel', dict(anchor_index=i, start=start, L=length), answers)
