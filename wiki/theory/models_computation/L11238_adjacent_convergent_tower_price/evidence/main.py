"""Exact formal convergents and complete ordinary-source affine prices."""
import os
for key in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ[key] = '1'
import json
import math
from fractions import Fraction as F
from pathlib import Path

import flint

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
P, Q, R = 243, 128, 115
U = F(Q, P)
Z = flint.fmpz_poly([0, 1])


def need(test, message):
    if not test:
        raise ValueError(message)


def primitive_pair(a, b):
    den = math.lcm(*(int(x.denominator) for x in a + b))
    aa, bb = [[int(x * den) for x in c] for c in (a, b)]
    g = math.gcd(*(aa + bb))
    if bb[0] < 0:
        g = -g
    return [x // g for x in aa], [x // g for x in bb]


def convergents(signs):
    """CF of X^-1 f(X^-1), retaining only contacts inside the known prefix."""
    size = len(signs)
    numer = flint.fmpq_poly(list(reversed(signs)))
    denom = flint.fmpq_poly([0] * size + [1])
    am2, am1 = flint.fmpq_poly([0]), flint.fmpq_poly([1])
    bm2, bm1 = flint.fmpq_poly([1]), flint.fmpq_poly([0])
    rows = []
    while denom:
        quotient, rem = divmod(numer, denom)
        a, b = quotient * am1 + am2, quotient * bm1 + bm2
        d = b.degree()
        if d > size // 2 + 1:
            # This last denominator can still identify its predecessor's contact.
            rows.append(dict(d=d))
            break
        if d >= 1:
            need(a.degree() <= d - 1, 'proper Laurent convergent')
            aa = [-a[d - 1 - i] for i in range(d)]
            bb = [b[d - i] for i in range(d + 1)]
            aa, bb = primitive_pair(aa, bb)
            rows.append(dict(d=d, a=aa, b=bb))
        numer, denom = denom, rem
        am2, am1 = am1, a
        bm2, bm1 = bm1, b
    verified = []
    for row, nxt in zip(rows, rows[1:]):
        d, dn, a, b = row['d'], nxt['d'], row['a'], row['b']
        contact = d + dn - 1
        if contact >= size:
            continue
        need(max(len(flint.fmpz_poly(a)), len(flint.fmpz_poly(b)) - 1) == d,
             'exact type: max(deg a+1, deg b)=d')
        residual = []
        for i in range(contact + 1):
            residual.append((a[i] if i < len(a) else 0) +
                            sum(b[j] * signs[i - j] for j in range(min(i, d) + 1)))
        need(not any(residual[:contact]) and residual[contact] != 0, 'CF1 exact contact')
        need(sum(map(abs, b)) ** 2 <= (d + 1) ** 2 * d ** d, 'CF3 primitive cofactor bound')
        need(max(map(abs, b)) ** 2 <= d ** d, 'coefficient Hadamard bound')
        need(sum(map(abs, a)) <= d * sum(map(abs, b)), 'numerator coefficient cost')
        if 'a' in nxt:
            cross = flint.fmpz_poly(nxt['a']) * flint.fmpz_poly(b) - flint.fmpz_poly(a) * flint.fmpz_poly(nxt['b'])
            need(cross.degree() == contact and len([c for c in cross if c]) == 1,
                 'CF2 monomial cross determinant')
            row['cross_constant'] = int(cross[contact])
        row['contact'] = contact
        row['next_d'] = dn
        verified.append(row)
    return verified


def inflate(coeffs, scale):
    result = [0] * ((len(coeffs) - 1) * scale + 1)
    for i, c in enumerate(coeffs):
        result[i * scale] = c
    return flint.fmpz_poly(result)


def eval_rat(poly, ratio):
    value = F(0)
    for c in reversed(list(poly)):
        value = value * ratio + int(c)
    return value


def morph(signs, level):
    return [a * (-1 if j.bit_count() % 2 else 1) for a in signs for j in range(1 << level)]


def make_source(eta):
    total, power = 0, 1
    for e in eta:
        total = P * total + ((17 + e) // 2) * power
        power *= Q
    t = total * pow(pow(P, len(eta), power), -1, power) % power
    need(t > 0, 'positive finite ordinary realizer')
    return t, power


def full_form(row, prefix, level):
    scale, n, d = 1 << level, len(prefix), row['d']
    bp = inflate(row['b'], scale)
    ap = inflate(row['a'], scale)
    block = flint.fmpz_poly([1])
    for j in range(level):
        block *= 1 - Z ** (1 << j)
    aa = 3105 * bp
    cc = (7263 - 230 * flint.fmpz_poly(prefix)) * bp + 230 * Z ** n * block * ap
    degree = max(aa.degree(), cc.degree())
    safe = n + scale * d - (1 if n else 0)
    need(degree <= safe, 'complete denominator including empty prefix')
    av, cv = [eval_rat(c, U) * P ** degree for c in (aa, cc)]
    need(av.denominator == cv.denominator == 1, 'all rational denominators cleared')
    return int(av), int(cv), degree


def transport(rows, tail, prefix, level):
    scale = 1 << level
    horizon = max(row['contact'] for row in rows)
    eta = prefix + morph(tail[:horizon], level)
    t0, modulus = make_source(eta)
    results = []
    for lift in (0, -1, 1):
        t = t0 + lift * modulus
        original = 36 * t - 5
        for e in eta:
            v = P * t - (17 + e) // 2
            need(v % Q == 0, 'every ordinary endpoint is integral')
            t = v // Q
            need((t > 0) == (lift != -1), 'sign of every endpoint')
        forms = []
        for row in rows:
            aa, cc, degree = full_form(row, prefix, level)
            value = aa * original + cc
            count = len(prefix) + scale * row['contact']
            need(value % (2 * Q ** count) == 0, 'complete physical conductor')
            content = math.gcd(aa, cc)
            primitive_value = aa // content * original + cc // content
            need(content * primitive_value == value, 'full primitive affine refund')
            v2g = (content & -content).bit_length() - 1
            precision = 1 + 7 * count - v2g
            if primitive_value and precision >= 0:
                need(primitive_value % (1 << precision) == 0, 'primitive conductor')
            B = sum(map(abs, row['b']))
            ceiling = 8235 * B * (abs(original) + 1) * P ** degree
            need(abs(value) <= ceiling, 'full real coefficient and original-source price')
            if value:
                need(2 * Q ** count <= abs(value), 'useful raw floor')
            forms.append((aa, cc, degree, value))
            results.append(dict(d=row['d'], next_d=row['next_d'], contact=row['contact'],
                                level=level, prefix=len(prefix), lift=lift,
                                denominator_degree=degree, source_bits=abs(original).bit_length(),
                                content_v2=v2g, precision=precision,
                                useful=value != 0, endpoint_bits=abs(t).bit_length()))
        for i in range(len(forms) - 1):
            a, c, _, va = forms[i]
            b, d, _, vb = forms[i + 1]
            need(a * d != b * c and (va or vb), 'adjacent full source forms have no common root')
    return results


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker()
    tails = json.loads((HERE / 'assets/tails.json').read_text())
    need({name: len(word) for name, word in tails.items()} ==
         {'thue': 256, 'fibonacci': 320, 'random': 180, 'delayed': 181},
         'complete declared sign-prefix domains')
    need(all(set(word) <= {-1, 1} for word in tails.values()), 'literal binary signs')
    report = dict(normalizations={}, transports=[])
    for name, tail in tails.items():
        rows = convergents(tail)
        report['normalizations'][name] = [dict(d=r['d'], next_d=r['next_d'], contact=r['contact']) for r in rows]
        for i in range(len(rows) - 1):
            if 30 <= rows[i]['d'] <= 60:
                pair = rows[i:i + 2]
                report['transports'] += transport(pair, tail, [1, -1, 1, 1, -1], 2)
                report['transports'] += transport(pair, tail, [], 0)
                break
        if name == 'delayed':
            report['transports'] += transport(rows[:2], tail, [1, -1], 1)
    check.check('241 exact contacts and primitive cofactor bounds',
                sum(map(len, report['normalizations'].values())) == 241)
    check.check('large degree jumps retain their cross determinants',
                any(r['d'] == 1 and r['next_d'] == 80 for r in report['normalizations']['delayed'])
                and any(r['d'] == 89 and r['next_d'] == 143 for r in report['normalizations']['fibonacci']))
    check.check('42 fully priced transported forms, including the empty prefix',
                len(report['transports']) == 42
                and any(r['prefix'] == 0 for r in report['transports'])
                and all(r['useful'] for r in report['transports']))
    check.check('exact directed logarithm bounds used in the explicit theorem',
                P ** 250 > 2 ** 231 * Q ** 250 and P ** 40 < 2 ** 37 * Q ** 40)
    for multiplier, toll, start, length, odd_count in (
            (3, -1, 5, 3, 2), (3, -1, 17, 11, 7),
            (5, 1, 13, 7, 3), (5, 1, 17, 7, 3)):
        x, odds = start, 0
        for j in range(length):
            odds += x % 2
            x = (multiplier * x + toll) // 2 if x % 2 else x // 2
            need((x == start) == (j == length - 1), 'complete control cycle')
        need(odds == odd_count, 'exact control multiplier')
        need((multiplier ** odds < 2 ** length) == (multiplier == 5),
             'control expansion sign')
    check.check('complete signed cycles through 5,17 and quinary cycles through 13,17', True)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
