"""Exact canonical-price first test of the slower negative-seventeen cycle."""
from pathlib import Path
from functools import lru_cache
import json

HERE=Path(__file__).resolve().parent
OUT=HERE.parent/'output'
ASSETS=HERE.parent/'assets'
OUT.mkdir(exist_ok=True)

def need(ok,msg):
    if not ok:raise ArithmeticError(msg)

def val(x):
    need(x!=0,'finite valuation')
    r=0
    while x%3==0:x//=3;r+=1
    return r

def cycle(c):
    x=c;w=''
    while not w or x!=c:
        w+='O' if x%2 else 'E'
        x=(3*x-1)//2 if x%2 else x//2
        need(len(w)<=11,'reference cycle')
    need(len(w)==11 and w.count('O')==7,'cycle type')
    return w

@lru_cache(None)
def norm(E,b,c):
    r0=val(c-1)
    if b!=r0:return min(b,r0)
    # Exact increasing moduli, no failure-to-find valuation is treated as zero.
    for cap in (8,32,128,512):
        mod=3**cap
        rem=(pow(2,E,mod)*3**b-(c-1))%mod
        if rem:return val(rem)
    raise ArithmeticError('valuation beyond the explicit test ceiling')

centers=(17,25,37,55,41,61,91)
tests=0
for c in centers:
    w=cycle(c)
    for B in range(7,85):
        k,b=divmod(B,7);E=11*k
        m=2**E*3**b-c;r=norm(E,b,c)
        need(val(m+1)==r,'canonical normalizer')
        Q=(m+1)*2**r//3**r;x=Q-1
        for letter in 'O'*r+w*k:
            need(x%2==(letter=='O'),'native full donor entrance')
            x=(3*x+1)//2 if letter=='O' else x//2
        need(x==3**B-c and Q>0 and Q%2==0 and Q%3,'exact terminal and canonical price')
        tests+=1

tails=json.loads((ASSETS/'source_cases.json').read_text())['rows']
sources=[('j0',0),('j1',1)]+[(f'tail256_K{K}',next(r['j'] for r in tails if r['terminal_horizon']==256 and r['K']==K)) for K in (6,64)]
rows=[]
for tag,j in sources:
    N=181549864782+188286357654*j;A=2*N//3+2
    rejected=0;maxr=0;least_margin=None
    for d in range(-1024,1025):
        B=A+d;k,b=divmod(B,7);E=11*k
        for c in centers:
            r=norm(E,b,c)
            need(E>(c-1).bit_length()+2,'positive lower-bound numerator')
            margin=E-1-r-N
            need(margin>=0,'candidate requires further exact price work')
            # Q>2^(E-1+r)/3^r >=2^(E-1-r)>=2^N>R.
            rejected+=1;maxr=max(maxr,r)
            least_margin=margin if least_margin is None else min(least_margin,margin)
    rows.append(dict(source=tag,j=j,templates=rejected,max_normalizer=maxr,least_exponent_margin=least_margin))
out={'literal_entrance_tests':tests,'rows':rows,
     'scope':'all seven odd phases and offsets -1024..1024 at four fixed originals are unaffordable; no all-source valuation theorem'}
(OUT/(Path(__file__).stem+'.json')).write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'literal_entrance_tests':tests,'rows':[{k:v for k,v in r.items() if k not in ('j','least_exponent_margin')} for r in rows], 'scope':out['scope']},indent=2))
