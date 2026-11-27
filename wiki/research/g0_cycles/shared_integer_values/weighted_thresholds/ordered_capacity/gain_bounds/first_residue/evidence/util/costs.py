"""First tests of the terminal odd-part repair and exponent lift.

The certificate Q>=1 is sufficient for V, not proved globally here.
Q = 2^(6a+15(e+f-4)) r^35 w^15 / 2^(24b), w=W/2^ell.
The scan uses actual integer trajectories, not modular inverse targets.
"""
from fractions import Fraction

from .common import check, state


def energy(row):
    a,b,e,f,r,ell,W=(row[k] for k in ('a','b','e','f','r','ell','W'))
    w=W >> ell
    return Fraction((1 << (6*a+15*(e+f-4)))*r**35*w**15,1 << (24*b))


def first_cone(row):
    a,b,e,r=(row[k] for k in ('a','b','e','r'))
    power=24*b-6*a-15*(e-2)
    return power>0 and r**35 < (1 << power)


def first_cost(row):
    a,b,r,vp=(row[k] for k in ('a','b','r','vp'))
    z=3**(b+1)*vp+1
    return Fraction((1 << (3*b))*z**3,(1 << (6*a+6))*r**10)


def run():
    rows=0; eligible=0; minimum=None; argmin=None; cone=[]
    first_rows=0; cost_max=Fraction(0); cost_argmax=None
    # This completes the lower interval of the all-a, fixed-height
    # logarithm reduction checked by roots.py.
    for a in range(1,320):
        for r in range(1,4096,2):
            rows+=1
            row=state(a,r)
            if row is None:
                continue
            first_rows+=1
            cost=first_cost(row)
            check(cost<=1,'exact first-cost supplier counterexample')
            if cost>cost_max:
                cost_max=cost
                cost_argmax={k:v for k,v in row.items() if k!='ratio'}
            if first_cone(row):
                cone.append([a,r,row['b'],row['e']])
            if row['ell']<1:
                continue
            eligible+=1
            q=energy(row)
            check(q>=1,'terminal energy counterexample')
            if minimum is None or q<minimum:
                minimum=q;argmin={k:v for k,v in row.items() if k!='ratio'}
    check(cone==[[11,1,5,5]],'alternative actual-trajectory cone check')
    before=state(10,3);after=state(11,1)
    for k in ('b','e','f','vp','W','ell'):
        check(before[k]==after[k], 'zero-lift keeps both descents')
    check(not first_cone(before) and first_cone(after),
          'first-cone safety is not invariant under exponent lifting')
    factor=Fraction(64,3**35)
    check(energy(after)==factor*energy(before),'exact terminal-energy lift')
    check(first_cost(after)==Fraction(3**10,64)*first_cost(before),
          'first cost increases under the zero lift')
    # A native offset-five literal integer segment. Its violation must
    # survive the checker, so no unit certificate is transported to it.
    q5=dict(a=2,b=3,e=2,f=3,r=1,W=12,ell=2)
    # Recover the actual positive odd intermediate cofactor from the row.
    q5['vp']=(3**3+5*((1 << 1)-1))//(1 << 5)
    check(q5['vp']==1,'offset-five intermediate cofactor')
    check(3**4*q5['vp']+5*((1 << 2)-1)==(1 << 3)*q5['W'],
          'offset-five second literal descent')
    control=energy(q5)
    check(control<1,'offset-five defeats transported terminal certificate')
    # The infinite one-bit obstruction L10332 is harmless for first cost:
    # r=(20*2^b-1)/9>2^(b+1), z=5*3^(b+1)+1<18*3^b,
    # so first_cost < (18^3/2^22)*(27/128)^b < 1.
    family=[]
    check(18**3<2**22 and 27<128,'infinite one-bit-family cost bound')
    for b in (5,11,17,65,257,1001):
        r,rem=divmod(20*(1 << b)-1,9)
        check(rem==0,'one-bit-family integral source')
        row=state(1,r)
        check(row['b']==b and row['e']==2 and row['vp']==5,
              'one-bit-family actual first descent')
        check(first_cost(row)<1,'one-bit-family first cost')
        family.append(dict(b=b,r_bits=r.bit_length(),ell=row['ell']))
    lifts=[]
    for a,r in ((11,1),(1,7),(5,1),(1,23),(2,21)):
        row=state(a,r)
        if row is None:
            continue
        modulus=1 << (row['b']+row['e'])
        for t in (2,4,14):
            rr=r+t*modulus
            lifted=state(a,rr)
            check(lifted['b']==row['b'] and lifted['e']==row['e'],
                  'source lift keeps the exact first-run type')
            check(first_cost(lifted)<first_cost(row)*Fraction(r,rr)**7,
                  'strict nonlinear first-cost decrease under source lift')
            check(rr >= (1 << row['b']) and first_cost(lifted)<1,
                  'large-source cost is safe')
        lifts.append(dict(a=a,r=r,b=row['b'],e=row['e'],lifts=3))
    check(27<64 and 27<128,'large-source cost bases are strictly contracting')
    result=dict(actual_states=rows,eligible=eligible,minimum=str(minimum),
                argmin=argmin,cone_hits=cone,
                lift=dict(before=[10,3,5,5],after=[11,1,5,5],
                          factor=str(factor),before_energy=str(energy(before)),
                          after_energy=str(energy(after))),
                first_cost=dict(states=first_rows,maximum=str(cost_max),
                                argmax=cost_argmax,infinite_family=family,
                                source_lifts=lifts),
                offset_five=dict(tuple=q5,energy=str(control),V_ratio='3/2'))
    pass
    pass

    check(rows==653312 and first_rows==326639 and eligible==163310,'complete lower source domain')
    check(cost_max==Fraction(13222943861023,35184372088832),'resolved first-cost maximum')

    return result
