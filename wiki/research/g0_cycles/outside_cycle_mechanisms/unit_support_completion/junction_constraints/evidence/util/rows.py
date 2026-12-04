"""Exact full-index, local-congruence and constant witnesses."""
from fractions import Fraction as F
from math import isqrt


def check(p, text):
    if not p:
        raise ArithmeticError(text)


def wv(j, x, modulus=None):
    p,q=0,1
    for _ in range((j-1)//2):
        p,q=q,2*x*q-p
        if modulus:
            p%=modulus;q%=modulus
    return (q+p,q-p) if not modulus else ((q+p)%modulus,(q-p)%modulus)


def cheb(j,x):
    p,q=1,x
    for _ in range(1,j):
        p,q=q,2*x*q-p
    return q


def power_root(j, y):
    lo,hi=2,2
    while cheb(j,hi)<y:
        hi*=2
    while lo<hi:
        mid=(lo+hi)//2
        if cheb(j,mid)<y:
            lo=mid+1
        else:
            hi=mid
    return lo if cheb(j,lo)==y else None


def primitive_trace(y):
    # Any nonprimitive unit has a prime divisor of its full exponent.
    for p in range(2,y.bit_length()+1):
        if any(p%d==0 for d in range(2,isqrt(p)+1)):
            continue
        root=power_root(p,y)
        if root is not None:
            return False,(p,root)
    return True,None


def vp(n,p):
    check(n != 0, 'finite valuation')
    n=abs(n);v=0
    while n%p==0:
        n//=p;v+=1
    return v


def run():
    out={}
    # The claimed all-fundamental path has a terminal even-index row.
    out['five_outgoing_trace']=primitive_trace(31)
    check(out['five_outgoing_trace']==(False,(2,4)), '5 -> 1 index two')
    W,V=wv(5,43)
    n=7*W*W; pred=(4*n-1)//3
    check(3*n+1==2*11*V*V and 3*pred+1==4*n,'half-proper literal rows')
    check(primitive_trace(6*pred+1)[0], 'half-proper incoming full index one')
    check(primitive_trace(43)[0], 'outgoing core is full fundamental')
    out['proper_half_junction']={'g':7,'W':W,'V':V,'middle':n,'predecessor':pred,
                                'successor':11*V*V,'incoming_a':2,'outgoing_a':1,
                                'full_indices':[1,5]}
    # Arbitrarily long all-fundamental windows are proved by counting in the
    # owning proof; this is a literal first test with twenty prescribed a=1 rows.
    length=20
    for q in range(1,101):
        n=q*2**(length+1)-1
        if n%3==0:
            continue
        states=[q*3**i*2**(length+1-i)-1 for i in range(length+1)]
        if all(primitive_trace(6*x+1)[0] for x in states[:-1]):
            check(all(3*x+1==2*y for x,y in zip(states,states[1:])), 'ordinary window')
            out['all_fundamental_window']={'q':q,'length':length,'states':states};break
    else:
        raise ArithmeticError('no small planted primitive window')
    # Exact 2-adic growth in one row, not a source-forcing rule.
    count=0
    for u in range(1,102,2):
        for j in range(3,36,2):
            W,V=wv(j,6*u+1)
            check(vp(W*W-1,2)==vp(3*u+1,2)+vp(j*j-1,2),'outgoing W valuation')
            check(vp(V*V-1,2)==vp(j*j-1,2),'outgoing V valuation')
            count+=1
    out['dyadic_row_checks']=count
    # First test of period/order screening in the large incoming-exponent case.
    # These are exactly divisible candidates, not matched integer junctions.
    rows=[]
    for g in (5,7,11,13,17,19,23,25,29,31):
        for j in (5,7,11,13):
            t=wv(j,6*g+1)[0]
            for a in range(1,25):
                B=2**a*g;D=B-1
                if D%3 or (t*t-1)%D:
                    continue
                S2=t*t+(t*t-1)//D;S=isqrt(S2)
                rows.append({'g':g,'j':j,'a':a,'divides':True,'S_square':S*S==S2})
    out['large_a_divisibility_candidates']=rows
    check(rows and not any(r['S_square'] for r in rows), 'divisibility alone has nonmatches')
    # Fixed-index DP first test: integer residue sets, including ordinary
    # 2-adic exponent and 3-free core guards. No global inference is made.
    dp=[]
    for a in range(1,5):
        v0=next(v for v in range(1,2**(a+1),2) if vp(3*v+1,2)==a)
        for modulus in (64,243,125,49,121,169,17,19,23,29,31):
            outs={u*wv(5,6*u+1,modulus)[0]**2%modulus
                  for u in range(1,6*modulus,2) if u%3}
            ins=set()
            for k in range(3*modulus):
                v=v0+2**(a+1)*k
                if v%3:
                    ins.add(((3*v+1)//2**a)*wv(5,6*v+1,modulus)[1]**2%modulus)
            dp.append({'j':5,'J':5,'a':a,'modulus':modulus,'common_residues':len(outs&ins)})
    out['fixed_index_DP_local_tests']=dp
    # Constant checks in the uniform effective-bound derivation.
    check(768*2**38 < 10**15, 'three-log degree-four constant')
    check(2*2**38 < 10**12, 'rational three-log constant')
    check(96*2**44 < 10**16, 'quadratic four-log constant')
    check(F(8,3)**8 > 2001 and 1412+24*8<2000, 'closing logarithm bound')
    check(2001**4<10**14 and 271<1000, 'final polynomial bounds')
    out['uniform_constant_checks']=True
    controls = []
    for multiplier, offset, cycle in (
        (3,-1,(5,7)), (3,-1,(17,25,37,55,41,61,91)),
        (5,1,(13,33,83)), (5,1,(17,43,27)),
    ):
        exponents = []
        for n, successor in zip(cycle,cycle[1:]+cycle[:1]):
            value = multiplier*n+offset
            exponent = vp(value,2)
            check(value//2**exponent == successor, 'native control successor')
            check(primitive_trace(2*multiplier*n+offset)[0], 'native control full index one')
            exponents.append(exponent)
        controls.append({'multiplier':multiplier,'offset':offset,
                         'cycle':cycle,'exponents':exponents,'full_indices':[1]*len(cycle)})
    for denominator, states, exponents in ((7,(5,11),(1,3)),(5,(19,31,49),(1,1,3))):
        for n, successor, exponent in zip(states,states[1:]+states[:1],exponents):
            check(3*F(n,denominator)+1==2**exponent*F(successor,denominator),
                  'literal rational unit cycle')
            check(3*n+denominator==2**exponent*successor, 'exact offset clearing')
        controls.append({'multiplier':3,'literal_offset':1,'denominator':denominator,
                         'numerators':states,'exponents':exponents,'cleared_offset':denominator})
    out['literal_controls'] = controls
    return out
