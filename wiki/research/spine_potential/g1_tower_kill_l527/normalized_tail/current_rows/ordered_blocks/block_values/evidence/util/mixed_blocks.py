"""Exact author checks for mixed blocks."""
from fractions import Fraction as F
import json
import math

from common import OUTPUT, check


def v2(z):
    check(bool(z), "nonzero finite valuation")
    z = abs(z)
    return (z & -z).bit_length() - 1


def log2q(q):
    return math.log2(q.numerator)-math.log2(q.denominator)


def actual(seed, length, a=3, eta=1):
    x, word = seed, []
    for _ in range(length):
        b = x % 2
        word.append(b)
        x = (a*x+eta)//2 if b else x//2
    return word


def blocks(word, a, eta):
    u, v, O, t, out = 1, 0, 0, 0, []
    while t < len(word):
        if not word[t]:
            v += eta*2**t
            t += 1
            continue
        start, uu, vv, OO = t, u, v, O
        while t < len(word) and word[t]:
            u, v, O, t = a*u, a*v, O+1, t+1
        d = t-start
        while t < len(word) and not word[t]:
            v += eta*2**t
            t += 1
        g = t-start-d
        if not g or t == len(word):
            break
        A, B = a**d, 2**(d+g)
        c, H = A-B, eta*2**d*(2**g-1)
        row = (c*uu, c*vv+H*2**start)
        out.append(dict(t=start, end=t, O=OO, d=d, g=g, A=A, B=B,
                        c=c, H=H, u=uu, v=vv, row=row,
                        source_before=F(vv,uu), source_after=F(v,u)))
    return out


def bank(word, e, a, eta):
    # A compatible integral chart gives u*Y+v divisible by 2**e at time e.
    # The affine chart recursion includes the initial even gap.
    check(0 < e <= len(word), "full word covers the selected precision")
    u, v = 1, 0
    for t, b in enumerate(word[:e]):
        if b:
            u, v = a*u, a*v
        else:
            v += eta*2**t
    mod = 2**e
    return (-v*pow(u,-1,mod)) % mod


def det(w,z):
    return w[0]*z[1]-w[1]*z[0]


def pair_metric(first, second, a):
    check(first['end'] == second['t'], "consecutive full blocks")
    w, z = first['row'], second['row']
    dd = det(w,z)
    tau = first['c']*second['H']-second['c']*first['H']
    check(dd == a**first['O']*2**first['end']*tau,
          "transition term is the exact neighboring determinant")
    if not dd:
        return None
    O,d,h = first['O'],first['d'],second['d']
    Bi,Bj = first['B'],second['B']
    def coords(vect):
        u,v = vect
        lam = F(z[1]*u-z[0]*v,dd)
        mu = F(-w[1]*u+w[0]*v,dd)
        return (a**(O+d+h)*mu, a**(O+d)*(lam-Bj*mu), -Bi*a**O*lam)
    check(coords(w) == (0,a**(O+d),-Bi*a**O), "first full lift")
    check(coords(z) == (a**(O+d+h),-Bj*a**(O+d),0), "second full lift")
    sources = (second['source_after'],first['source_after'],first['source_before'])
    for row in (w,z,(1,0),(0,1)):
        cc=coords(row)
        check(sum(cc)==row[0] and sum(x*y for x,y in zip(cc,sources))==row[1],
              "three-coefficient full-source image")
    return coords


def minimum(rho,e,Y,coords):
    """Complete root-excluded lattice one-norm in three coefficient coordinates."""
    def dot(w,z):
        return sum(x*y for x,y in zip(coords(w),coords(z)))
    def norm(w):
        return sum(abs(x) for x in coords(w))
    b1,b2=(1,-rho),(0,2**e)
    while True:
        if dot(b2,b2)<dot(b1,b1):
            b1,b2=b2,b1
        k=math.floor(dot(b1,b2)/dot(b1,b1)+F(1,2))
        if not k:
            break
        b2=tuple(b2[i]-k*b1[i] for i in (0,1))
    candidates=[b1,b2]
    c1,c2=coords(b1),coords(b2)
    for j in (1,2):
        for x,y in zip(c1,c2):
            if not x:
                continue
            lo=math.floor(-j*y/x)
            for i in range(lo-1,lo+3):
                candidates.append(tuple(i*b1[k]+j*b2[k] for k in (0,1)))
    eligible=[w for w in candidates if w[0]*Y+w[1]]
    best=min(eligible,key=norm)
    check((best[0]*rho+best[1])%2**e==0, "full-prefix lattice membership")
    gcd=math.gcd(*best)
    check(gcd == 2**v2(gcd), "complete minimum already removes all odd content")
    return best,norm(best),coords(best), (b1,b2)


def brute(rho,e,Y,coords):
    # This independent bounded oracle is used only with small integral metrics.
    def norm(w):
        return sum(abs(x) for x in coords(w))
    best=(0,2**e)
    D=norm(best)
    # Metrics used below all contain the coordinates u and v themselves.
    bound=math.floor(D)
    for u in range(-bound,bound+1):
        v0=(-rho*u)%2**e
        for v in range(v0+math.ceil(F(-bound-v0,2**e))*2**e,bound+1,2**e):
            if Y*u+v and norm((u,v))<D:
                best,D=(u,v),norm((u,v))
    return best,D


def oracle_checks():
    count=0
    for s,t in ((1,1),(3,-2),(-2,-3)):
        coords=lambda w: (F(w[0]),F(w[1]),F(s*w[0]+t*w[1]))
        for e in range(1,5):
            for rho in range(2**e):
                for Y in (1,4):
                    _,D,_,_=minimum(rho,e,Y,coords)
                    _,B=brute(rho,e,Y,coords)
                    check(D==B,"complete three-term optimizer agrees with independent oracle")
                    count+=1
    return count


def case(word,a,eta,Y,label,limit=20):
    an=blocks(word,a,eta)
    rho_all=bank(word,len(word),a,eta)
    out=[]
    rank_one=0
    for first,second in zip(an,an[1:]):
        coords=pair_metric(first,second,a)
        if coords is None:
            rank_one+=1
            continue
        fv=second['row'][0]*rho_all+second['row'][1]
        if not fv:
            continue
        e=v2(fv)
        if e >= len(word):
            continue
        rho=rho_all % 2**e
        w,D,cc,reduced=minimum(rho,e,Y,coords)
        price=abs(Y)+abs(second['source_after'])
        g=math.gcd(*w)
        effective=e-v2(g)
        pay=D*price
        agrees=(rho-Y)%2**e==0
        gaussian=reduced[0]
        gaussian_cost=sum(abs(z) for z in coords(gaussian))
        if agrees:
            check(pay>=2**e,"actual integer ceiling after complete mixed optimization")
        # Clear the actual polynomial, not merely its weighted coefficients.
        N=second['O']+second['d']
        powers=(0,second['d'],first['d']+second['d'])
        polys=[cc[i]/(2**q*a**(N-q)) for i,q in enumerate(powers)]
        clearing=math.lcm(*(c.denominator for c in polys))
        full_gcd=math.gcd(clearing*w[0],clearing*w[1])
        check(full_gcd==clearing*g,"cleared polynomial image has the full endpoint gcd")
        check(e+v2(clearing)-v2(full_gcd)==effective,"full clearing retains effective precision")
        first_g=math.gcd(*first['row'])
        second_g=math.gcd(*second['row'])
        second_pay=F(a**second['O']*(second['A']+second['B']),second_g)*price
        out.append(dict(t=first['t'],d=first['d'],g=first['g'],
                        next_d=second['d'],next_g=second['g'],e=e,
                        effective=effective,agrees=agrees,image=list(map(str,w)),
                        gcd=str(g),cost=str(D),price=str(price),paid=str(pay),
                        gaussian_image=list(map(str,gaussian)),
                        gaussian_is_root=(gaussian[0]*Y+gaussian[1]==0),
                        gaussian_paid=str(gaussian_cost*price),
                        margin=e-log2q(pay),individual_margin=e-log2q(second_pay),
                        mixed_to_individual=float(pay/second_pay),
                        clearing=str(clearing)))
        if len(out)>=limit:
            break
    return dict(label=label,a=a,eta=eta,Y=Y,rank_one_pairs=rank_one,rows=out)


def run():
    oracle=oracle_checks()
    outputs=[]
    for seed,a,eta in ((27,3,1),(35,3,1),(751,3,1),(4095,3,1),(17,3,-1),(7,5,1)):
        outputs.append(case(actual(seed,600,a,eta),a,eta,(a-2)*seed+eta,f'actual_{a}_{eta}_{seed}'))
    word=[bit for d in range(2,19) for _ in range(8) for bit in [1]*d+[0]]
    for a,eta,Y in ((3,1,8),(3,-1,8),(5,1,22)):
        outputs.append(case(word,a,eta,Y,f'P9_{a}_{eta}',limit=12))
    root = next(row for row in outputs[0]['rows']
                if (row['d'],row['g'],row['next_d'],row['next_g'],row['e'])
                == (1,1,2,1,16))
    check(root['gaussian_image'] == ['1','-28'] and root['gaussian_is_root'],
          'the retained Gaussian counterexample is the exact bank root')
    check(F(root['gaussian_paid']) == F(461766656,59049)
          and F(root['paid']) == F(27867873280,59049),
          'retained root and nonroot costs are recomputed exactly')
    check(sum(len(case_['rows']) for case_ in outputs[:6]) == 92
          and sum(len(case_['rows']) for case_ in outputs[6:]) == 36,
          'declared actual and formal pair coverage')
    path=OUTPUT/'mixed_blocks.json'
    path.write_text(json.dumps(dict(oracle=oracle,cases=outputs),indent=2)+'\n')
    print('Independent complete three-term oracle cases:',oracle)
    print('Exact full-source mixed pairs: 92 actual and 36 formal controls.')
    print('Seed 27 root and complete nonroot costs:',root['gaussian_paid'],root['paid'])
    print('All complete image, primitive precision, root and paid-ceiling checks passed.')
