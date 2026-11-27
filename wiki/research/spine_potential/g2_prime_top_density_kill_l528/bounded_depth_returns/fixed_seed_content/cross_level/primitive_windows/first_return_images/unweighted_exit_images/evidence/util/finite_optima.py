"""Exact checks for the widened-kernel attack, with actual row witnesses.

Checks the five retained coefficient rows, checks their full content and price,
and computes the genuine primitive optimum at EXACT precision N. The old
qmax_at routine does not impose exact precision and is not an optimizer.
"""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import json
import sys

import prefix_arithmetic as eb


def fixed_precision(y, n):
    if not (n > eb.v2(y)):
        raise AssertionError('Failed obligation: n > eb.v2(y)')
    q = 2**n

    def closest(d):
        target = q*d//y
        lo = target if target % 2 else target-1
        hi = lo+2
        while gcd(lo, d) != 1:
            lo -= 2
        while gcd(hi, d) != 1:
            hi += 2
        return [(a, q*d-y*a) for a in (lo, hi)]

    best_pair = min(closest(1), key=lambda f: abs(f[0])+abs(f[1]))
    best = F(q, abs(best_pair[0])+abs(best_pair[1]))
    limit = int(F(y, 1)/best)
    best_d = 1
    for d in range(3, limit+1, 2):
        for a, b in closest(d):
            if not (a % 2 and gcd(a, b) == 1):
                raise AssertionError('Failed obligation: a % 2 and gcd(a, b) == 1')
            if not (a * y + b == q * d):
                raise AssertionError('Failed obligation: a * y + b == q * d')
            quality = F(q, abs(a)+abs(b))
            if quality > best:
                best, best_pair, best_d = quality, (a,b), d
    # Every d above limit has Q <= y/d < the initial feasible quality.
    return dict(Q=str(best), Q_float=float(best), pair=best_pair,
                d=best_d, tested_d_bound=limit)


def check_identity(c, y, pr, p=3, beta=1):
    s = sum(c[j]*pr[j][0] for j in range(len(c)))
    b0 = sum(c[j]*pr[j][1] for j in range(len(c)))
    if not (s * y + b0 == 0):
        raise AssertionError('Failed obligation: s * y + b0 == 0')
    a1 = sum(c[j]*pr[j+1][0] for j in range(len(c)))
    b1 = sum(c[j]*pr[j+1][1] for j in range(len(c)))
    aa = s+(p-1)*sum(c[j]*pr[j][0] for j in range(len(c)) if pr[j][2] % 2 == 0)
    bb = b0+(p-1)*sum(c[j]*pr[j][1] for j in range(len(c)) if pr[j][2] % 2 == 0)
    bb += beta*sum(c[j]*2**j for j in range(len(c)) if pr[j][2] % 2)
    if not ((a1, b1) == (aa, bb)):
        raise AssertionError('Failed obligation: (a1, b1) == (aa, bb)')
    ev = -sum(c[j]*2**j*((p-1)*pr[j][2]-beta) for j in range(len(c)) if pr[j][2] % 2)
    if not (a1 * y + b1 == ev):
        raise AssertionError('Failed obligation: a1 * y + b1 == ev')
    return a1,b1


def checks():
    x1, x2 = 0, 0
    for p,beta in ((3,1),(3,-1),(5,1)):
        for y in range(2, 43):
            if p == 5 and y % 3 != 1:
                continue
            pr = eb.orbit_pairs(y, 17, p,beta)
            for j in range(1,8):
                for k in range(j+1,9):
                    vj, vk = 2**j*pr[j][2], 2**k*pr[k][2]
                    g = gcd(vj,vk)
                    if g == 0:
                        continue
                    c = [0]*9
                    c[j], c[k] = vk//g, -vj//g
                    check_identity(c,y,pr,p,beta)
                    x1 += 1
            for k in range(1,9):
                tail = eb.orbit_pairs(pr[k][2], 17-k,p,beta)
                for j in range(k,18):
                    aa,bb = tail[j-k][:2]
                    if not (pr[j][0] == aa * pr[k][0]):
                        raise AssertionError('Failed obligation: pr[j][0] == aa * pr[k][0]')
                    if not (pr[j][1] == aa * pr[k][1] + 2 ** k * bb):
                        raise AssertionError('Failed obligation: pr[j][1] == aa * pr[k][1] + 2 ** k * bb')
                    x2 += 1
    return x1,x2


def explicit_rows():
    out=[]
    for K in (3,9,15,21,27,33,39,63,99):
        for w in (2,20,722,720002):
            y=eb.family(K,w)
            k=K+4
            c=[0]*(k+1)
            for j,b in ((0,6*w),(1,-w),(2,5*w//2),(3,-w//2),
                        (k-2,6*(w-1)),(k-1,-9*(w-1)),(k,2*(w-1))):
                c[j]+=b
            pr=eb.orbit_pairs(y,k+2)
            s,a,b=eb.image(c,pr)
            if not (s == 9 and (a, b) == (9 * (5 * w - 3), 2 * (5 * w - 3))):
                raise AssertionError('Failed obligation: s == 9 and (a, b) == (9 * (5 * w - 3), 2 * (5 * w - 3))')
            r=eb.evaluate(c,y,pr)
            if not (r['B'] == 27 * w - 17 and r['g'] == 5 * w - 3 and (r['prec'] == k)):
                raise AssertionError("Failed obligation: r['B'] == 27 * w - 17 and r['g'] == 5 * w - 3 and (r['prec'] == k)")
            if not (a * y + b == (5 * w - 3) * 2 ** k * (w - 1)):
                raise AssertionError('Failed obligation: a * y + b == (5 * w - 3) * 2 ** k * (w - 1)')
            check_identity(c,y,pr)
            D=sum(c[4:])
            aold=s+2*c[0]+6*c[3]
            rr=2*(c[1]+c[2])+6*c[3]-2*D
            alpha=aold-2*s+18*c[k]
            delta=9*rr-2*(aold-2*s)
            if not ((a, b) == (aold + 18 * c[k], -2 * s * y + rr + (2 ** k + 4) * c[k])):
                raise AssertionError('Failed obligation: (a, b) == (aold + 18 * c[k], -2 * s * y + rr + (2 ** k + 4) * c[k])')
            if not (9 * (a * y + b) == 2 ** k * ((w - 1) * alpha + 9 * c[k]) + delta):
                raise AssertionError('Failed obligation: 9 * (a * y + b) == 2 ** k * ((w - 1) * alpha + 9 * c[k]) + delta')
            if not (delta == 0):
                raise AssertionError('Failed obligation: delta == 0')
            out.append(dict(K=K,w=w,y=str(y),c=c,F1=[a,b],s=s,
                            price=r['B'],precision=k,content=r['g'],
                            d=w-1,Q=str(F(2**k,11))))
    return out


def capture(c,y,pr):
    r=eb.evaluate(c,y,pr)
    if r is not None:
        r['c']=c
    return r


def main(path):
    x1,x2=checks()
    explicit=explicit_rows()
    inputs=json.loads((Path(__file__).resolve().parents[1]/'assets'/'precision_rows.json').read_text())
    records=[]
    for saved in inputs:
        K,w,y,W=(saved[key] for key in ('K','w','y','W'))
        if y != eb.family(K,w) or len(saved['c']) != W+1:
            raise ValueError('invalid retained coefficient domain')
        c=saved['c']
        pr=eb.orbit_pairs(y,W+2)
        r=dict(F1=saved['F1'],g=saved['content'],B=saved['price'],
               d=saved['d'],prec=saved['precision'])
        a,b=check_identity(c,y,pr)
        g=gcd(a,b)
        if not (g > 0 and g % 2 and a % 2):
            raise AssertionError('Failed obligation: g > 0 and g % 2 and a % 2')
        s=sum(c[j]*pr[j][0] for j in range(len(c)))
        if not (s == saved['s'] and s % 2 and (a, b) == tuple(r['F1'])):
            raise AssertionError("Failed obligation: s % 2 and (a, b) == tuple(r['F1'])")
        if not (g == r['g'] and sum(map(abs, c)) == r['B']):
            raise AssertionError("Failed obligation: g == r['g'] and sum(map(abs, c)) == r['B']")
        val=a*y+b
        N=eb.v2(val)
        d=abs(val)//(2**N*g)
        Q=F(2**N*g,abs(a)+abs(b))
        if not (d == r['d'] and N == r['prec']):
            raise AssertionError("Failed obligation: d == r['d'] and N == r['prec']")
        envelope=fixed_precision(y,N)
        if not (Q <= F(envelope['Q'])):
            raise AssertionError("Failed obligation: Q <= F(envelope['Q'])")
        record=dict(K=K,w=w,y=y,W=W,c=c,F1=[a,b],s=s,price=r['B'],
                    content=g,precision=N,d=d,Q=str(Q),
                    exact_precision_envelope=envelope,
                    efficiency_at_exact_precision=str(Q/F(envelope['Q'])))
        records.append(record)
        print(json.dumps({k:v for k,v in record.items() if k != 'c'}),flush=True)
    if [(r['y'],r['precision'],r['d']) for r in records] != [
        (656270,33,1),(655360910,60,1),(41943098254,66,1),
        (655360910,43,61),(4194362254,42,529)]:
        raise ValueError('incomplete retained precision cases')
    if any(r['efficiency_at_exact_precision'] != '1' for r in records):
        raise AssertionError('retained row does not attain the proved envelope')
    result=dict(X1_checks=x1,X2_checks=x2,explicit_rows=explicit,search_rows=records)
    Path(path).write_text(json.dumps(result,indent=2)+'\n')
    print(f'PASS: X1={x1}; X2={x2}; explicit family={len(explicit)}; search rows={len(records)}')


if __name__ == '__main__':
    main(sys.argv[1])
