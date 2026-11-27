"""Complete finite mixed-window optimization with exact FLINT rationals."""
from itertools import combinations
from math import gcd
from flint import fmpq as Q
from common import check

def anchors(seed, a=3, eta=1):
    x, t, O, v = seed, 0, 0, 0
    prior = False
    rows = []
    seen = set()
    while t < 8000:
        if x in seen:
            if (a, eta) == (3, 1):
                check(x in (1, 2), 'positive-three finite witness reaches the terminal cycle')
            return rows
        seen.add(x)
        odd = x % 2
        if odd and not prior:
            R = (a-2)*x+eta
            if R <= 0:
                return rows
            rows.append(dict(t=t, O=O, R=R,
                             d=(R & -R).bit_length()-1,
                             h=Q(2**t, a**O), S=Q(v, a**O)))
        prior = odd
        if odd:
            x = (a*x+eta)//2
            O += 1
            v *= a
        else:
            x //= 2
            v += eta*2**t
        t += 1
    raise RuntimeError('Orbit did not reach a repeated state within 8000 steps')


def triple_map(rows, idx):
    hs = [rows[i]['h'] for i in idx]
    ss = [rows[i]['S'] for i in idx]
    aa, bb = hs[0]-hs[2], hs[1]-hs[2]
    cc, dd = ss[0]-ss[2], ss[1]-ss[2]
    det = aa*dd-bb*cc
    if not det:
        return None
    slope = [(-hs[2]*dd+bb*ss[2])/det,
             (-aa*ss[2]+hs[2]*cc)/det]
    slope.append(1-sum(slope))
    inter = [-bb/det, aa/det]
    inter.append(-sum(inter))
    return slope, inter


def minimum(Y, E, lift):
    aa, bb = lift
    gram = (sum(x*x for x in aa), sum(x*y for x,y in zip(aa,bb)),
            sum(x*x for x in bb))

    def dot(w,z):
        return gram[0]*w[0]*z[0]+gram[1]*(w[0]*z[1]+w[1]*z[0])+gram[2]*w[1]*z[1]

    def coords(w):
        return [a*w[0]+b*w[1] for a,b in zip(aa,bb)]

    def floor(q):
        return int(q.numerator)//int(q.denominator)

    b1, b2 = (1,-Y), (0,2**E)
    while True:
        if dot(b2,b2)<dot(b1,b1):
            b1,b2=b2,b1
        k=floor(dot(b1,b2)/dot(b1,b1)+Q(1,2))
        if not k:
            break
        b2=tuple(b2[i]-k*b1[i] for i in (0,1))
    c1,c2=coords(b1),coords(b2)
    candidates=[b1,b2]
    for j in (1,2):
        for x,y in zip(c1,c2):
            if x:
                lo=floor(-j*y/x)
                for i in range(lo-1,lo+3):
                    candidates.append(tuple(i*b1[k]+j*b2[k] for k in (0,1)))
    answers=[(sum(abs(x) for x in coords(w)),w) for w in candidates if Y*w[0]+w[1]]
    D,w=min(answers)
    check((Y*w[0]+w[1]) % 2**E == 0, 'full-prefix congruence')
    return D,w


def best(rows,n,Y,only=None):
    E=rows[n]['t']+rows[n]['d']
    choices=[]
    for idx in only if only is not None else combinations(range(n+1),3):
        lift=triple_map(rows,idx)
        if lift:
            D,w=minimum(Y,E,lift)
            choices.append((D,idx,w))
    if not choices:
        return None
    D,idx,w=min(choices)
    Pi=Y+rows[n]['S']
    r=Q(2**E)/(D*Pi)
    check(0<r<1, 'actual positive-three ceiling')
    g=gcd(*w)
    check(g==(g & -g),'odd saturation')
    eff=E-(g.bit_length()-1)
    prim=(w[0]//g,w[1]//g)
    if r>Q(1,2):
        check(abs(Y*prim[0]+prim[1])==2**eff, 'unit-value coset')
        check(prim[0] and 2**(eff+1)>Pi, 'effective precision floor')
    return dict(r=r, idx=idx, image=w, E=E, D=D, eff=eff, prim=prim)


def width(rows,n,Y):
    choices=[]
    for i,j in combinations(range(n+1),2):
        hi,hj=rows[i]['h'],rows[j]['h']
        yi,yj=Y+rows[i]['S'],Y+rows[j]['S']
        choices.append((abs(yi*hj-yj*hi)/(hi+hj),(i,j)))
    return max(choices)
