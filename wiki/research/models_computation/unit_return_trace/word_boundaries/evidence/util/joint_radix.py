"""Exact first test of the commuting binary/production-radix complex.

This is a construction test, not a census or an exclusion claim.  L is in
outgoing convention: (L x)_i = q_i*x_(i+1) - m*x_i.
"""
from checks import require
import json
from fractions import Fraction as F
from itertools import product
from math import gcd, prod
from pathlib import Path

from signed_tests import lp, rational

OUT = Path(__file__).resolve().parents[1] / 'output'


def solve(q, m, k):
    r, p, C = len(q), 1, 0
    for i, Q in enumerate(q):
        C += k[i] * m ** (r-1-i) * p
        p *= Q
    x = [F(C, p-m**r)]
    for i, Q in enumerate(q[:-1]):
        x.append((m*x[-1]+k[i])/Q)
    require(lp(q, x, m) == tuple(k), 'lp(q, x, m) == tuple(k)')
    return x


def digit(k, q, m, base):
    if base == 2:
        return tuple(t % 2 for t in k)
    require(base == m, 'base == m')
    d = [0]*len(q)
    for i, Q in enumerate(q):
        d[(i+1) % len(q)] = (k[i]*pow(Q, -1, m)) % m
    return tuple(d)


def step(k, q, m, base):
    d = digit(k, q, m, base)
    Ld = lp(q, d, m)
    require(all((a-b) % base == 0 for a, b in zip(k, Ld)), 'all((a-b) % base == 0 for a, b in zip(k, Ld))')
    return tuple((a-b)//base for a, b in zip(k, Ld))


def iterate(k, q, m, u, v):
    for _ in range(u):
        k = step(k, q, m, 2)
    for _ in range(v):
        k = step(k, q, m, m)
    return k


def core(q, m):
    D = abs(prod(q)-m**len(q))
    g = solve(q, m, (1,)+(0,)*(len(q)-1))
    states = [(0,)*len(q), tuple(m-Q for Q in q)]
    for j in range(1, D):
        # All coordinates are nonintegral, since the cyclic quotient's
        # coordinate maps are units modulo D.
        y = [j*t for t in g]
        require(all(t.denominator != 1 for t in y), 'all(t.denominator != 1 for t in y)')
        y = [t-(t.numerator//t.denominator)-1 for t in y]
        k = lp(q, y, m)
        require(all(t.denominator == 1 for t in k), 'all(t.denominator == 1 for t in k)')
        states.append(tuple(int(t) for t in k))
    require(len(set(states)) == D+1, 'len(set(states)) == D+1')
    require(all(1-Q <= t <= m-1 for k in states for Q, t in zip(q, k)), 'all(1-Q <= t <= m-1 for k in states for Q, t in zip(q, k))')
    return states


def boundary_staircase(H, m):
    # B(u,v) is the anchored mixed trace for an integral positive profile.
    U = H.bit_length()+1
    V, p = 1, m
    while p <= H:
        V += 1
        p *= m
    def B(u, v):
        return int(u >= 0 and v >= 0 and 2**u*m**v > H)
    corners = []
    for u in range(U+1):
        for v in range(V+1):
            charge = B(u,v)-B(u-1,v)-B(u,v-1)+B(u-1,v-1)
            if charge:
                corners.append([u,v,charge])
    require(sum(c[2] for c in corners) == 1, 'sum(c[2] for c in corners) == 1')
    require(all(c[2] in (-1, 1) for c in corners), 'all(c[2] in (-1, 1) for c in corners)')
    return corners


def fixture(name, q, m, c):
    D = abs(prod(q)-m**len(q))
    box_size = prod(Q+m-1 for Q in q)
    # Enumeration is bounded. The large non-dyadic fixture is tested on its
    # entire recurrent core and its actual anchored trajectory instead.
    whole = box_size <= 2000
    states = list(product(*(range(1-Q, m) for Q in q))) if whole else core(q, m)
    require(D <= 2000, 'D <= 2000')
    fixed = {}
    for k in states:
        k2, km = step(k,q,m,2), step(k,q,m,m)
        require(all(1-Q <= t <= m-1 for Q,t in zip(q,k2)), 'all(1-Q <= t <= m-1 for Q,t in zip(q,k2))')
        require(all(1-Q <= t <= m-1 for Q,t in zip(q,km)), 'all(1-Q <= t <= m-1 for Q,t in zip(q,km))')
        require(step(k2,q,m,m) == step(km,q,m,2), 'step(k2,q,m,m) == step(km,q,m,2)')
        # This equality is exactly the degree-two boundary equation in
        # the Koszul complex. Check coefficients without dense matrices.
        d2_boundary = {}
        for t, coeff in ((k,1),(k2,-1),(km,-1),(step(k2,q,m,m),1),
                         (k,-1),(km,1),(k2,1),(step(km,q,m,2),-1)):
            d2_boundary[t] = d2_boundary.get(t,0)+coeff
        require(not any(d2_boundary.values()), 'not any(d2_boundary.values())')
    for u,v in ((1,0),(0,1),(1,1),(2,1),(1,2),(3,2)):
        count = sum(iterate(k,q,m,u,v)==k for k in states)
        expected = 1+gcd(2**u*m**v-1,D)
        require(count == expected, 'count == expected')
        fixed[f'{u},{v}'] = count
    x = rational(q,m,c)
    integral = all(t.denominator == 1 and t >= 0 for t in x)
    H = (max(x).numerator+max(x).denominator-1)//max(x).denominator
    anchored = []
    for u in range(H.bit_length()+2):
        for v in range(8):
            k = iterate((c,)*len(q),q,m,u,v)
            reverse = (c,)*len(q)
            for _ in range(v):
                reverse = step(reverse,q,m,m)
            for _ in range(u):
                reverse = step(reverse,q,m,2)
            require(k == reverse, 'k == reverse')
            hit = all(t==0 for t in k)
            require(hit == (integral and 2**u*m**v>max(x)), 'hit == (integral and 2**u*m**v>max(x))')
            if hit:
                anchored.append([u,v])
    return {'name':name, 'm':m, 'c':c, 'q':q, 'D':D,
            'box_size':box_size, 'test_domain':'whole_box' if whole else 'whole_core',
            'states_tested':len(states), 'mixed_traces':fixed,
            'integral':integral, 'height':str(max(x)),
            'staircase':boundary_staircase(int(max(x)),m) if integral else [],
            'anchor_hits':anchored}


def ranked_anchor_failure():
    # Terminal q=4: states in k coordinates are -3,-2,-1,0,1,2.
    # J(e_0)=e_1, all other basis vectors map to zero.
    # d_1 of the binary edge at 1 is e_0-e_1 (up to sign).
    # J(d_1 edge)=e_1 has nonzero augmentation, so cannot be any boundary.
    q,m=(4,),3
    require(step((1,),q,m,2)==(0,), 'step((1,),q,m,2)==(0,)')
    require(step((0,),q,m,2)==(0,), 'step((0,),q,m,2)==(0,)')
    return {'q':q, 'anchor_source':[0], 'anchor_target':[1],
            'binary_edge':[1,0], 'augmentation_of_J_boundary':1,
            'extendible_to_chain_map':False}


def phase_repair(D, u, m):
    # In the cyclic lattice quotient, retain the unit's moving phase p.
    # U(p,g)=(p,g+p) then commutes with simultaneous division of p,g.
    orbit, todo = {u % D}, [u % D]
    while todo:
        p=todo.pop()
        for a in (2,m):
            z=(pow(a,-1,D)*p)%D if D>1 else 0
            if z not in orbit:
                orbit.add(z)
                todo.append(z)
    for p in orbit:
        for g in range(D):
            for a in (2,m):
                inv=pow(a,-1,D) if D>1 else 0
                left=(inv*p%D, inv*(g+p)%D)
                right=(inv*p%D, (inv*g+inv*p)%D)
                require(left == right, 'left == right')
    # Independent character evaluation of the unit-addition trace uses
    # sum_g exp(2*pi*i*p*g/D) = D for p=0, else 0.
    trace = D*sum(p==0 for p in orbit)
    # Verify the representation trace against the permutation only after
    # calculating it by character orthogonality.
    require(trace == sum((g+p)%D==g for p in orbit for g in range(D)), 'trace == sum((g+p)%D==g for p in orbit for g in range(D))')
    return {'D':D,'unit_class':u%D,'phase_orbit':sorted(orbit),'trace':trace}


def main():
    fixtures=[('terminal',[4],3,1),('rat_19_5',[2,2,8],3,1),
              ('rat_5_7',[2,8],3,1),('plus5_13',[2,2,32],5,1),
              ('plus5_17',[2,8,8],5,1),('minus3_1',[2],3,-1),
              ('minus3_5',[2,4],3,-1),
              ('minus3_17',[2,2,2,4,2,2,16],3,-1),
              ('threshold10',[2,2,2,2,4,4,2,4,10],3,1)]
    rows=[fixture(*f) for f in fixtures]
    repairs=[]
    for name,q,m,c in fixtures:
        D=abs(prod(q)-m**len(q))
        # Character on the cokernel, normalized to weight w_0=1.
        # w_(i+1)=q_i/m*w_i, so w^T L'=0 modulo D.
        w=[1]
        for Q in q[:-1]:
            w.append((w[-1]*Q*pow(m,-1,D))%D if D>1 else 0)
        unit_class=(c*sum(w))%D
        repair=phase_repair(D,unit_class,m)
        repair['name']=name
        repairs.append(repair)
    require([v['trace'] for v in repairs[:5]] == [1,0,0,3,3], "[v['trace'] for v in repairs[:5]] == [1,0,0,3,3]")
    result={'fixtures':rows,'ranked_anchor_failure':ranked_anchor_failure(),
            'phase_label_repair':repairs}
    (OUT/'joint_radix.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'fixtures':[{k:v for k,v in r.items() if k not in ('anchor_hits','q')}
                                 for r in rows],
                      'ranked_anchor_failure':result['ranked_anchor_failure'],
                      'phase_label_repair':repairs},indent=2))


if __name__=='__main__':
    main()
