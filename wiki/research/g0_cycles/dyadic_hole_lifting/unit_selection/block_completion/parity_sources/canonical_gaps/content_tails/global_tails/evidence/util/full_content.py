"""Test full affine content against leading content, with canonical controls."""
import json
import random
from pathlib import Path
import gmpy2 as g
from gmpy2 import mpz
from window_probe import ASSETS, ROOT, OUTPUT, build, triangle, val, need

RECIPES=ROOT/'wiki/research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/content_tails/evidence/assets/recipes.json'


def content(w,D,n,hs,A,v,cut):
    K=len(w)
    cc={t if t>=cut else t+K:c for t,c in v}
    labs=sorted(cc)
    f,l=labs[0],labs[-1]
    accum=lambda t:A[t%K]+(t//K)*A[-1]
    S=accum(l)-accum(f)
    R=sum((c*(mpz(1)<<(accum(l)-accum(t)))*mpz(3)**(t-f) for t,c in cc.items()),mpz(0))
    z=sum((c*n[t%K] for t,c in cc.items()),mpz(0))
    rr=mpz(3)**(l-f)*z-R*n[l%K]
    ll=(mpz(1)<<S)*z-R*n[f%K]
    need(rr%D==ll%D==0,'integer affine constants')
    C2,C3=rr//D,ll//D
    def vv(a,p):
        return val(a,p) if a else 10**9
    lead=[vv(R,2),vv(R,3)]
    full=[min(lead[0],vv(C2,2)),min(lead[1],vv(C3,3))]
    B=max(abs(c) for t,c in v)
    width=max(hs[t] for t,c in v)-min(hs[t] for t,c in v)
    b=max(1,(B-1).bit_length())
    return dict(vector=v,cut=cut,width=width,b=b,leading=lead,full=full,
                branch=[vv(z,2),vv(z,3)],formal_constant=not R)


def run(seed,recipes):
    K=15601
    w=json.loads((ASSETS/f'word_{K}_{seed}.json').read_text())
    D,n,h=build(w)
    A=[0]
    for a in w:
        A.append(A[-1]+a)
    vv=set()
    for recipe in recipes:
        if recipe['K']==K and recipe['input']==seed:
            for row in recipe['recipes']:
                for name in ('first','second'):
                    vv.add(tuple(map(tuple,row[name])))
    rng=random.Random(247001+seed)
    for _ in range(300):
        labs=rng.sample(range(K),3)
        v,_=triangle(n,h,labs)
        vv.add(v)
    # Equal successive height gaps make top coefficients large powers of two.
    bins={}
    for t,hh in enumerate(h):
        bins.setdefault(hh,[]).append(t)
    for d in (1,2,4,8,16,32,64,128,256):
        for base in (min(h),min(h)+20,min(h)+100):
            if all(base+j*d in bins for j in range(3)):
                for _ in range(12):
                    labs=[rng.choice(bins[base+j*d]) for j in range(3)]
                    v,_=triangle(n,h,labs)
                    vv.add(v)
    records=[]
    for v in sorted(vv):
        for cut,_ in v:
            row=content(w,D,n,h,A,v,cut)
            if not row['formal_constant'] and row['leading'][0]>row['width']+73:
                labs=sorted((t if t>=cut else t+K,c) for t,c in v)
                need(len(labs)==3,'binary exceptional support')
                (f,cf),(j,cj),(l,cl)=labs
                cum=lambda t:A[t%K]+(t//K)*A[-1]
                H=cj*(mpz(1)<<(cum(l)-cum(j)))+cl*mpz(3)**(l-j)
                z=sum((c*n[t] for t,c in v),mpz(0))
                need(H==0 and abs(cf)==1 and z==cf*(n[f%K]+D),'binary bound shifted-state exception')
                row['shift_exception']=True
            records.append(row)
    def largest(key):
        return max(records,key=key)
    res=dict(input=seed,forms=len(vv),cuts=len(records),formal_constants=sum(r['formal_constant'] for r in records),
             max_full2=largest(lambda r:r['full'][0]),max_full3=largest(lambda r:r['full'][1]),
             max_full2_minus_b=largest(lambda r:r['full'][0]-r['b']),
             max_full3_minus_logb=largest(lambda r:r['full'][1]-max(1,r['b'].bit_length())),
             max_leading2=largest(lambda r:r['leading'][0]),
             binary_bound_checked=True,binary_shift_exceptions=sum(r.get('shift_exception',False) for r in records),
             full2_gt_b4=sum(r['full'][0]>r['b']+4 for r in records),
             full3_gt_logb10=sum(r['full'][1]>4*max(1,r['b'].bit_length())+10 for r in records))
    return res


def controls():
    original=json.loads((ASSETS/'word_15601_1.json').read_text())
    rows=[]
    for m in (8,16,32,64):
        w=[1,1,1,3]*(m+1)+original[4*(m+1):]
        D,n,h=build(w)
        A=[0]
        for a in w:
            A.append(A[-1]+a)
        row=content(w,D,n,h,A,((0,17),(4*m,-81),(4*m+4,64)),0)
        need(row['leading'][0]>=6*(m+1) and row['full'][0]>=6*(m+1),'noncanonical large full content control')
        rows.append(row)
    return rows


def canonical_linear_control():
    original=json.loads((ASSETS/'word_15601_1.json').read_text())
    K,E=len(original),sum(original)
    mc=(K-1)//2-(E-(E%6 or 6))//6
    w=[1,1,1,3]*mc+original[4*mc:]
    D,n,h=build(w)
    A=[0]
    for a in w:
        A.append(A[-1]+a)
    out=[]
    for threshold in (32,128,256):
        m=next(m for m in range(1,mc//2) if h[4*m]-h[0]>=threshold and h[8*m]-h[4*m]==h[4*m]-h[0])
        d=h[4*m]-h[0]
        v,_=triangle(n,h,[0,4*m,8*m])
        row=content(w,D,n,h,A,v,0)
        need(row['leading'][0]==row['full'][0]==d,'canonical full binary content grows linearly')
        need(row['b']==d+1 and row['width']==2*d,'canonical equal-height-gap recipe')
        row.update(m=m,height_gap=d,construction='all climb blocks 1113; input-1 descent and closing')
        out.append(row)
    return out


if __name__=='__main__':
    recipes=json.loads(RECIPES.read_text())
    out=dict(canonical=[],controls=[])
    for seed in (1,5,29):
        rr=run(seed,recipes)
        out['canonical'].append(rr)
        print(json.dumps(rr),flush=True)
        (OUTPUT/'full_content.json').write_text(json.dumps(out,indent=1))
    out['controls']=controls()
    out['canonical_linear_controls']=canonical_linear_control()
    (OUTPUT/'full_content.json').write_text(json.dumps(out,indent=1))
    print(json.dumps(dict(controls=out['controls'])),flush=True)
