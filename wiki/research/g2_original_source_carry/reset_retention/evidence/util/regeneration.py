"""Exact finite check: exact 2-adic-logarithm regeneration law.

Theorem R. Let P=3^o, Q=2^b, A_i(z)=d z+c_i, delta=(c_{1-i}-c_i)/2^v odd.
At a switch with odd cofactor u and run length l, put w=-u/delta in Z_2^x.
If w=1,3 mod 8 and 3^mu=w: v2(P^l u+delta)=1 (o l+mu odd), 2+v2(o l+mu) (even).
If w=5,7 mod 8 and 3^mu'=-w: v2=2 (o l+mu' odd), 1 (even).
Exact integers only; every check raises on failure.
"""
import json, random, sys

def need(c, msg):
    if not c:
        raise SystemExit('FAILED: ' + msg)

def v2(n):
    need(n != 0, 'v2 of zero')
    return (n & -n).bit_length() - 1

def dlog(w, K, g=3):
    """mu mod 2^(K-2) with g^mu = w mod 2^K, for g=3 (w=1,3 mod 8) or g=5 (w=1 mod 4).
    Incremental lifting: O(K) modular multiplications."""
    M = 1 << K
    w %= M
    mu = 0
    if g == 3:
        need(w % 8 in (1, 3), 'dlog3 domain')
        t = w
        if w % 8 == 3:
            mu = 1; t = (t * pow(3, -1, M)) % M
        inv = pow(9, -1, M)        # 9^(-2^j), v2(9^(2^j)-1)=j+3
        lam = 0
        for j in range(0, K - 3):
            if t % (1 << (j + 4)) != 1:
                t = (t * inv) % M; lam += 1 << j
            inv = (inv * inv) % M
        mu += 2 * lam
    else:
        need(w % 4 == 1, 'dlog5 domain')
        t = w
        inv = pow(5, -1, M)        # 5^(-2^j), v2(5^(2^j)-1)=j+2
        for j in range(0, K - 2):
            if t % (1 << (j + 3)) != 1:
                t = (t * inv) % M; mu += 1 << j
            inv = (inv * inv) % M
    need(t == 1, 'dlog residual')
    need(pow(g, mu, M) == w, 'dlog lift')
    return mu, K - 2


def law(u, delta, o, l, K=None, g=3):
    if K is None:
        K = 96 + 2 * max(1, l).bit_length() + u.bit_length() // 4
    need(K <= 16384, 'binary logarithm precision cap')
    try:
        return _law(u, delta, o, l, K, g)
    except PrecisionError:
        return law(u, delta, o, l, 4 * K, g)

class PrecisionError(Exception):
    pass

def _law(u, delta, o, l, K, g):
    """Predicted v2(g^(o l) u + delta) from the 2-adic logarithm of w=-u/delta."""
    M = 1 << K
    w = (-u * pow(delta, -1, M)) % M
    if g == 3:
        if w % 8 in (1, 3):
            mu, prec = dlog(w, K)
            x = (o * l + mu) % (1 << prec)
            if x % 2:
                return 1, mu, 'unit'
            if x == 0 or v2(x) > prec - 4:
                raise PrecisionError
            return 2 + v2(x), mu, 'unit'
        mu, prec = dlog(-w, K)
        x = (o * l + mu) % (1 << prec)
        return (2 if x % 2 else 1), mu, 'negunit'
    # g=5: v2(5^x-1)=2+v2(x); 5^x+1 has v2 1
    if w % 4 == 1:
        mu, prec = dlog(w, K, 5)
        x = (o * l + mu) % (1 << prec)
        if x == 0 or v2(x) > prec - 4:
            raise PrecisionError
        return 2 + v2(x), mu, 'unit'
    mu, prec = dlog(-w, K, 5)
    return 1, mu, 'negunit'

def follow(z, P, Q, cs, d, o, b, v, maxblocks=10**6):
    """Follow one fixed positive original through the two-letter alphabet until exit.
    Check Theorem R at every switch. Return run lengths and exit data."""
    runs = []; checks = 0; blocks = 0
    lab = None
    for i in (0, 1):
        if (d * z + cs[i]) % Q == 0:
            lab = i
    if lab is None:
        return dict(runs=[], blocks=0, checks=0)
    while True:
        A = d * z + cs[lab]
        V = v2(A)
        l = V // b
        r = V - b * l
        u = A >> V
        need(l >= 1, 'legal run')
        for _ in range(l):
            z = (P * z + cs[lab]) // Q
            blocks += 1
        need((d * z + cs[lab]) == (A // Q**l) * P**l, 'run identity A(F z)=(P/Q)A')
        runs.append(l)
        if r != v:
            # the other label has valuation min(r,v)<b: exit after this run
            for i in (0, 1):
                need((d * z + cs[i]) % Q != 0, 'exit after wrong remainder')
            return dict(runs=runs, blocks=blocks, checks=checks, exit='remainder', end=z)
        delta = (cs[1 - lab] - cs[lab]) >> v
        need(delta * (1 << v) == cs[1 - lab] - cs[lab], 'delta')
        actual = v2(P**l * u + delta)
        pred, mu, kind = law(u, delta, o, l)
        need(pred == actual, 'Theorem R at an actual switch')
        checks += 1
        Anext = d * z + cs[1 - lab]
        need(v2(Anext) == v + actual, 'switch valuation bookkeeping')
        if v2(Anext) < b:
            return dict(runs=runs, blocks=blocks, checks=checks, exit='no block', end=z)
        lab = 1 - lab
        if blocks > maxblocks:
            raise RuntimeError('unresolved switch follow cap')

ALPH = {
    'B9/8': dict(P=9, Q=8, cs=(4, 6), d=1, o=2, b=3, v=1),
    'GE_bin': dict(P=243, Q=128, cs=(172, 136), d=115, o=5, b=7, v=2),
    'B2187/2048': dict(P=2187, Q=2048, cs=(2224, 2352), d=139, o=7, b=11, v=7),
}
# L11549 constants: (N0, K, A, a)
L11549 = {'B9/8': (2, 26, 30, 2), 'GE_bin': (88, 40, 4772, 1), 'B2187/2048': (276, 1648, 231296, 1)}

from pathlib import Path

out = {}
z0 = 1990154519345679494715849384
al = ALPH['GE_bin']
inputs = [z0] + [z0+t*128**h for h in range(14,26) for t in (1,2,3)]
rows = [follow(z, **al) for z in inputs]
need(all(r.get('exit') in ('remainder','no block') for r in rows), 'all declared GE checks reach literal exit')
out['GE_originals'] = [str(z) for z in inputs]
out['GE_rows'] = rows
out['fixed_cofactor_rows'] = {}
for name,(N0,Kc,A,exposure) in L11549.items():
    a=ALPH[name]
    tested=[]
    for multiple in (1,2,4):
        N=N0*multiple
        z=(A*a['Q']**N-a['cs'][0])//a['d']
        r=follow(z, **a)
        need(r['runs'][0] == N and r.get('exit') in ('remainder','no block'), 'fixed-cofactor literal run and exit')
        tested.append(dict(N=N, result=r))
    out['fixed_cofactor_rows'][name]=tested
checks=0
for multiplier in (3,5):
    for u in range(1,128,2):
        for ell in (1,2,7,20):
            for delta in (1,-1,3,-7):
                value=multiplier**ell*u+delta
                if value == 0:
                    continue
                predicted,_,_=law(u,delta,1,ell,g=multiplier)
                need(predicted == v2(value), 'native binary valuation with the stated multiplier')
                checks+=1
out['multiplier_controls'] = checks
Path(sys.argv[1]).write_text(json.dumps(out, indent=1)+'\n')
print('Exact regeneration: 37 GE originals, nine fixed-cofactor inputs, and',checks,'binary-valuation controls')
