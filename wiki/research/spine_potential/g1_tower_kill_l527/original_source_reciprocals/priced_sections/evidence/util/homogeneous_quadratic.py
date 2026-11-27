"""Exact two-weight positive-quadratic experiment; author evidence.

The implemented complete optimizer covers C=1. It minimizes the original
coefficient norm on every ternary root lattice and all three nonzero parity
classes. The accompanying derivation also gives the finite divisor/root
enumeration for general C; this program checks that full content formula.
It does not identify finite parity realizers with an infinite orbit.
"""
from fractions import Fraction as F
from math import gcd, isqrt, log2
from pathlib import Path

OUTPUT=Path(__file__).resolve().parents[1]/'output'
OUTPUT.mkdir(exist_ok=True)
import json
import sys

ROOT = next(p for p in Path(__file__).resolve().parents if (p/'pyproject.toml').is_file())
sys.path.insert(0, str(ROOT / 'wiki/research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/full_word_contact/evidence'))
from util.contact import data, word


CHECKS = 0


def require(ok, why):
    global CHECKS
    CHECKS += 1
    if not ok:
        raise AssertionError(why)


def val(n, p=2):
    require(n != 0, 'finite valuation input')
    n = abs(n)
    r = 0
    while n % p == 0:
        r += 1
        n //= p
    return r


def raw(a, b, Q, u, v):
    A = u*u + 2*v*v
    return [A*b*b + 2*u*v*b*Q + v*v*Q*Q,
            2*a*(A*b+u*v*Q), A*a*a]


def norm(a, b, Q, u, v):
    return max(((a+b)*u+Q*v)**2 + 2*(a+b)**2*v*v,
               ((b-a)*u+Q*v)**2 + 2*(b-a)**2*v*v)


def metric(a, b, Q, u, v):
    A = a*a+b*b
    return A*u*u+2*b*Q*u*v+(Q*Q+2*A)*v*v


def bilinear(a, b, Q, x, y):
    A = a*a+b*b
    return A*x[0]*y[0]+b*Q*(x[0]*y[1]+x[1]*y[0])+(Q*Q+2*A)*x[1]*y[1]


def gauss(a, b, Q, modulus, residue):
    rows = [[modulus, 0], [residue, 1]]
    for _ in range(100000):
        A, C = [metric(a, b, Q, *r) for r in rows]
        if C < A:
            rows.reverse()
            A, C = C, A
        B = bilinear(a, b, Q, *rows)
        mu = (2*B+A)//(2*A)
        if not mu:
            require(A <= C and 2*abs(B) <= A, 'reduced exact Gram form')
            require(abs(rows[0][0]*rows[1][1]-rows[0][1]*rows[1][0]) == modulus,
                    'full root lattice, no index loss')
            return rows, (A, B, C)
        rows[1] = [x-mu*y for x, y in zip(rows[1], rows[0])]
    raise RuntimeError('Gauss iteration limit')


def one_dimensional_min(fun, parity, center):
    """Minimize a coercive convex integer function on one parity class."""
    j0 = (center.numerator//center.denominator-parity)//2
    def f(j):
        return fun(parity+2*j)
    # Construct the two independent derivative-sign brackets explicitly.
    lo, hi = j0, j0
    step = 1
    while f(lo) <= f(lo+1):
        lo -= step
        step *= 2
    step = 1
    while f(hi) > f(hi+1):
        hi += step
        step *= 2
    while hi-lo > 1:
        mid = (lo+hi)//2
        if f(mid) <= f(mid+1):
            hi = mid
        else:
            lo = mid
    x = parity+2*hi
    require(fun(x) <= fun(x-2) and fun(x) <= fun(x+2), 'convex line minimum')
    return x, fun(x)


def lattice_min(a, b, Q, modulus, residue, pu, pv):
    rows, (A, B, C) = gauss(a, b, Q, modulus, residue)
    parities = [(x, y) for x in (0, 1) for y in (0, 1)
                if (x*rows[0][0]+y*rows[1][0]) % 2 == pu
                and (x*rows[0][1]+y*rows[1][1]) % 2 == pv]
    require(len(parities) == 1, 'odd determinant gives one parity coset')
    px, py = parities[0]
    require(px or py, 'zero vector excluded by source parity')
    def coords(x, y):
        return tuple(x*rows[0][k]+y*rows[1][k] for k in (0, 1))
    candidate = coords(px, py)
    best_h = norm(a, b, Q, *candidate)
    # q(x,y) >= (C-B^2/A)y^2 and q <= H.  This is an exhaustive
    # bound, with no floating-point lattice cutoff.
    ymax = isqrt((best_h*A)//(A*C-B*B))
    require(ymax <= 4, 'Gauss parity representative bounds the short enumeration')
    for y in range(-ymax, ymax+1):
        if y % 2 != py:
            continue
        f = lambda x: norm(a, b, Q, *coords(x, y))
        x, H = one_dimensional_min(f, px, F(-B*y, A))
        if H < best_h:
            candidate, best_h = coords(x, y), H
    u, v = candidate
    require((u-residue*v) % modulus == 0 and (u % 2, v % 2) == (pu, pv),
            'exact congruence and parity')
    require(best_h == sum(map(abs, raw(a, b, Q, u, v))), 'original norm equality')
    return u, v, best_h


def integer_min(a, b, Q, modulus, residue, parity):
    R = residue+modulus*((parity-residue) % 2)
    step = 2*modulus
    f = lambda k: norm(a, b, Q, R+step*k, 1)
    center = F(-b*Q, a*a+b*b)
    j, H = one_dimensional_min(lambda x: f(x//2), 0, 2*(center-R)/step)
    return R+step*(j//2), H


def actual(a, b, Q, N, M, u, v):
    z = raw(a, b, Q, u, v)
    content = gcd(*z)
    primitive = [c//content for c in z]
    value = sum(c*M**j for j,c in enumerate(primitive))
    require(value > 0, 'positive nonzero original integer value')
    V = val(value)
    H = sum(map(abs, primitive))
    E = F(2**V, H)
    require(E <= M*M, 'same original integer ceiling')
    return E, V, H, content, primitive


def optimize(a, b, N, sigma, M):
    require(a == 3**sigma and gcd(a,b) == 1 and a % 2 == b % 2 == 1,
            'primitive pure-ternary original form')
    require((a*M+b) % 2**N == 0 and ((a*M+b)//2**N) % 2 == 1,
            'one exact odd source bank')
    Q = 2**N
    roots, modulus = {0}, 1
    best, best_actual, best_integer = F(0), F(0), F(0)
    best_row = None
    count = 0
    for L in range(sigma+1):
        if L:
            roots = {r+j*modulus for r in roots for j in range(3)
                     if ((r+j*modulus)**2+2) % (3*modulus) == 0}
            modulus *= 3
        require(len(roots) == (1 if L == 0 else 2), 'complete ternary root branches')
        shift = (Q*pow(b,-1,modulus)) % modulus if modulus > 1 else 0
        for rho in sorted(roots):
            residue = (rho-shift) % modulus
            for pu,pv in ((1,0),(0,1),(1,1)):
                u,v,H = lattice_min(a,b,Q,modulus,residue,pu,pv)
                score = F(2**(2*N+(pu and pv))*modulus,H)
                E,V,Hp,c,polynomial = actual(a,b,Q,N,M,u,v)
                require(c % modulus == 0 and E >= score, 'entire odd content paid')
                if score > best:
                    best = score
                    best_row = dict(L=L, rho=str(rho), u=str(u), v=str(v),
                                    source_precision=V, norm_bits=Hp.bit_length(),
                                    content=str(c), primitive=list(map(str,polynomial)))
                best_actual = max(best_actual,E)
                count += 1
            for p in (0,1):
                u,H = integer_min(a,b,Q,modulus,residue,p)
                score = F(2**(2*N+p)*modulus,H)
                best_integer = max(best_integer,score)
    require(best == best_actual, 'complete homogeneous optimum attained exactly')
    require(best >= best_integer, 'all integer parameters included by v=1')
    for u in range(-12,13):
        for v in range(0,13):
            if gcd(u,v) != 1:
                continue
            E,*_ = actual(a,b,Q,N,M,u,v)
            require(E <= best, 'coprime finite box below complete optimum')
    best_row.update(ratio=str(best), integer_ratio=str(best_integer),
                    gain=(log2(best.numerator)-log2(best.denominator))/2,
                    integer_gain=(log2(best_integer.numerator)-log2(best_integer.denominator))/2,
                    branches=count)
    return best_row


def small_test():
    # Exhaustively check the geometric minimization against a larger box.
    for a,b,Q in ((3,1,8),(9,5,16),(27,23,16),(3,3,8),(9,-5,-16)):
        for m in (1,3,5,9,27):
            for r in range(m):
                for p in ((1,0),(0,1),(1,1)):
                    u,v,H = lattice_min(a,b,Q,m,r,*p)
                    brute = min(norm(a,b,Q,x,y) for x in range(-50,51)
                                for y in range(-20,21)
                                if (x-r*y)%m == 0 and (x%2,y%2) == p)
                    require(H <= brute,'exact root-lattice minimum beats complete bounded box')
                    if abs(u) <= 50 and abs(v) <= 20:
                        require(H == brute,'bounded exact minimizer is independently exhaustive')


def content_and_controls():
    for sigma in (0,1,2,4):
        a=3**sigma
        for b in (1,5,7,23):
            for C in (1,5,7,11,13,25,35,65):
                for N in (1,4):
                    Q=2**N*C
                    for u in range(-9,10):
                        for v in range(10):
                            if gcd(u,v)!=1:
                                continue
                            z=raw(a,b,Q,u,v)
                            L=min(sigma,val(z[0],3))
                            expected=2**(u%2==0)*3**L*gcd(C,u*u+2*v*v)
                            require(gcd(*z)==expected,'complete homogeneous coefficient content')
    controls=[]
    # These are actual bank recurrences of the positive, signed and quinary
    # cycles. The H1 selector is not transferred to any bounded-depth cycle.
    for label,base,clock,C in (('plus_cycle',3,2,1),
                              ('minus_cycle',9,3,-1),
                              ('five_cycle',25,5,7)):
        for i in (1,3,7):
            a=base**i;N=clock*i;b=2**N-a;Q=2**N*C
            best=F(0)
            for u in range(-12,13):
                for v in range(13):
                    if gcd(u,v)!=1:
                        continue
                    E,*_=actual(a,b,Q,N,1,u,v)
                    best=max(best,E)
            require(best<=1,'inhabited control never gives an impossible source bound')
            controls.append(dict(name=label,i=i,best=str(best)))
    return controls


def main():
    small_test()
    controls=content_and_controls()
    records=[]
    for name,i in [('constant1',4),('constant1',8),('constant2',8),
                   ('constant4',8),('ramp',8),('thue',8),('ramp',16),
                   ('thue',16),('ramp',32),('thue',32)]:
        ds,gaps=word(name,i+3)
        f=data(ds,gaps)
        a,b,N=3**f['S'][i],f['B'][i],f['N'][i]
        M=1 if name == 'constant1' else f['M']
        row=optimize(a,b,N,f['S'][i],M)
        row.update(name=name,i=i,N=N,sigma=f['S'][i],M=str(M))
        records.append(row)
        print(json.dumps({k:v for k,v in row.items() if k not in ('primitive','content','M','rho')}),flush=True)
        (OUTPUT/(Path(__file__).stem+'.json')).write_text(json.dumps(dict(checks=CHECKS,controls=controls,rows=records),indent=2)+'\n')
    print('PASS',CHECKS,flush=True)


if __name__ == '__main__':
    main()
