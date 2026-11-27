"""Complete (K,A)=(15,24) same-count p-cancellation and lift-level census.
The 817190 compositions are generated directly, not read from cached data.
Also checks the parametric formal triple family and its first admissibility test.
"""
from fractions import Fraction as F
from pathlib import Path
from math import comb, gcd
from itertools import product
import json
from span_search import ck, cd, phases, canon
from span_repairs import nonformal

HERE=Path(__file__).resolve().parents[1] / "output"
HERE.mkdir(parents=True, exist_ok=True)


def main():
    source=(1,)*12+(2,3,7)
    K,A,p=15,24,186793
    C,D=cd(source)
    maximum=max(phases(source))
    count=0
    rows=[]

    def visit(prefix,a,c):
        nonlocal count
        k=len(prefix)
        if k==K-1:
            w=prefix+(A-a,)
            c=3*c+2**a
            count+=1
            if c%p:
                return
            ck(cd(w)==(c,D),'independent carry formula')
            hs=[0]
            for x,y in zip(source,w):
                hs.append(hs[-1]+y-x)
            ck(hs[-1]==0,'height seam')
            starts=[i for i in range(K) if hs[i]!=hs[(i-1)%K]]
            pure=[]
            for i in starts:
                j=(i+1)%K
                block=[source[i]]
                while j!=i and hs[j]==hs[i]:
                    block.append(source[j])
                    j=(j+1)%K
                if set(block)=={1}:
                    pure.append(dict(start=i,height=hs[i],length=len(block)))
            xs=phases(w)
            primitive=next(n for n in range(1,K+1) if K%n==0 and w==w[:n]*(K//n))
            s=0
            defect=F(0)
            for j,e in enumerate(source):
                defect+=3**(K-1-j)*2**s*(F(2)**hs[j]-1)
                s+=e
            ck(c==C+defect,'source phase lift constructs full target return')
            rows.append(dict(word=w,heights=hs[:-1],levels=len(set(hs[:-1])),
                             primitive_period=primitive,conductor=D//gcd(D,c),
                             maximum=str(max(xs)),lower=max(xs)<maximum,
                             C=c,defect=str(defect),phases=[str(x) for x in xs],
                             pure_one_plateaus=pure))
            return
        for e in range(1,A-a-(K-k-1)+1):
            visit(prefix+(e,),a+e,3*c+2**a)

    visit((),0,0)
    ck(count==comb(A-1,K-1),'complete positive composition count')
    ck(len(rows)==50,'complete cancellation count')
    ck(sum(t['primitive_period']==5 for t in rows)==35,'period-five count')
    ck(sum(t['primitive_period']==15 for t in rows)==15,'primitive-period-fifteen count')
    ck(all(t['conductor']==13 and t['lower'] for t in rows),'full conductor and rank scope')
    ck(min(t['levels'] for t in rows)==4,'minimum number of lift levels')
    ck(all(len({r['height'] for r in t['pure_one_plateaus']})>=2 for t in rows),
       'every cancelling target defeats every odd-boundary formal span tiling')
    witness=next(t for t in rows if t['word']==(1,1,1,1,4)*3)
    xs=phases(source)
    coeff={0:7*2**24,5:-7*3**10*2**5,10:-56*3**5*2**10,
           13:32*3**2*2**14,14:24*3*2**17}
    y0=xs[0]+sum((c*xs[j] for j,c in coeff.items()),F())/D
    ck(y0==F(211,13),'five actual source-phase reconstruction')
    ck(F(witness['defect'])==sum((c*xs[j] for j,c in coeff.items()),F()),
       'breakpoint expression equals full affine return defect')
    word_obstruction=dict(source=(1,2,2),source_max=str(max(phases((1,2,2)))),
                          alternate=(1,1,3),alternate_max=str(max(phases((1,1,3)))))
    ck(max(phases((1,2,2)))<max(phases((1,1,3))),'complete (3,5) lower-target obstruction')
    family=[]
    for b in range(1,13):
        if b==2:
            continue
        blocks=((2,),(b,),(2,b))
        alpha=F(2**(b+3)-25,8*(2**b-4))
        mu=F(-7,8*(2**b-4))
        ds=(0,-3,-1)
        for B,d in zip(blocks,ds):
            c,det=cd(B)
            ck(F(2)**d*c==alpha*c+mu*det,'parametric triple identity')
        cyclic_tests=0
        valid=0
        in_band=0
        for n in range(3,7):
            for seq in product(range(3),repeat=n):
                if set(seq)!={0,1,2}:
                    continue
                cyclic_tests+=1
                w=sum((blocks[j] for j in seq),())
                hs=[ds[j] for j in seq for _ in blocks[j]]
                v=tuple(w[j]+hs[(j+1)%len(w)]-hs[j] for j in range(len(w)))
                if min(v)>=1:
                    valid+=1
                    in_band+=3**len(w)<2**sum(w)<4**len(w)
        family.append(dict(b=b,alpha=str(alpha),mu=str(mu),tested=cyclic_tests,
                           valid=valid,valid_nontrivial_band=in_band))
    nf=nonformal('retained_complete_single_exponent_types',
                 ((1,),)*12+((2,),(3,),(7,)),R=9)
    ck(nf['targets']==164 and not any(t['p_cancel'] for t in nf['outputs']),
       'complete single-exponent-type failure')
    ck(all(t['valid_nontrivial_band']==0 for t in family),'parametric family first test')
    # Four-type native kernel calculation: full D=1967, native M=7.
    P=(288,192,256,27)
    d=(-1,1,5,29)
    ck(sum(P)==763 and sum(x*y for x,y in zip(P,d))==1967,'actual block totals')
    n3=(2,-3,1,0)
    n4=(14,-15,0,1)
    ck(all((P[j]-4*n3[j]-6*n4[j])%7==0 for j in range(4)), 'native kernel basis')
    ck((-2*4-15*6)%7==0,'nonformal native admission')
    residue=dict(word=(5,1,2,3),D=1967,b=281,native_modulus=7,P=P,
                 basis=(n3,n4),coordinates=(4,6),ratio=5,
                 delta=(0,1,1,0),gamma=(-2,-15),target=(5,2,2,2),
                 full_D_source_zero=False)
    out=dict(K=K,A=A,D=D,p=p,source=source,source_C=C,source_max=str(maximum),
             complete_compositions=count,cancellation_targets=rows,
             min_levels=min(r['levels'] for r in rows),family=family,
             complete_four_single_types=nf,source_phase_coefficients=coeff,
             word_obstruction=word_obstruction,native_residue=residue)
    (HERE/'support_census.json').write_text(json.dumps(out,indent=2))
    print('complete',count,'p-cancel',len(rows),'minimum levels',out['min_levels'],flush=True)
    print('periods',sorted({r['primitive_period'] for r in rows}),
          'conductors',sorted({r['conductor'] for r in rows}),flush=True)
    for r in rows:
        if r['levels']==out['min_levels']:
            print('minimal',r['word'],r['heights'],r['maximum'],flush=True)
    print('four-single-types',nf['targets'],'p-cancel',sum(r['p_cancel'] for r in nf['outputs']))
    print('triple family',family)


if __name__=='__main__':
    main()
