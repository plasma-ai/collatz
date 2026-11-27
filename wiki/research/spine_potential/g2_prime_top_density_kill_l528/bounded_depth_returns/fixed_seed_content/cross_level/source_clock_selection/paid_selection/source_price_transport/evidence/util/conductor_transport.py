"""Consecutive-return conductor, least transported scalar and full row price.
One fixed original supplies each pair. Computations are exact finite first tests.
"""
from shared import need, OUTPUT
from fractions import Fraction as F
from functools import reduce
from math import gcd, lcm
from pathlib import Path
import json
from full_content_transport import rounding, raw_output
from first_return_price import prefixes, near_odd, v2

def conductor_pair(left, right):
    need(left['z'] == right['z'] and left['N'] == right['T'], "conductor_transport: left['z'] == right['z'] and left['N'] == right['T']")
    h = right['e']
    C = 4 * left['w'] - 3
    D = 4 * right['w'] - 3
    J = 3 ** (h + 1) - 2 ** (h + 1)
    need(2 ** (h + 1) * D == 3 ** h * C + J, 'conductor_transport: 2 ** (h + 1) * D == 3 ** h * C + J')
    need(gcd(C, D) == gcd(C, J), 'conductor_transport: gcd(C, D) == gcd(C, J)')
    delta = right['N'] - left['N']
    need(delta == h + 1, 'conductor_transport: delta == h + 1')
    R = 2 ** delta * left['u'] - right['u']
    need(R % 2 and abs(R) <= 2 ** delta + 1, 'conductor_transport: R % 2 and abs(R) <= 2 ** delta + 1')
    return dict(C=C, D=D, h=h, J=J, conductor_gcd=gcd(C, D), R=R)

def target_pair(left, right, p, d):
    need(p % 2 and d > 0 and (gcd(p, d) == 1), 'conductor_transport: p % 2 and d > 0 and (gcd(p, d) == 1)')
    z = left['z']
    delta = right['N'] - left['N']
    L1 = left['scalar']
    L2 = right['scalar']
    R = 2 ** delta * left['u'] - right['u']
    A = p - right['u'] * d
    B = 2 ** delta * left['u'] * d - p
    sigma = lcm(L1 * abs(R) // gcd(L1 * abs(R), A), L2 * abs(R) // gcd(L2 * abs(R), B))
    k1 = sigma * A // (L1 * R)
    k2 = sigma * B // (L2 * R)
    need(sigma * A % (L1 * R) == 0 and sigma * B % (L2 * R) == 0, 'conductor_transport: sigma * A % (L1 * R) == 0 and sigma * B % (L2 * R) == 0')
    need(sigma % 2 and k2 % 2, 'conductor_transport: sigma % 2 and k2 % 2')
    offset = right['T'] - left['T']
    need(offset == len(left['cs']) - 1, "conductor_transport: offset == len(left['cs']) - 1")
    h1 = 2 ** delta * k1
    cs = [0] * (offset + len(right['cs']))
    for j, c in enumerate(left['cs']):
        cs[j] += h1 * c
    for j, c in enumerate(right['cs']):
        cs[offset + j] += k2 * c
    target = (p, -2 ** right['N'] * d - z * p)
    ps, _ = prefixes(z, left['T'] + len(cs))
    f0 = raw_output(ps, left['T'], cs, 0)
    f1 = raw_output(ps, left['T'], cs, 1)
    need(f0[0] * z + f0[1] == 0 and f0[0] % 2, 'conductor_transport: f0[0] * z + f0[1] == 0 and f0[0] % 2')
    need(f1 == tuple((sigma * v for v in target)), 'conductor_transport: f1 == tuple((sigma * v for v in target))')
    need(gcd(*f1) == sigma, 'conductor_transport: gcd(*f1) == sigma')
    rowg = reduce(gcd, cs)
    need(rowg % 2 and sigma % rowg == 0, 'conductor_transport: rowg % 2 and sigma % rowg == 0')
    Braw = sum(map(abs, cs))
    Bprimitive = Braw // rowg
    interior = abs(h1 * left['cs'][-2]) + abs(k2 * right['cs'][-2])
    need(Braw >= interior, 'conductor_transport: Braw >= interior')
    separate = abs(h1) * left['B'] + abs(k2) * right['B']
    boundary = abs(h1 * left['cs'][-1]) + abs(k2 * right['cs'][0]) - abs(h1 * left['cs'][-1] + k2 * right['cs'][0])
    need(Braw == separate - boundary, 'conductor_transport: Braw == separate - boundary')
    Q = F(2 ** (right['N'] + v2(d)), sum(map(abs, target)))
    need(Q <= z, 'conductor_transport: Q <= z')
    return dict(p=p, d=d, N=right['N'] + v2(d), sigma=sigma, rowg=rowg, reduced_scalar=sigma // rowg, Braw=Braw, Bprimitive=Bprimitive, interior=interior, k1=k1, k2=k2, f=target, Q=str(Q))

def serial(v):
    if isinstance(v, F):
        return str(v)
    raise TypeError(type(v))

def main():
    for z in [162, 1210, 7562]:
        left = rounding(z, 0)
        right = rounding(z, left['N'])
        r = conductor_pair(left, right)
        need(r['conductor_gcd'] == r['J'], "conductor_transport: r['conductor_gcd'] == r['J']")
        print('maximal gcd', z, left['N'], right['N'], r, flush=True)
    sources = [38, 61356, 69026, 4592, 6812, 397066, 695043993217074413482397858526745180]
    records = []
    for z in sources:
        ps, states = prefixes(z, 150)
        for T in range(140):
            if T and states[T - 1] % 2 == 0:
                continue
            left = rounding(z, T)
            if not left:
                continue
            right = rounding(z, left['N'])
            if not right:
                continue
            pair = conductor_pair(left, right)
            for gain in [0, 1, 4, 8, 16]:
                d = 2 ** gain
                p = min(near_odd(F(-2 ** right['N'] * d, z)), key=lambda p: abs(p) + abs(-2 ** right['N'] * d - z * p))
                result = target_pair(left, right, p, d)
                records.append(dict(z=z, T=T, next_T=right['T'], original_clock=right['N'], pair=pair, **result))
    (OUTPUT / 'conductor_transport.json').write_text(json.dumps(records, default=serial, indent=2) + '\n')
    print('least-scalar full-row checks', len(records), flush=True)
    for z, T in [(61356, 0), (69026, 0), (397066, 0), (695043993217074413482397858526745180, 126)]:
        subset = [r for r in records if r['z'] == z and r['T'] == T]
        if subset:
            print('pair example', json.dumps(subset, default=serial), flush=True)
    print('PASS', flush=True)
if __name__ == '__main__':
    main()
