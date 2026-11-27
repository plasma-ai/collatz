"""Causal primitive pins, full prefix, clearing and control maps."""
from math import gcd, lcm
from itertools import combinations
from optimizer import Q, triple_map
from common import check

def orbit_prefix(seed,a,eta,limit=500):
    x,t,O,v=seed,0,0,0
    rows=[]
    prefix=[]
    prior=False
    while t<limit:
        odd=x%2
        R=(a-2)*x+eta
        if R<=0:
            break
        if odd and not prior:
            d=(R&-R).bit_length()-1
            if t+d>=limit:
                break
            rows.append(dict(t=t,O=O,R=R,d=d,h=Q(2**t,a**O),S=Q(v,a**O)))
        prior=odd
        if odd:
            x=(a*x+eta)//2
            O+=1
            v*=a
        else:
            x//=2
            v+=eta*2**t
        t+=1
        prefix.append((O,v))
    return rows,prefix


def floor(q):
    return int(q.numerator)//int(q.denominator)


def run(seed,a,eta):
    Y=(a-2)*seed+eta
    rows,prefix=orbit_prefix(seed,a,eta)
    roots=[]
    for end in range(2,min(len(rows),10)):
        for idx in combinations(range(end+1),3):
            lift=triple_map(rows,idx)
            if lift:
                aa,bb=lift
                root=[aa[j]-Y*bb[j] for j in range(3)]
                roots.append((end,idx,root))
        if roots:
            break
    check(roots,'rank-two control window')
    end,J,root=roots[0]
    C=sum(abs(z) for z in root)
    check(sum(root)==1,'fixed root slope')
    check(sum(rows[J[j]]['S']*root[j] for j in range(3))==-Y,'fixed complete root')
    check(sum(rows[J[j]]['h']*root[j] for j in range(3))==0,'fixed root mixed constraint')
    out=[]
    for n in range(end,min(len(rows),16)):
        E=rows[n]['t']+rows[n]['d']
        if E>len(prefix):
            continue
        M=2**E
        OE,vE=prefix[E-1]
        rho=-vE*pow(a**OE,-1,M)%M
        check(rho==Y%M,'independent whole-prefix congruence')
        Pi=abs(Y)+abs(rows[n]['S'])
        choices=[]
        for i,j in combinations(range(n+1),2):
            hi,hj=rows[i]['h'],rows[j]['h']
            yi,yj=Y+rows[i]['S'],Y+rows[j]['S']
            A=yi*hj-yj*hi
            choices.append((abs(A)/(hi+hj),i,j,A))
        K,i,j,A=max(choices)
        check(0<K<Pi,'positive-chart width with absolute price')
        z=[Q(0) for _ in range(n+1)]
        z[i]=rows[j]['h']*M/A
        z[j]=-rows[i]['h']*M/A
        ureal=sum(z)
        u=2*floor(ureal/2)+1
        check(abs(u-ureal)<=1,'nearest odd slope')
        for k,index in enumerate(J):
            z[index]+=(u-ureal)*root[k]
        v=M-Y*u
        check(sum(z)==u and sum(rows[k]['S']*z[k] for k in range(n+1))==v,
              'complete original-bank image')
        check(sum(rows[k]['h']*z[k] for k in range(n+1))==0,'mixed constraint')
        D=sum(abs(x) for x in z)
        check(gcd(u,v)==1 and Y*u+v==M,'unit-value primitive image')
        check((rho*u+v)%M==0,'independent certified precision retained')
        check(D<=Q(M)/K+C,'fixed-root rounding cost')
        degree=rows[n]['O']
        polynomial=[z[k]/(a**rows[k]['O']*2**(degree-rows[k]['O']))
                    for k in range(n+1)]
        clearing=lcm(*(int(x.denominator) for x in polynomial))
        check(all((clearing*x).denominator==1 for x in polynomial),'integer polynomial clearing')
        check(gcd(clearing*u,clearing*v)==clearing,'complete clearing gcd')
        r=Q(M)/(Pi*D)
        lower=K/(Pi*(1+K*C/M))
        check(lower<=r<=K/Pi,'exact rounded ratio bounds')
        check(K/Pi-r<=C*Pi/M,'absolute primitive loss envelope')
        out.append(dict(seed=seed,a=a,eta=eta,n=n,E=E,root_triple=J,
                        root_cost=str(C),pair=(i,j),width_ratio=str(K/Pi),
                        primitive_ratio=str(r),lower=str(lower),
                        primitive_gap_bound=str(C*Pi/M),image=(u,v),
                        clearing=str(clearing),effective_precision=E))
    return out
