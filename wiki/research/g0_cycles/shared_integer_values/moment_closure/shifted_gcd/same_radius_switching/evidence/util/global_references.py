"""Exact globally minimal references and complete localized-change witnesses.

Integer and Fraction arithmetic, with every mathematical guard active under -O.
The changed-offset witnesses do not certify an ordinary actual-C source.
"""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import json

from .checks import require

A, B = 3**266, 2**422
C = 310369601280422700989674066019429196920747677297323405336958853511641

def data(w):
    p = q = 1
    s = 0
    for x in w:
        aa, bb = (A * 3 ** x, B * 2 ** x)
        p, q, s = (aa * p, bb * q, aa * s + bb * q)
    return (p, q, s)


def rot(w, i):
    i %= len(w)
    return w[i:] + w[:i]


def fixed(w, c):
    p, q, s = data(w)
    require(q > p, 'q > p')
    return F(c * s, q - p)


def val(n, p):
    require(n, 'n')
    n = abs(n)
    if p == 2:
        return (n & -n).bit_length() - 1
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e


def context(w, i, j):
    return tuple((w[(i + t) % len(w)] for t in range(-j, j + 1)))


def residue(w, i, j, c):
    future = [w[(i + t) % len(w)] for t in range(j + 1)]
    rr, ee = (2 ** (422 + future[-1]), 423 + future[-1])
    for x in reversed(future[:-1]):
        rr = (rr - c) * pow(3, -(266 + x), 2 ** ee) % 2 ** ee << 422 + x
        ee += 422 + x
    m2 = 2 ** ee
    m3, r3 = (A, c % A)
    for t in range(-j, 0):
        x = w[(i + t) % len(w)]
        m3 *= 3 ** (266 + x)
        r3 = (c + 3 ** (266 + x) * r3 * pow(2, -(422 + x), m3)) % m3
    rho = rr + m2 * ((r3 - rr) * pow(m2, -1, m3) % m3)
    return (rho, m2 * m3)


def control(word, phase, refword, exponent):
    w, v = (tuple(map(int, word)), tuple(map(int, refword)))
    m, j = (len(w), len(w) - 1)
    p, q, s = data(w)
    c = (q - p) // gcd(q - p, s)
    require(c != C and c > C and (gcd(c, 6) == 1), 'c != C and c > C and (gcd(c, 6) == 1)')
    z = fixed(rot(w, phase), c)
    rr = fixed(v, c)
    rho, mm = residue(w, phase, j, c)
    require(z.denominator == 1 and z == rho and (5 * z < mm), 'z.denominator == 1 and z == rho and (5 * z < mm)')
    kk = F(rr.denominator * z - rr.numerator, mm)
    require(abs(kk) == 2 ** exponent, 'abs(kk) == 2 ** exponent')
    require(exponent == 843 + w[phase], 'exponent == 843 + w[phase]')
    coords = []
    for i in (0, 1):
        zi = fixed(rot(w, phase + i), c)
        ri = fixed(rot(v, i), c)
        rhoi, mi = residue(w, phase + i, j, c)
        require(zi.denominator == 1 and zi == rhoi and (5 * zi < mi), 'zi.denominator == 1 and zi == rhoi and (5 * zi < mi)')
        require(context(v, i, j) == context(w, phase + i, j), 'context(v, i, j) == context(w, phase + i, j)')
        ki = F(ri.denominator * zi - ri.numerator, mi)
        require(ki.denominator == 1 and ki != 0 and (ri.denominator == rr.denominator), 'ki.denominator == 1 and ki != 0 and (ri.denominator == rr.denominator)')
        coords.append(int(ki))
    gamma = F(3 ** (266 + w[(phase + 1) % m]), 2 ** (422 + w[phase]))
    require(coords[1] == gamma * coords[0], 'coords[1] == gamma * coords[0]')
    require(v[(m + 1) % len(v)] != w[(phase + m + 1) % m], 'v[(m + 1) % len(v)] != w[(phase + m + 1) % m]')
    require(context(v, 2, j) != context(w, phase + 2, j), 'context(v, 2, j) != context(w, phase + 2, j)')
    zz, rz = (z, rr)
    for t in range(m + 1):
        x = w[(phase + t) % m]
        require(val(zz.numerator, 2) - val(zz.denominator, 2) == 422 + x, 'val(zz.numerator, 2) - val(zz.denominator, 2) == 422 + x')
        require(val(rz.numerator, 2) - val(rz.denominator, 2) == 422 + x, 'val(rz.numerator, 2) - val(rz.denominator, 2) == 422 + x')
        zz = 3 ** (266 + x) * zz / 2 ** (422 + x) + c
        rz = 3 ** (266 + x) * rz / 2 ** (422 + x) + c
    actual_z = fixed(rot(w, phase), C)
    require(actual_z.denominator > 1, 'actual_z.denominator > 1')
    require(actual_z == F(C, c) * z, 'actual_z == F(C, c) * z')
    return dict(word=word, phase=phase, reference=refword, changed_offset=str(c), actual_C_source_denominator=str(actual_z.denominator), source_bits=z.numerator.bit_length(), reference_denominator_bits=rr.denominator.bit_length(), coordinate_sign=(kk > 0) - (kk < 0), absolute_coordinate=f'2^{exponent}', global_minimum_certified_by_binary_divisibility=True, next_extended_context_fails=True, full_extension_requires_v2_at_least=exponent + 422 + w[(phase + 1) % m], neighboring_coordinate_bits=[abs(k).bit_length() for k in coords])


def localized_defect(w, replacement):
    m = len(w)
    p, q, s = data(w)
    require(q > p and len(replacement) == m, 'q > p and len(replacement) == m')
    base = w * 3
    start, stop = (m + 1, 2 * m + 1)
    require(sum(replacement) == sum(base[start:stop]), 'sum(replacement) == sum(base[start:stop])')
    v = base[:start] + replacement + base[stop:]
    require(v != base, 'v != base')
    pp, qq, ss = data(base)
    pv, qv, sv = data(v)
    ff = q * q + p * q + p * p
    dd = qq - pp
    require((pv, qv) == (pp, qq) and dd == (q - p) * ff and (ss == s * ff), '(pv, qv) == (pp, qq) and dd == (q - p) * ff and (ss == s * ff)')
    delta = sv - ss
    e2, e3 = (val(delta, 2), val(delta, 3))
    hh = delta // (2 ** e2 * 3 ** e3)
    h = next((k for k in range(len(v)) if v[k] != base[k]))
    ell = max((k for k in range(len(v)) if v[k] != base[k]))
    span = ell - h + 1
    require(2 <= span <= m, '2 <= span <= m')
    require(e2 == 422 + sum((422 + x for x in base[:h])), 'e2 == 422 + sum((422 + x for x in base[:h]))')
    require(e3 == 266 + sum((266 + x for x in base[ell + 1:])), 'e3 == 266 + sum((266 + x for x in base[ell + 1:]))')
    require(gcd(hh, 6) == 1, 'gcd(hh, 6) == 1')
    require(abs(hh) <= span * span // 4 * (3 * A) ** (span - 2), 'abs(hh) <= span * span // 4 * (3 * A) ** (span - 2)')
    require(abs(hh) <= B ** (2 * m - 4), 'abs(hh) <= B ** (2 * m - 4)')
    require(ff > B ** (2 * m) and ff > B ** 4 * abs(hh), 'ff > B ** (2 * m) and ff > B ** 4 * abs(hh)')
    require(gcd(ff, sv) == gcd(ff, hh), 'gcd(ff, sv) == gcd(ff, hh)')
    g = gcd(dd, sv)
    require(g <= (q - p) * gcd(ff, hh), 'g <= (q - p) * gcd(ff, hh)')
    d0 = dd // g
    require(d0 > B ** 4, 'd0 > B ** 4')
    ref = F(C * sv, dd)
    require(ref.denominator > F(B ** 4, C) > 2 ** 1460, 'ref.denominator > F(B ** 4, C) > 2 ** 1460')
    for phase in (0, 1):
        require(context(v, phase, m - 1) == context(w, phase, m - 1), 'context(v, phase, m - 1) == context(w, phase, m - 1)')
    return dict(word=''.join(map(str, w)), reference=''.join(map(str, v)), period=m, mismatch_span=span, H_bits=abs(hh).bit_length(), complete_D_bits=dd.bit_length(), unavoidable_factor_bits=ff.bit_length(), denominator_at_offset_one_bits=d0.bit_length(), denominator_at_actual_C_bits=ref.denominator.bit_length())


def check_all():
    asset = Path(__file__).resolve().parents[1] / 'assets' / 'selection_witnesses.json'
    inputs = json.loads(asset.read_text())
    require(C < 2**228 and B >= 16 and 3*A < B*B//4, 'localized bound constants')
    require(len(inputs['global_floor_controls']) == 3, 'three complete minimum witnesses')
    for row in inputs['global_floor_controls']:
        result = control(row['word'], row['phase'], row['reference'], row['coordinate_exponent'])
        require(result['coordinate_sign'] == row['coordinate_sign'], 'signed minimum coordinate')
        w = tuple(map(int, row['word']))
        p, q, s = data(w)
        changed_c = (q-p)//gcd(q-p, s)
        require(gcd(C, changed_c) == 1, 'actual scaling loses the entire ordinary denominator')
    row = inputs['reference_change']
    w = tuple(map(int, row['word']))
    p, q, s = data(w)
    changed_c = (q-p)//gcd(q-p, s)
    costs = []
    for step, label in enumerate(('old', 'new')):
        phase = row['phase']+step
        v = tuple(map(int, row[label+'_reference']))
        pv, qv, sv = data(v)
        extra = gcd(qv-pv, changed_c*sv)//gcd(qv-pv, changed_c)
        require(extra == row[label+'_extra_factor'], 'exact cancellation gained or lost')
        z, ref = fixed(rot(w,phase),changed_c), fixed(v,changed_c)
        rho, modulus = residue(w,phase,len(w)-1,changed_c)
        require(z.denominator == 1 and z == rho and 5*z < modulus,
                'same ordinary least source at reference change')
        require(all(context(w,phase+t,len(w)-1) == context(v,t,len(w)-1)
                    for t in (0,1)), 'both complete contexts at reference change')
        coordinate = (ref.denominator*z-ref.numerator)/modulus
        require(coordinate.denominator == 1 and coordinate != 0,
                'nonzero integer switch coordinate')
        if step == 0:
            require(context(w,phase+2,len(w)-1) != context(v,2,len(w)-1),
                    'old reference fails next required future')
        costs.append(abs(coordinate))
    phase = row['phase']
    gamma = F(3**(266+w[(phase+1) % len(w)]), 2**(422+w[phase]))
    require(costs[1] > 137*gamma*costs[0], 'specific reference change costs more than 137')
    require(len(inputs['localized_changes']) == 30, 'thirty complete localized witnesses')
    periods = set()
    for row in inputs['localized_changes']:
        require(set(row['word']+row['reference']) <= {'0','1'}, 'binary witness input')
        w, v = tuple(map(int,row['word'])), tuple(map(int,row['reference']))
        m = len(w)
        require(len(v) == 3*m, 'tripled witness length')
        replacement = v[m+1:2*m+1]
        require(v == (w*3)[:m+1]+replacement+(w*3)[2*m+1:], 'only the protected free window changes')
        localized_defect(w,replacement)
        periods.add(m)
    require(periods == {2,3,4,5,6,9,12,17,25,40}, 'localized period coverage')
