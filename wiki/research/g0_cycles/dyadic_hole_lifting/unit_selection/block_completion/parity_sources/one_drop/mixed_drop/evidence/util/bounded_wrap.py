"""Mixed-source bounded wrap forms and polynomial closing-entropy first tests.

Retains the original combined primitive division and the complete constant.
This is a finite test, not a uniform bounded-family tail assertion.
"""
from collections import Counter
from itertools import combinations
from pathlib import Path
from math import gcd
import json
import sys

from closing_entropy import (
    mixed_word, literal, g, require, add, mul, divide, gcdpoly, evalpoly,
)
from source import canonical, strip
from forms import bounded


def polynomial_entropy():
    rows=[]
    for B in (5,20,100):
        ell=0
        while 3**(ell+1)<=B:
            ell+=1
        for degree in (1,2,3):
            n=degree*(1+ell)+1
            mod=3**n
            # Deliberately choose roots inside the count interval.
            targets=list(range(degree))
            p=[1]
            for t in targets:
                p=mul(p,[-pow(4,t),1])
            hits=[t for t in range(B+1) if int(evalpoly(p,pow(4,t,mod)))%mod==0]
            require(len(hits)<=degree,'polynomial count interval has at most degree high roots')
            require(set(targets)<=set(hits),'nonempty polynomial resonances retained')
            rows.append(dict(B=B,degree=degree,n=n,hits=hits))
    return rows


def wrap(seed,radius=6):
    w,tau=mixed_word(seed)
    src=literal(w)
    K,k=src['K'],w[-1]
    Q=g.mpz(1)<<k
    base=list(range(K-radius,K))+list(range(radius))
    anchors={s for t in base for s in src['byh'][src['h'][t]]}
    all_labs=set(base)|anchors
    before=sorted(t for t in all_labs if t>K//2)
    after=sorted(t for t in all_labs if t<=K//2)
    require(before and after,'crossing support present')
    H=max(src['h'][t] for t in all_labs)
    P,C=g.mpq(1),g.mpq(0)
    maps,weights={},{}
    for t in range(before[0],K):
        maps[t]=([0,P],[0,C])  # Q times the full affine state map
        weights[t]=[g.mpq(2)**(H-src['h'][t])]
        if t<K-1:
            P=3*P/(1<<w[t]); C=(3*C+1)/(1<<w[t])
    pp,bb,aa=3*P,3*C+1,g.mpq(0)
    for t in range(after[-1]+1):
        maps[t]=([pp],[bb,aa])
        weights[t]=[0,g.mpq(2)**(H-src['h'][t]-k)]
        pp=3*pp/(1<<w[t]); bb=3*bb/(1<<w[t]); aa=(3*aa+1)/(1<<w[t])
    stats=Counter()
    X=g.mpq(src['n'][before[0]],src['D'])
    for i in all_labs:
        require(evalpoly(maps[i][0],Q)*X+evalpoly(maps[i][1],Q)==Q*g.mpq(src['n'][i],src['D']),f'whole state map {i}')
    roots=[]
    aliases=[]
    pq=[(p,q) for p in (-3,-2,-1,1,2,3) for q in (1,2,3) if gcd(p,q)==1]
    for labs in combinations(base,3):
        if all(t>K//2 for t in labs) or all(t<=K//2 for t in labs):
            continue
        ls=[weights[t] for t in labs]
        cc=[add(ls[(i+1)%3],[-a for a in ls[(i+2)%3]]) for i in range(3)]
        vals=[int(evalpoly(c,Q)) for c in cc]
        gg=g.mpz(0)
        for z in vals:
            gg=g.gcd(gg,z)
        require(gg>0,'no all-equal crossing triangle in short sample')
        tri={t:z//gg for t,z in zip(labs,vals)}
        raw_content=[]
        for c in cc:
            if c:
                raw_content=gcdpoly(raw_content,c)
        reduced=[]
        for c in cc:
            divided,rem=divide(c,raw_content)
            require(not rem,'original triangle formal content')
            reduced.append(divided)
        active=next(i for i,c in enumerate(reduced) if c)
        scale=g.mpq(tri[labs[active]],evalpoly(reduced[active],Q))
        pol={t:[scale*a for a in c] for t,c in zip(labs,reduced)}
        canon=canonical(src,labs)
        require(all(canon[t]==tri[t] for t in labs) or all(canon[t]==-tri[t] for t in labs),'orientation only')
        for t in labs:
            for s in src['byh'][src['h'][t]]:
                if s==t:
                    continue
                for p,q in pq:
                    vec,h=bounded(tri,(s,t),p,q)
                    if not h:
                        continue
                    coeff={i:[q*a for a in pol.get(i,[])] for i in set(labs)|{s}}
                    coeff[s]=add(coeff[s],[p])
                    coeff[t]=add(coeff[t],[-p])
                    coeff={i:[g.mpq(a)/h for a in c] for i,c in coeff.items()}
                    R,C=[],[]
                    for i,c in coeff.items():
                        require(evalpoly(c,Q)==vec[i],'actual combined primitive coefficients')
                        R=add(R,mul(c,maps[i][0])); C=add(C,mul(c,maps[i][1]))
                    z=sum(a*src['n'][i] for i,a in vec.items())
                    X=g.mpq(src['n'][before[0]],src['D'])
                    require(evalpoly(R,Q)*X+evalpoly(C,Q)==Q*g.mpq(z,src['D']),f'whole bounded affine identity {labs} {s,t,p,q,h}')
                    stats['forms']+=1
                    stats['inactive_anchor']+=tri[t]==0
                    if len(set(src['h'][i] for i in labs))==3:
                        require(h<=abs(p),'actual combined divisor bound')
                    content=[]
                    for c in coeff.values():
                        if c:
                            content=gcdpoly(content,c)
                    if not content:
                        stats['zero_vector']+=1
                        continue
                    R,rem=divide(R,content); require(not rem,'R coefficient-content removal')
                    C,rem=divide(C,content); require(not rem,'C coefficient-content removal')
                    if not R and not C:
                        stats['formal_zero']+=1
                        continue
                    joint=gcdpoly(R,C)
                    while joint and joint[0]==0:
                        joint=joint[1:]
                    stats['common_degree_'+str(len(joint)-1)]+=1
                    if len(joint)>1 and len(roots)<12:
                        roots.append(dict(labels=list(labs),pair=[s,t],p=p,q=q,primitive_divisor=h,
                                          heights=[src['h'][i] for i in sorted(vec)],
                                          gcd=[str(a) for a in joint],R=[str(a) for a in R],C=[str(a) for a in C]))
                    if z and strip(z)<src['D']:
                        stats['strict']+=1
                        if len(aliases)<6:
                            aliases.append(dict(labels=list(labs),pair=[s,t],p=p,q=q))
    return dict(seed=seed,stats=dict(stats),roots=roots,strict_examples=aliases,
                before=before,after=after)


def brief_previous():
    path=Path(__file__).resolve().parents[1]/'output'/'mixed_forms.json'
    data=json.loads(path.read_text())
    result={key:data[key] for key in ('transport',)}
    result['ordinary']=[]
    for row in data['ordinary']:
        item={k:v for k,v in row.items() if k!='smallest'}
        item['smallest']={k:{a:b for a,b in v.items() if a!='ratio'} for k,v in row['smallest'].items()}
        result['ordinary'].append(item)
    return result


def main():
    out=dict(polynomial_entropy=polynomial_entropy(),previous=brief_previous(),wrap=[])
    for seed in (10,27,2473):
        row=wrap(seed)
        out['wrap'].append(row)
        print(json.dumps(row),flush=True)
    Path(sys.argv[1]).write_text(json.dumps(out,indent=2))
    print(json.dumps(out['previous']),flush=True)
    print('all passed',flush=True)


if __name__=='__main__':
    main()
