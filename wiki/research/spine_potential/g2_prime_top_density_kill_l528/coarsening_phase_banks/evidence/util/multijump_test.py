"""Exact separate-parameter jump test and a costed two-channel repair.

No orbit parameter is selected freely on an actual source. The finite source
tests use the literal normalization and retain all new residues and divisors.
"""

from fractions import Fraction as Q
from math import gcd, lcm
from .common import need, output_path, surplus_bounds
import json

import sympy as sp


def normal(x, base=3):
    while x < 1:
        x *= base
    while x >= base:
        x /= base
    return x


def g(x, base=3):
    return 1 / normal(x, base)


def psi(r, x, base=3):
    x = normal(x, base)
    return (r * x).__floor__() / x


def polynomial_checks():
    x, y = sp.symbols('X Y')
    p15 = -sp.Rational(1, 2) + sp.Rational(3, 4) / x
    p15 += sp.Rational(9, 8) / x**2 + sp.Rational(9, 16) / x**3
    p20 = sp.Rational(1, 2) + x + sp.Rational(3, 4) / x
    p21 = sp.Rational(3, 5) * x
    p2 = p20 + y * p21
    need(sp.gcd(16 * x**3 * p15, sp.diff(16 * x**3 * p15, x)) == 1,
         'R=3/2 single orbit polynomial squarefree')
    need(sp.gcd(p20 * 4 * x, p21 * 5) == 1,
         'separate orbit polynomials have rational gcd one')
    need(sp.expand(sp.Rational(5, 3) / x * p21) == 1,
         'orbitwise Bezout uses isolated component')
    f0, f1 = 20*p20, 20*p21
    q0 = 6*x**2+9*x
    q1 = -(10*x**2+20*x+15+11/x)
    need(sp.expand(q0*f0+q1*f1) == 3, 'integral orbit ideal contains three')
    need(int(f0.subs(x, 1)) % 3 == int(f1.subs(x, 1)) % 3 == 0,
         'integral orbit ideal contains no integer prime to three')
    q3 = x - sp.Rational(1, 2)
    q4 = sp.Rational(3, 4) / x - sp.Rational(1, 2)
    need(sp.expand(q3 + 2 * x * q4) == 1, 'two-channel integral inverse')
    # Rational x covers every open cell and every discontinuity of both
    # identities; within each cell multiplication by x makes them constant.
    grid = {Q(k, 120) for k in range(120, 360)}
    grid |= {Q(1), Q(4, 3), Q(3, 2), Q(2), Q(5, 2), Q(8, 3)}
    count = 0
    for z in sorted(grid):
        lhs = psi(Q(3, 2), z)
        rhs = -g(z) / 2 + Q(3, 4) * g(z / 2)
        rhs += Q(9, 8) * g(z / 4) + Q(9, 16) * g(z / 8)
        need(lhs == rhs, 'complete R=3/2 jump polynomial')
        need(psi(Q(2), z) == g(z) / 2 + g(2 * z)
             + Q(3, 4) * g(z / 2) + Q(3, 5) * g(Q(2, 5) * z),
             'complete R=2 jump polynomial')
        u = (2 * z).__floor__()
        prev = normal(2 * z)
        up = (2 * prev).__floor__()
        a = 0 if 2 * z < 3 else 1
        need(u // 3 + 3**a * (up // 4) == 1, 'two quotient channels')
        need(g(z) * (u // 3) + 2 * g(2 * z) * (up // 4) == g(z),
             'two-channel phase identity')
        count += 1
    quinary_x = Q(3)
    quinary_prev = normal(2 * quinary_x, 5)
    quinary_row = int(2 * quinary_x) // 3 + 5 * (int(2 * quinary_prev) // 4)
    need(quinary_row == 2, 'unchanged ternary identity fails for five')
    return dict(
        R15_single_orbit=str(p15), R15_primitive=str(sp.expand(16*x**3*p15)),
        R2_orbits=[str(p20), str(p21)], R2_whole=str(p2),
        R2_integral_common_polynomial_gcd=1,
        R2_integral_constant_ideal='3 Z',
        R2_integral_bezout=[str(q0),str(q1)],
        scalar_obstruction='the whole symbol is nonunit; shifts multiply it',
        two_channel_symbols=[str(q3), str(q4)],
        two_channel_identity='Q3 + 2 X Q4 = 1',
        exact_phase_points=count,
        quinary_changed_base=dict(x='3', row=quinary_row, target=1),
    )


def orbit(seed, mode='canonical', threshold=1):
    values, odd, Ps, Es = [seed], [0], [1], [0]
    n = seed
    for t in range(20000):
        if n == 1:
            break
        bit = n % 2
        Ps.append(Ps[-1] * 3**bit)
        Es.append(3**bit * Es[-1] + (1-bit) * 2**t)
        odd.append(odd[-1]+bit)
        n = (3*n+1)//2 if bit else n//2
        values.append(n)
    need(n == 1, 'finite calibration reaches terminal two-cycle')
    z = [n+1 for n in values]
    levels, counts, quotients = [], [], []
    a = 0
    for t, (P, E, zz) in enumerate(zip(Ps, Es, z)):
        need(P*(seed+1)+E == 2**t*zz, 'one original source throughout')
        if mode == 'canonical':
            while 3**(a+1)*2**t <= P+E:
                a += 1
            while 3**a*2**t > P+E:
                a -= 1
            need(0 <= a <= odd[t], 'canonical level available')
        else:
            a = 0
            while 2*threshold*3**(a+1) <= zz:
                a += 1
            # Rows below the physical range are left outside this model.
            if zz < 2*threshold:
                a = -1
        levels.append(a)
        counts.append(odd[t]-a)
        quotients.append(zz//3**a if a >= 0 else None)
    depths = [(v & -v).bit_length()-1 for v in z]
    D = [0]*len(z)
    D[-1] = 3
    for t in range(len(z)-2, -1, -1):
        D[t] = max(3*depths[t], D[t+1]-2)
    return dict(seed=seed,z=z,O=odd,P=Ps,E=Es,a=levels,Op=counts,u=quotients,d=depths,D=D,
                mode=mode,threshold=threshold)


def pair(d, t, shift):
    T = t+shift
    if min(d['Op'][T], d['Op'][T-1]) < 1 or min(d['a'][T],d['a'][T-1]) < 0:
        return None
    threshold=d['threshold']
    dc = [d['Op'][T]-d['Op'][t], d['Op'][T-1]-d['Op'][t-1]]
    omega = max(dc)
    lam = [3**(omega-c) for c in dc]
    divisors = [threshold*3**(d['a'][T]+1), 4*threshold*3**d['a'][T-1]]
    places = [T, T-1]
    residues = [d['z'][i] % mod for i,mod in zip(places,divisors)]
    vals = [d['z'][i]//mod for i,mod in zip(places,divisors)]
    # The additional dyadic denominator is part of the original clearing.
    a = sum(Q(w*d['P'][i]*2**(T+2-i), mod)
            for i,mod,w in zip(places,divisors,lam))
    b = sum(Q(w*(d['E'][i]-2**i*r)*2**(T+2-i), mod)
            for i,mod,w,r in zip(places,divisors,lam,residues)) - 2**(T+2)
    # A threshold beyond one has an additional numerator denominator.
    a,b = threshold*a,threshold*b
    need(a.denominator == b.denominator == 1, 'full mixed divisors clear')
    a,b = int(a),int(b)
    val = sum(w*v for w,v in zip(lam,vals))-1
    need(a*(d['seed']+1)+b == threshold*2**(T+2)*val, 'complete mixed image')
    need(a == 10*3**(d['Op'][t]+omega-1), 'exact source formula')
    content=gcd(a,b)
    ap,bp=a//content,b//content
    result=dict(shift=shift, value=val, pair=[str(a),str(b)],
                primitive=[str(ap),str(bp)],content=str(content),
                residues=list(map(str,residues)),divisors=list(map(str,divisors)),
                aligned_coefficients=lam, source=str(Q(a,2**(T+2))))
    if val:
        ev=ap*(d['seed']+1)+bp
        precision=(abs(ev)&-abs(ev)).bit_length()-1
        h=abs(ap)+abs(bp)
        need(2**precision <= (d['seed']+1)*h, 'fixed source consumer')
        need(2**precision*abs(a) <= threshold*abs(val)*2**(T+2)*h,
             'positive source bound')
        if d['mode']=='self':
            need(val in (-1,1), 'self-normalized firings are signed units')
            K=Q(d['z'][T]*2**T,d['P'][T])
            need(Q(2**precision,h) <= 3*K/5,
                 'finite completion bounds every mixed unit image')
            if val == -1:
                need(d['z'][T-1] == 4*threshold*3**d['a'][T]-1,
                     'exact negative boundary event')
                need(b < 0 and a > 0, 'negative boundary has opposite source sign')
                need(2**precision < h, 'negative firing has negative surplus')
            else:
                need(d['z'][T-1] == 6*threshold*3**d['a'][T]-1,
                     'exact positive boundary event')
                need(Q(2**precision,h) <= 2*K/5, 'positive boundary bound')
            result['completion']=str(K)
            result['event_state']=str(d['z'][T]-1)
        result.update(precision=precision,height=str(h),surplus_bounds=surplus_bounds(precision,h))
    return result


def actual(seed, mode='canonical', threshold=1):
    d=orbit(seed, mode, threshold)
    banks=[]
    for t in range(1,len(d['z'])-1):
        if d['Op'][t] != d['Op'][t-1] or d['Op'][t] < 1:
            continue
        first=pair(d,t,0)
        if first is None:
            continue
        if first['value']:
            continue
        rows=[first]
        for s in range(1,len(d['z'])-t):
            row=pair(d,t,s)
            if row is None:
                break
            rows.append(row)
            if row['value']:
                break
        banks.append(dict(start=t, pd_pair=[d['D'][i]==3*d['d'][i] for i in (t,t-1)],
                          original_depths=[d['d'][i] for i in (t,t-1)],
                          zero_length=next((j for j,r in enumerate(rows) if r['value']),len(rows)),
                          first=rows[0], last=rows[-1]))
    best=sorted(banks,key=lambda b:(all(b['pd_pair']),b['zero_length']),reverse=True)
    return dict(seed=str(seed),mode=mode,threshold=threshold,terminal_clock=len(d['z'])-1,banks=len(banks),
                both_original_pd=sum(all(b['pd_pair']) for b in banks),
                max_zero_length=max((b['zero_length'] for b in banks),default=0),
                examples=best[:3])


def main():
    result=polynomial_checks()
    # Complete, fixed ordinary histories; Z_a changes with a and is labelled so.
    seeds=[27,23547,837799,1980976057694848447]
    seeds += [7*(3**(3*a+2)-1)//22-1 for a in (6,11,16,31)]
    result['actual']=[actual(n) for n in seeds]
    result['actual'] += [actual(n,'self') for n in seeds]
    output=output_path(__file__)
    output.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k!='actual'},indent=2))
    for row in result['actual']:
        print({k:v for k,v in row.items() if k!='examples'})


if __name__=='__main__':
    main()
