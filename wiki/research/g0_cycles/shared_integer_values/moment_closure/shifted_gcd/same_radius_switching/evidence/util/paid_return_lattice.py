"""Exact guarded return reconstruction, digit identities and retained controls.

Finite tests do not establish a universal source-lifetime bound."""
from util.checks import require
import json
from fractions import Fraction as F
from itertools import product
from math import gcd
from pathlib import Path
from statistics import median
OWNER = Path(__file__).resolve().parents[2]
from util import source_contexts as ctx
from util.source_lifetimes import check_all as check_rays
from util.contexts import N_SOURCE
A, B = (3 ** 266, 2 ** 422)
E = 3 * A - 2 * B
C = ctx.C
K = 5 * C

def v2(z):
    require(z != 0, 'exact obligation: z != 0')
    z = abs(z)
    return (z & -z).bit_length() - 1

def data(w, r=266, s=422):
    p = q = 1
    u = 0
    for x in w:
        a, b = (3 ** (r + x), 2 ** (s + x))
        p, q, u = (a * p, b * q, a * u + b * q)
    return (p, q, u)

def phases(w, d, z):
    out = [z]
    for x in w:
        require(v2(z) == 422 + x, 'exact obligation: v2(z) == 422 + x')
        z = A * 3 ** x * (z >> 422 + x) + d
        out.append(z)
    return out

def ones_below(n, end):
    """Number of consecutive ones below bit index end (end is excluded)."""
    require(end > 0 and n >= 0, 'exact obligation: end > 0 and n >= 0')
    lower = n & (1 << end) - 1
    return end - ((1 << end) - 1 ^ lower).bit_length()

def digit_rows(label, w, d, z0):
    zs = phases(w, d, z0)
    p = q = 1
    u = 0
    out = []
    for n, x in enumerate(w[:-1], 1):
        a, b = (A * 3 ** x, B * 2 ** x)
        p, q, u = (a * p, b * q, a * u + b * q)
        end = q.bit_length() - 1 + 422 + w[n]
        residue = d * u % (1 << end)
        require((p * z0 + d * u) % (1 << end) == 0, 'exact obligation: (p * z0 + d * u) % (1 << end) == 0')
        got = ones_below(p * z0, end)
        predicted = end - (residue - 1).bit_length() if residue else 0
        require(got == predicted, 'exact obligation: got == predicted')
        shifts = [ones_below(p * z0, end + t) for t in (431, 613, 997)]
        out.append((got, shifts, residue.bit_length(), end))
    print('DIGITS', label, 'N', len(out), 'prescribed', [r[0] for r in out], 'shifted median/max', median([z for r in out for z in r[1]]) if out else None, max([z for r in out for z in r[1]], default=0), flush=True)
    return out

def payment():
    fixture = json.loads((OWNER / 'evidence/assets/induced_return_source.json').read_text())
    w = tuple(map(int, fixture['future']))
    Z0 = int(fixture['source'])
    require(Z0 % 5 == 0 and Z0 % 2 ** 17 == 0, 'exact obligation: Z0 % 5 == 0 and Z0 % 2 ** 17 == 0')
    physical_u, rem = divmod((Z0 >> 17) - N_SOURCE, 3 ** 82)
    require(rem == 0 and physical_u > 0 and (physical_u % 243 == 2) and (physical_u % 5 == 0), 'exact obligation: rem == 0 and physical_u > 0 and (physical_u % 243 == 2) and (physical_u % 5 == 0)')
    z0 = Z0 // 5
    predecessor = F(B * (z0 - C), A)
    require(predecessor.denominator == 1 and predecessor > 0 and (v2(predecessor.numerator) == 422), 'exact obligation: predecessor.denominator == 1 and predecessor > 0 and (v2(predecessor.numerator) == 422)')
    require(predecessor % A == C % A, 'exact obligation: predecessor % A == C % A')
    print('PAYMENT original physical u and full A predecessor: PASS', flush=True)
    zs = phases(w, C, z0)
    land = [i + 1 for i, x in enumerate(w) if x == 0]
    for i in land:
        p = F(E * zs[i] + 2 * B * C, A)
        require(p.denominator == 1, 'exact obligation: p.denominator == 1')
        require((p - 3 * C) % E == 0, 'exact obligation: (p - 3 * C) % E == 0')
        require(F(A * p - 2 * B * C, E) == zs[i], 'exact obligation: F(A * p - 2 * B * C, E) == zs[i]')
    print('PAYMENT actual-C landing lattice: PASS', land, flush=True)
    pp = 1 << 422
    bits = 423
    for _ in range(3):
        pp = (pp - C) * pow(A, -1, 1 << bits) % (1 << bits) << 422
        bits += 422
    pathp = [pp]
    for _ in range(4):
        require(v2(pp) == 422, 'exact obligation: v2(pp) == 422')
        pp = A * (pp >> 422) + C
        pathp.append(pp)
    require((pathp[0] - 3 * C) % E != 0, 'exact obligation: (pathp[0] - 3 * C) % E != 0')
    zz = F(A * pathp[0] - 2 * B * C, E)
    require(zz > 0 and zz.denominator > 1, 'exact obligation: zz > 0 and zz.denominator > 1')
    print('PAYMENT omitted-lattice counterpath: 4 integer A returns at C;', 'p bits', pathp[0].bit_length(), 'z denominator bits', zz.denominator.bit_length(), flush=True)
    ks = [0] * 24 + [1]
    p = q = 1
    u = 0
    for k in ks:
        aa, bb = (3 ** (266 + 267 * k), 2 ** (422 + 423 * k))
        p, q, u = (aa * p, bb * q, aa * u + bb * q)
    D = q - p
    require(D > 0, 'exact obligation: D > 0')
    d = D // gcd(D, u)
    pp = d * u // D
    cur = pp
    for k in ks:
        require(cur > 3 * d, 'exact obligation: cur > 3 * d')
        require(v2(cur) == 422 + 423 * k, 'exact obligation: v2(cur) == 422 + 423 * k')
        cur = 3 ** (266 + 267 * k) * (cur >> 422 + 423 * k) + d
    require(cur == pp, 'exact obligation: cur == pp')
    z = F(A * pp - 2 * B * d, E)
    require(gcd(D, E) == 101, 'exact obligation: gcd(D, E) == 101')
    require(z > 0 and z.denominator == 101, 'exact obligation: z > 0 and z.denominator == 101')
    require(d > C, 'exact obligation: d > C')
    require(all((value > 3 * C for value in pathp)), 'exact obligation: all((value > 3 * C for value in pathp))')
    print('PAYMENT 25-return changed-offset cycle:', 'd bits', d.bit_length(), 'z denominator', z.denominator, 'lattice satisfied', (pp - 3 * d) % E == 0, flush=True)
    digit_rows('actual-C L11927', w, C, z0)
    return fixture

def controls():
    retained = check_rays()
    print('RAYS retained complete contexts/scales/native controls: PASS', flush=True)
    combined = []
    source_bounds = []
    for row in retained['finite_primitive_lifetimes']:
        j = row['radius']
        for case in row['examples']:
            if 'period' in case:
                continue
            full = tuple(map(int, case['word']))
            w = full[j:]
            d, z0 = (int(case['primitive_offset']), int(case['primitive_source']))
            require(C % d != 0, 'exact obligation: C % d != 0')
            ctx.C = d
            _, M0 = ctx.rho(full[:2 * j + 1], j)
            _, M1 = ctx.rho(full[1:], j)
            z1 = phases(w[:1], d, z0)[1]
            for scale in range(1, 2 * case['initial_scales'], 2):
                source_bounds.append((5 * scale * z0 < M0, 5 * scale * z1 < M1))
            combined += digit_rows('transient j=' + str(j), w, d, z0)
    print('DIGITS all 24 transient rays: prescribed median/max', median([r[0] for r in combined]), max((r[0] for r in combined)), flush=True)
    print('RAYS changed-offset one-fifth endpoint comparison: scales', len(source_bounds), 'initial qualified', sum((a for a, b in source_bounds)), 'both qualified', sum((a and b for a, b in source_bounds)), flush=True)
    for w in ((0,), (0, 1), (0, 0, 1, 0, 1), (0, 0, 1, 0, 1, 1)):
        p, q, u = data(w)
        d = (q - p) // gcd(q - p, u)
        z = d * u // (q - p)
        digit_rows('periodic ' + ''.join(map(str, w)), (w * 10)[:20], d, z)
        drift = F(z * (q - p), q)
        require(drift == F(d * u, q) and drift > 1, 'exact obligation: drift == F(d * u, q) and drift > 1')
        odd_core_drift = drift / 2 ** (422 + w[0])
        require(odd_core_drift > F(1, A), 'exact obligation: odd_core_drift > F(1, A)')
        print('PURE POWER one-lap odd-core drift exceeds 1/a:', ''.join(map(str, w)), 'drift <1:', odd_core_drift < 1, flush=True)

def renormalization():
    rows = 0
    nonunit = []
    for k0 in range(6):
        for n in range(2, 27):
            for h in range(1, n):
                if gcd(n, h) != 1:
                    continue
                ks = [k0 + ((i + 1) * h // n - i * h // n) for i in range(n)]
                w = tuple((x for k in ks for x in [1] * k + [0]))
                po, qo, uo = data(w)
                D = qo - po
                if D <= 0:
                    continue
                p = q = 1
                u = 0
                for k in ks:
                    aa, bb = (3 ** (266 + 267 * k), 2 ** (422 + 423 * k))
                    p, q, u = (aa * p, bb * q, aa * u + bb * q)
                require((p, q) == (po, qo), 'exact obligation: (p, q) == (po, qo)')
                require(gcd(D, uo) == 1, 'exact obligation: gcd(D, uo) == 1')
                require(gcd(D, u) == gcd(D, E), 'exact obligation: gcd(D, u) == gcd(D, E)')
                if gcd(D, u) > 1:
                    nonunit.append((k0, n, h, gcd(D, u)))
                rows += 1
    print('RENORMALIZATION balanced adjacent B-run schedules:', rows, 'all original gcd=1; induced gcd=gcd(D,E); nonunits first', nonunit[:6], flush=True)

def check_all():
    payment()
    controls()
    renormalization()
