"""Paid K=1 full-content directions and exact two-anchor mixtures.
The finite search tests amplification, not a cofinal selector theorem.
"""
from shared import need, OUTPUT
from fractions import Fraction as F
from math import gcd
from functools import reduce
from pathlib import Path
import json
from first_return_price import prefixes, v2, balanced, near_odd, price

def raw_output(ps, T, cs, i):
    return tuple((sum((c * ps[T + j + i][h] for j, c in enumerate(cs))) for h in range(2)))

def direction(z, T, u, d=1):
    need(u % 2 and d > 0 and (gcd(u, d) == 1), 'full_content_transport: u % 2 and d > 0 and (gcd(u, d) == 1)')
    ps, ys = prefixes(z, T)
    y = ys[-1]
    if y % 2:
        return None
    e = v2(y)
    q = y >> e
    b = 3 ** e
    if v2(b * q - 1) != 1:
        return None
    aT, ET = ps[-1]
    m = 3 * aT
    c = 3 ** (e - 1)
    w = (b * q + 1) // 2
    M = 4 * w - 3
    gcdMd = gcd(M, d)
    delta = M // gcdMd
    t = d // gcdMd
    s = (M * u + 4 * c * m * d) // gcdMd
    base = q * abs(s) + 2 * m * abs(t)
    B1 = price(q, e, m, s, t)
    cap = B1 // base
    candidates = [(price(q, e, m, eta * s, eta * t), eta) for eta in range(1, cap + 1, 2)]
    B, eta = min(candidates)
    s *= eta
    t *= eta
    r = 2 * m * t
    cs = balanced(s * (1 + b * q) - b * r, e) + [r, -s * q]
    N = T + e + 1
    ps, ys = prefixes(z, N + 1)
    f0 = raw_output(ps, T, cs, 0)
    f1 = raw_output(ps, T, cs, 1)
    scalar = m * delta * eta
    target = (u, -2 ** N * d - z * u)
    need(f1 == tuple((scalar * v for v in target)), 'full_content_transport: f1 == tuple((scalar * v for v in target))')
    need(f0[0] * z + f0[1] == 0 and f0[0] % 2, 'full_content_transport: f0[0] * z + f0[1] == 0 and f0[0] % 2')
    need(gcd(*f1) == scalar, 'full_content_transport: gcd(*f1) == scalar')
    need(sum(map(abs, cs)) == B, 'full_content_transport: sum(map(abs, cs)) == B')
    row_gcd = reduce(gcd, cs)
    need(scalar % row_gcd == 0 and row_gcd % 2, 'full_content_transport: scalar % row_gcd == 0 and row_gcd % 2')
    return dict(z=z, T=T, N=N, precision=N + v2(d), e=e, q=q, w=w, a=aT, B=B, eta=eta, row_gcd=row_gcd, reduced_price=B // row_gcd, scalar=scalar, u=u, d=d, cs=cs, f=target, Q=F(2 ** (N + v2(d)), sum(map(abs, target))))

def rounding(z, T):
    ps, ys = prefixes(z, T)
    y = ys[-1]
    if y % 2:
        return None
    e = v2(y)
    q = y >> e
    if v2(3 ** e * q - 1) != 1:
        return None
    N = T + e + 1
    u = min(near_odd(F(-2 ** N, z)), key=lambda u: abs(u) + abs(-2 ** N - z * u))
    return direction(z, T, u)

def mix(left, right, k1, k2):
    z = left['z']
    need(right['z'] == z, "full_content_transport: right['z'] == z")
    delta = right['N'] - left['N']
    need(delta >= 1 and k2 % 2, 'full_content_transport: delta >= 1 and k2 % 2')
    h1 = 2 ** delta * k1
    T0 = left['T']
    offset = right['T'] - T0
    cs = [0] * max(len(left['cs']), offset + len(right['cs']))
    for j, c in enumerate(left['cs']):
        cs[j] += h1 * c
    for j, c in enumerate(right['cs']):
        cs[offset + j] += k2 * c
    ps, ys = prefixes(z, T0 + len(cs))
    f0 = raw_output(ps, T0, cs, 0)
    f1 = raw_output(ps, T0, cs, 1)
    need(f0[0] * z + f0[1] == 0 and f0[0] % 2, 'full_content_transport: f0[0] * z + f0[1] == 0 and f0[0] % 2')
    P = h1 * left['scalar'] * left['u'] + k2 * right['scalar'] * right['u']
    D = k1 * left['scalar'] + k2 * right['scalar']
    need(f1 == (P, -2 ** right['N'] * D - z * P), "full_content_transport: f1 == (P, -2 ** right['N'] * D - z * P)")
    need(P % 2, 'full_content_transport: P % 2')
    if D == 0:
        return None
    g = gcd(P, D)
    f = tuple((v // g for v in f1))
    need(g == gcd(*f1), 'full_content_transport: g == gcd(*f1)')
    N = right['N'] + v2(abs(D))
    Q = F(2 ** N, sum(map(abs, f)))
    need(Q <= z, 'full_content_transport: Q <= z')
    return dict(k1=k1, k2=k2, N=N, g=g, B=sum(map(abs, cs)), f=f, Q=Q)

def long_k(z, T):
    ps, ys = prefixes(z, T)
    y = ys[-1]
    if y % 2:
        return None
    e = v2(y)
    q = y >> e
    b = 3 ** e
    K = v2(b * q - 1)
    if K < 2:
        return None
    k = e + K
    N = T + k
    w = 1 + (b * q - 1) // 2 ** K
    L = 2 * w - 1
    aT, ET = ps[-1]
    m = 3 * aT
    v = min(near_odd(F(2 * m, L)), key=lambda v: abs(2 * m - L * v))
    rho = 2 * m - L * v
    c = (v + rho) // 2
    u = rho + 2 * c
    cs = [0] * (k + 1)
    for j, val in [(e, 2 * rho * L + 2 * c), (e + 1, -rho * L - c), (k - 1, -2 * rho * (w - 1) - 2 * c), (k, c)]:
        cs[j] += val
    ps, ys = prefixes(z, N + 1)
    f0 = raw_output(ps, T, cs, 0)
    f1 = raw_output(ps, T, cs, 1)
    need(f0[0] * z + f0[1] == 0 and f0[0] % 2, 'full_content_transport: f0[0] * z + f0[1] == 0 and f0[0] % 2')
    need(f1[0] * z + f1[1] == 2 ** N * m, 'full_content_transport: f1[0] * z + f1[1] == 2 ** N * m')
    need(gcd(*f1) == m, 'full_content_transport: gcd(*f1) == m')
    B = sum(map(abs, cs))
    upper = (8 * w - 2) * L + 6 * F(m, L) + 3
    need(B <= upper <= 16 * w * w + 6 * F(m, w) + 3, 'full_content_transport: B <= upper <= 16 * w * w + 6 * F(m, w) + 3')
    need(B * w >= aT, 'full_content_transport: B * w >= aT')
    return dict(T=T, e=e, K=K, w=w, a=aT, B=B, ratio=F(B * w, aT), f=tuple((v // m for v in f1)))

def serial(v):
    if isinstance(v, F):
        return str(v)
    raise TypeError(type(v))

def main():
    sources = [38, 61356, 69026, 4592, 6812, 397066, 695043993217074413482397858526745180]
    report = []
    paircount = 0
    longcount = 0
    for z in sources:
        anchors = []
        _, states = prefixes(z, 150)
        for T in range(150):
            r = rounding(z, T)
            if r and (T == 0 or states[T - 1] % 2):
                anchors.append(r)
            lk = long_k(z, T)
            if lk:
                longcount += 1
        for left, right in zip(anchors, anchors[1:]):
            if right['T'] != left['N']:
                continue
            best = None
            for k1 in range(-15, 16):
                for k2 in range(-15, 16, 2):
                    item = mix(left, right, k1, k2)
                    if item and (best is None or item['Q'] > best['Q']):
                        best = item
            paircount += 1
            report.append(dict(z=z, left=left, right=right, best=best))
    out = OUTPUT / 'full_content_transport.json'
    out.write_text(json.dumps(report, default=serial, indent=2) + '\n')
    print('K>=2 explicit coset checks', longcount, flush=True)
    print('K=1 rounding pairs / bounded mixed rows', paircount, paircount * 31 * 16, flush=True)
    for z, T in [(61356, 8), (69026, 5), (397066, 3), (695043993217074413482397858526745180, 126), (695043993217074413482397858526745180, 133)]:
        r = rounding(z, T)
        if r:
            print('rounding', json.dumps({k: v for k, v in r.items() if k != 'cs'}, default=serial), flush=True)
    failed = [r for r in report if r['best']['Q'] <= max(r['left']['Q'], r['right']['Q'])]
    print('no strict bounded-pair improvement', len(failed), flush=True)
    if failed:
        r = failed[0]
        print('no-improvement witness', r['z'], r['left']['T'], r['right']['T'], r['left']['Q'], r['right']['Q'], r['best']['Q'], flush=True)
    print('PASS', flush=True)
if __name__ == '__main__':
    main()
