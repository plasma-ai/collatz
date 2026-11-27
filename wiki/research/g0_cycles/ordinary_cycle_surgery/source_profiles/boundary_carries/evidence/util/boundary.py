"""Replay the exact boundary-carry tests without disposable scratch inputs.

Run from the repository root with its prepared uv environment. This is
author evidence at the stated finite scope, not an ordinary cycle supplier.
Checks remain active under -O. Expected runtime is a few seconds, one thread.
"""
import json
from fractions import Fraction as Q
from math import comb, gcd
from pathlib import Path
import sympy as sp

HERE = Path(__file__).resolve().parents[1]
CHECKS = 0


def need(condition, message):
    global CHECKS
    CHECKS += 1
    if not condition:
        raise RuntimeError(message)


def rho(e, multiplier=3):
    value, power = 0, 1
    for i, a in enumerate(e):
        value += multiplier ** (len(e)-1-i) * power
        power <<= a
    return value


def states(e, forcing, multiplier=3):
    D = 2**sum(e)-multiplier**len(e)
    x = Q(forcing*rho(e, multiplier), D)
    out = []
    for a in e:
        need(x > 0 and x.denominator == 1 and x.numerator % 2 == 1,
             'positive odd actual state')
        out.append(int(x))
        x = (multiplier*x+forcing)/2**a
    need(x == out[0], 'complete state seam')
    return out


def rank(e):
    e = tuple(e)
    for d in range(1, len(e)+1):
        if len(e) % d == 0 and e[:d]*(len(e)//d) == e:
            p = e[:d]
            return sum(p)-len(p), sum(a > 1 for a in p)
    raise RuntimeError('primitive word missing')


def weak(total, parts):
    if parts == 1:
        yield (total,)
    else:
        for t in range(total+1):
            for tail in weak(total-t, parts-1):
                yield (t,)+tail


def block_data(e, extra):
    K = len(e)
    free = [i for i, a in enumerate(e) if a == 1 or i == extra]
    starts = [(free[j-1]+1) % K for j in range(len(free))]
    ell = [(free[j]-starts[j]) % K for j in range(len(free))]
    delta = [e[i]-1 for i in free]
    natural = [ell[(j+1) % len(free)]+delta[j] for j in range(len(free))]
    need(sum(ell)+len(free) == K, 'complete forced-run decomposition')
    need(sum(natural) == sum(e)-K, 'natural excess budget')
    return free, starts, ell, delta, natural


def word(free, k, K):
    out = [1]*K
    for i, v in zip(free, k):
        out[i] += v
    return tuple(out)


def check_boundary(e, f, forcing, extra):
    free, starts, ell, delta, _ = block_data(e, extra)
    xs, ys = states(e, forcing), states(f, forcing)
    v = [Q(xs[i]-forcing, 2**(2*l+1)) for i, l in zip(starts, ell)]
    u = [Q(ys[i]+forcing, 2**(l+1)) for i, l in zip(starts, ell)]
    k = [f[i]-1 for i in free]
    need(all(z > 0 and z.denominator == 1 for z in u+v), 'integer boundaries')
    need(sum(k) == sum(e)-len(e), 'same total excess')
    need(all(f[i] == 1 for i in range(len(e)) if i not in free), 'forced target ones')
    need(rank(f) < rank(e), 'strict primitive rank')
    for j in range(len(free)):
        t = (j+1) % len(free)
        need(3**(ell[j]+1)*v[j]+forcing*(1-delta[j]) ==
             2**(2*ell[t]+1+delta[j])*v[t], 'source boundary equation')
        need(3**(ell[j]+1)*u[j]+forcing*(2**k[j]-1) ==
             2**(k[j]+ell[t]+1)*u[t], 'target boundary equation')
        numerator = int(3**(ell[j]+1)*u[j]-forcing)
        need(numerator > 0 and (numerator & -numerator) == 2**k[j],
             'deterministic boundary-return exact valuation')
        need(numerator//2**k[j] == 2**(ell[t]+1)*u[t]-forcing,
             'deterministic boundary-return next state')
        need(int(v[j]) % (2 if delta[j] == 0 else 4) ==
             (1 if delta[j] == 0 else 0), 'exact source parity')


def allocation_test(e, G, forcing):
    natural_ok = one_ok = False
    for extra, a in enumerate(e):
        if a != 2:
            continue
        free, _, _, _, k0 = block_data(e, extra)
        candidates = [(tuple(k0), False)]
        for q in range(len(free)):
            if k0[q] == 0:
                continue
            for p in range(len(free)):
                if p == q:
                    continue
                k = list(k0)
                k[p] += 1
                k[q] -= 1
                candidates.append((tuple(k), True))
        for k, moved in candidates:
            f = word(free, k, len(e))
            if rho(f) % G:
                continue
            check_boundary(e, f, forcing, extra)
            natural_ok |= not moved
            one_ok = True
    return natural_ok, one_ok


def shadow(e):
    K, A = len(e), sum(e)
    B = [0]
    for a in e[:-1]:
        B.append(B[-1]+a)
    E = 2**(A-K)-1
    v = sum(2**(B[i]-i) for i, a in enumerate(e) if a == 1)
    V = []
    for i, a in enumerate(e):
        V.append(v)
        v = 2*v+(2*E*2**B[i] if a == 1 else 0)
    need(v == 2**A*V[0], 'shadow seam')
    h = [(v & -v).bit_length()-1 for v in V]
    f = [h[(i+1) % K]+(A if i == K-1 else 0)-h[i] for i in range(K)]
    return V, f


def necklaces(K):
    a = [0]*(K+1)
    def rec(t, period):
        if t > K:
            if period == K:
                yield tuple(x+1 for x in a[1:])
            return
        a[t] = a[t-period]
        yield from rec(t+1, period)
        for j in range(a[t-period]+1, 2):
            a[t] = j
            yield from rec(t+1, t)
    yield from rec(1, 1)


def group_size(mod):
    seen, todo = {1}, [1]
    while todo:
        x = todo.pop()
        for a in (2, 3):
            y = x*a % mod
            if y not in seen:
                seen.add(y)
                todo.append(y)
    return len(seen)


def ceil_log(n, base):
    k, p = 0, 1
    while p < n:
        k += 1
        p *= base
    return k


def odd(n):
    n = abs(int(n))
    need(n != 0, 'nonzero norm')
    return n//(n & -n)


def main():
    inputs = json.loads((HERE/'assets'/'boundary_carry_inputs.json').read_text())
    need(3**12 > 2**19, 'uniform strict binary face-size threshold')
    for e, D, value in [((1,2,2),5,23), ((1,1,2,2,2),13,283),
                        ((1,2,1,2,2),13,319)]:
        need(2**sum(e)-3**len(e) == D and rho(e) == value and value % D != 0,
             'exceptional small binary source is not ordinary')
    empty = inputs['empty_face_sources']
    need(len(empty) == 22, 'retained finite input scope')
    totals = [0, 0]
    for row in empty:
        e = tuple(row['word'])
        D = 2**sum(e)-3**len(e)
        need(gcd(D, rho(e)) == row['G'] and D//row['G'] == row['forcing'], 'source modulus')
        check_boundary(e, tuple(row['target']), row['forcing'], row['retained_site'])
        found = allocation_test(e, row['G'], row['forcing'])
        totals = [a+b for a, b in zip(totals, found)]
    need(totals == [15, 21], 'natural and one-exchange results')

    e = (1,2,1,2,1,2,2,2,2,2)
    need(gcd(2**sum(e)-3**len(e), rho(e)) == 7, 'natural-allocation failure source')
    residues = []
    for extra, a in enumerate(e):
        if a == 2:
            free, _, _, _, k = block_data(e, extra)
            residues.append(rho(word(free, k, len(e))) % 7)
    need(residues == [2,4,3,5,6,5,2], 'complete natural-allocation failure')

    e = (1,1,2,2,2,2,2,2,2,2,2,2,1,2,2)
    G, forcing = 241, 497381
    need((2**sum(e)-3**len(e)) == G*forcing and gcd(rho(e), G*forcing) == G, 'G241 exact source')
    minimum = sum(e)
    counts = []
    for extra, a in enumerate(e):
        if a != 2:
            continue
        free, _, _, _, k0 = block_data(e, extra)
        tested = accepted = 0
        for k in weak(sum(e)-len(e), len(free)):
            tested += 1
            f = word(free, k, len(e))
            if rho(f) % G:
                continue
            accepted += 1
            check_boundary(e, f, forcing, extra)
            minimum = min(minimum, sum(abs(x-y) for x, y in zip(k, k0))//2)
        need(tested == comb(15, 3), 'complete G241 face')
        counts.append(accepted)
    need(minimum == 3 and counts == [2,0,1,1,0,4,1,1,2,1,0,1], 'exact minimum exchange distance')

    for K in range(2, 14):
        for e in necklaces(K):
            if min(e) == max(e):
                continue
            _, f = shadow(e)
            isolated = all(e[i] != 1 or e[(i+1) % K] != 1 for i in range(K))
            need((min(f) >= 1) == isolated, 'sharp lowest-bit legality')
    for row in inputs['fixed_sources']:
        e, G = tuple(row['word']), row['G']
        need(allocation_test(e, G, row['forcing'])[1], 'fixed long-control exchange repair')
        V, _ = shadow(e)
        units = all(gcd(v, G) == 1 for v in V)
        group, z = set(), 1
        while z not in group:
            group.add(z)
            z = 2*z % G
        compatible = units and all(v*pow(V[0], -1, G) % G in group for v in V)
        need(not compatible, 'coordinatewise congruence lift fails')

    cells = 0
    for K in range(2, 15):
        for A in range(K+1, 2*K):
            D = 2**A-3**K
            if not (1 < D < 150000 and D*D > 2**A):
                continue
            L = group_size(D)
            a, b = ceil_log(D+1, 2), ceil_log(D+1, 3)
            lower = min(((D+1)**K-1).bit_length(), A*b-K*(A-a))
            need(L >= lower, 'full-modulus order lower bound')
            if D > 2**(A-1):
                need(L > 2*(A-K)*(K-1), 'far-cell strict order')
            cells += 1
    e = (1,1,3,1,2,1,3,3)
    need(states(e, 73) == [47,107,197,83,161,139,245,101], 'literal modular-zero source')
    need(gcd(26207, rho(e)) == 359, 'full changed-forcing modulus')
    exponents = [18,11,4,13,6,7,0,9]
    need(pow(121, 179, 359) == 1 and 121 != 1, 'order179 at prime179 exponent')
    need(sp.isprime(179), 'order179 is exact')
    need(sum(pow(121, z, 359) for z in exponents) % 359 == 0 and 2*max(exponents) < 179,
         'modular zero inside a strict half-plane window')

    native = [('minus5',(1,2),3,-1,1), ('minus17',(1,1,1,2,1,1,4),3,-1,54905),
              ('five13',(1,1,5),5,1,225), ('five17',(1,3,3),5,1,9)]
    X = sp.Symbol('X')
    cases = [(r['name'],tuple(r['word']),3,r['forcing'],None) for r in inputs['fixed_sources']
             if gcd(len(r['word']),sum(r['word'])) == 1] + native
    for name, e, mult, forcing, expected in cases:
        states(e, forcing, mult)
        K, A, B = len(e), sum(e), 0
        P, zs = 0, []
        for i, a in enumerate(e):
            P += 2**B*X**(K-1-i)
            zs.append(K*B-A*i)
            B += a
        F = sp.rem(sum(X**(z-min(zs)) for z in zs), X**K-2, X)
        old = odd(sp.resultant(X**K-2**A, P, X))
        new = odd(sp.resultant(X**K-2, F, X))
        need(old == new, 'odd norm invariant under dyadic order isomorphism')
        if name in ('E29', 'E17'):
            expected_raw = {'E29': 14346267411646296900607, 'E17': 211424439}
            need(new == expected_raw[name] and new > 2**A-3**K, 'raw norm misses strict threshold')
        if expected is not None:
            need(new == expected and new % abs(2**A-mult**K) == 0, 'native norm control')
    print(json.dumps(dict(checks=CHECKS, natural=totals[0], one_exchange=totals[1],
                          complete_G241_admissions=sum(counts), minimum_distance=minimum,
                          order_cells=cells, status='all stated finite checks passed')))


if __name__ == '__main__':
    main()
