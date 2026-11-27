"""First interleaving-gap cofactor construction on actual cycle order.

Reconstructs all 18 short necklaces, not only the source's displayed subset.
Uses no imported balanced-class theorem; all tests use actual label order.
"""

from paths import OUTPUT, REPOSITORY, require
import json
from fractions import Fraction as F
from itertools import product
from functools import reduce
from math import gcd
from pathlib import Path

from flint import fmpz_mat
from full_algebra import require
from phase_minors import core,det

OUT = OUTPUT


def binary_data(word):
    a,n,q=1,0,1
    for e in word:
        if e:
            a,n=3*a,3*n+q
        q*=2
    D=q-a
    ns=[]
    x=n
    for e in word:
        require(x%2==e,'unreduced actual parity')
        ns.append(x)
        x=(3*x+D)//2 if e else x//2
    require(x==n,'binary rational closure')
    return D,ns


def orbit(start,mu,c):
    xs=[]
    x=start
    while x not in xs:
        xs.append(x)
        require(len(xs)<1000,'bounded declared control')
        x=(mu*x+c)//2 if x%2 else x//2
    require(x==start,'control closes at its source')
    return xs


def gap_cofactors(xs,mu,c):
    p=len(xs)
    zs=sorted(xs)
    require(len(set(zs))==p,'primitive actual cycle')
    rank={x:i for i,x in enumerate(zs)}
    eps=[x%2 for x in zs]
    pi=[rank[(mu*x+c)//2 if x%2 else x//2] for x in zs]
    groups=[[i for i in range(p) if eps[i]==e] for e in (0,1)]
    require(all(groups),'both parity classes present')
    C=[]
    for e,group in enumerate(groups):
        a=1+(mu-1)*e
        for i,j in zip(group,group[1:]):
            require(pi[i]<pi[j],'native branch preserves order')
            C.append([2*(int(l<pi[j])-int(l<pi[i]))
                      -a*(int(l<j)-int(l<i)) for l in range(p-1)])
    require(len(C)==p-2,'intra-parity gap-row count')
    cof=[]
    for j in range(p-1):
        mm=[[row[l] for l in range(p-1) if l!=j] for row in C]
        cof.append((-1)**j*int(fmpz_mat(mm).det()))
    content=reduce(gcd,cof,0)
    require(content>0,'gap kernel has rank one')
    sign=1 if cof[0]>0 else -1
    h=[sign*z//content for z in cof]
    require(all(z>0 for z in h),'positive primitive gap ray')
    require(all(sum(a*b for a,b in zip(row,h))==0 for row in C),'kernel identity')
    actual=[zs[i+1]-zs[i] for i in range(p-1)]
    t=reduce(gcd,actual,0)
    require(actual==[t*z for z in h],'actual gap content')
    Z=[0]
    for z in h:
        Z.append(Z[-1]+z)
    even,odd=groups[0][0],groups[1][0]
    beta=Z[even]-2*Z[pi[even]]
    alpha=(2-mu)*beta+2*Z[pi[odd]]-mu*Z[odd]
    require(zs==[t*(beta+z) for z in Z],'minimum and all labels from gap ray')
    require(c==t*alpha,'full forcing congruence')
    k=sum(eps)
    D=2**p-mu**k
    require(content*abs(alpha)==abs(D),'full gap-cofactor index, with native sign retained separately')
    require(t==reduce(gcd,zs,0),'primitive scale of source')
    gap_norms=[F(core(z),abs(alpha)) for z in h]
    # This is the normalized unit source only. Ordinary native source gaps
    # remain integers, and their raw two/three norms cannot be subunit.
    require(all(core(z)>=1 for z in actual),'ordinary gap norm floor')
    return {'mu':mu,'c':c,'word':''.join(str(x%2) for x in xs),
            'labels':xs,'sorted_labels':zs,'rank_parities':eps,'successor_ranks':pi,
            'gap_matrix':C,'signed_maximal_cofactors':cof,'cofactor_content':content,
            'primitive_gaps':h,'alpha':alpha,'beta':beta,'scale':t,
            'minimum':min(xs),'maximum':max(xs),'p':p,'k':k,'D':D,
            'rank_parity_switches':sum(a!=b for a,b in zip(eps,eps[1:])),
            'unit_normalized_gap_norms':[str(z) for z in gap_norms],
            'least_unit_normalized_gap_norm':str(min(gap_norms)),
            'strict_gap_certificate':min(gap_norms)<1}


def balanced(word):
    p,k=len(word),sum(word)
    base=tuple((i+1)*k//p-i*k//p for i in range(p))
    return any(word==base[i:]+base[:i] for i in range(p))


def rank_triangles(xs,q):
    """Three consecutive actual ranks; declared temporal lags 0,1,2,3."""
    p=len(xs)
    phases=sorted(range(p),key=lambda i:xs[i])
    out={}
    for degrees in [(1,1),(1,2)]:
        d=sum(degrees)
        nonzero=zero=small=0
        best=None
        for a in range(4):
            for b in range(4):
                if a==b:
                    continue
                for j in range(p-2):
                    rr=phases[j:j+3]
                    raw=det([[1,xs[(r+a)%p]**degrees[0],xs[(r+b)%p]**degrees[1]] for r in rr])
                    if not raw:
                        zero+=1;continue
                    nonzero+=1
                    nn=F(core(raw),core(q)**d)
                    small+=nn<1
                    require(core(raw)>=1,'ordinary offset raw triangle floor')
                    if best is None or nn<best[0]:
                        best=(nn,{'rank_start':j,'actual_phases':rr,'lags':[a,b],
                                  'column_degrees':list(degrees),'degree':d,
                                  'raw_integer_determinant':str(raw),'unit_norm':str(nn),
                                  'unit_norm_approx':float(nn),'literal_clearing':str(q**d)})
        out[str(d)]={'nonzero':nonzero,'zero':zero,'subunit':small,
                     'best':None if best is None else best[1]}
    return out


def large_gap_tests():
    from records import data
    from sources import SOURCES
    cases=[z for z in SOURCES if z[0].endswith('306')]
    edited=json.loads((OUT/'edited_source.json').read_text())
    cases.append(('targeted edit2',edited['word'],3,1))
    out={}
    for name,w,mu,c in cases:
        w,D,S,xs,B=data(w,mu,c)
        q=xs[0].denominator
        seq=[]
        for x,e in zip(xs,w):
            seq.append(x)
            y=(mu*x+c)/2
            for _ in range(e-1):
                seq.append(y);y/=2
        require(len(seq)==sum(w) and len(set(seq))==len(seq),'full actual shortcut source')
        ns=[int(q*z) for z in seq]
        vals=sorted(ns)
        gaps=[b-a for a,b in zip(vals,vals[1:])]
        norms=[F(core(z),q) for z in gaps]
        best=min(range(len(gaps)),key=lambda i:norms[i])
        tr=rank_triangles(ns,q)
        out[name]={'count':len(seq),'subunit':sum(z<1 for z in norms),
                   'minimum_norm':str(norms[best]),'minimum_norm_approx':float(norms[best]),
                   'sorted_gap_index':best,'integer_gap':str(gaps[best]),'q':str(q),
                   'rank_triangles':tr}
        print('large interleaving',name,'gap',float(norms[best]),
              'triangles',[(d,z['subunit'],None if not z['best'] else z['best']['unit_norm_approx']) for d,z in tr.items()],flush=True)
    (OUT/'interleaving_large.json').write_text(json.dumps(out,indent=2))


def main():
    count=separated=0
    controls=[]
    for p in range(1,17):
        for tail in product((0,1),repeat=p-1):
            w=(0,)+tail
            k=sum(w)
            if 2*k<=p or 3**k>=2**p:
                continue
            if w!=min(w[i:]+w[:i] for i in range(p)):
                continue
            if any(p%d==0 and w==w[:d]*(p//d) for d in range(1,p)):
                continue
            D,ns=binary_data(w)
            count+=1
            separated+=2*max(ns)<6*min(ns)+D
            if max(ns)>=4*min(ns) or balanced(w):
                continue
            g=gcd(D,ns[0])
            vals=[n//g for n in ns]
            j=vals.index(min(vals))
            vals=vals[j:]+vals[:j]
            require(orbit(vals[0],3,D//g)==vals,'native complete short control')
            controls.append(gap_cofactors(vals,3,D//g))
    require((count,separated,len(controls))==(2573,10,18),'complete declared necklace scope')
    w=tuple(map(int,'110110110110101101011011010'))
    D,ns=binary_data(w)
    require((D,min(ns),max(ns))==(5077565,528284879,1722977578),'specified native offset control')
    require(orbit(ns[0],3,D)==ns,'every transition of high-minimum control')
    high=gap_cofactors(ns,3,D)
    high['rank_triangles']=rank_triangles(ns,D)
    native=[]
    for mu,c,start in [(3,-1,5),(3,-1,17),(3,1,-5),(3,1,-17),
                        (5,1,13),(5,1,17),(3,5,19),(3,7,5),(3,1,1)]:
        native.append(gap_cofactors(orbit(start,mu,c),mu,c))
    out={'necklaces':count,'separated':separated,'short_interleaved':controls,
         'specified_high_control':high,'native_controls':native}
    (OUT/'interleaving.json').write_text(json.dumps(out,indent=2))
    large_gap_tests()
    print('short controls',len(controls),'strict gap certificates',sum(z['strict_gap_certificate'] for z in controls),flush=True)
    print('high control',high['alpha'],high['beta'],'content',high['cofactor_content'],
          'least normalized gap norm',high['least_unit_normalized_gap_norm'],flush=True)
    print('native alpha,beta',[(z['mu'],z['c'],z['alpha'],z['beta']) for z in native],flush=True)
    print('PASS: every declared interleaving control, primitive gap cofactors and paid index',flush=True)


if __name__=='__main__':
    main()
