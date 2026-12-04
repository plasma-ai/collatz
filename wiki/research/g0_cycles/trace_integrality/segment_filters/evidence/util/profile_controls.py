"""First tests and scope controls for the balance and signed-profile proposals."""
from balance_limits import F, Y, need, rho, states, period, polynomial, prefixes, mechanical, HERE
from math import gcd,lcm,log2,log
from itertools import product
import json
import sympy as sp

def profile_control(name,e,b,m,radius):
    K,A=len(e),sum(e);D=2**A-m**K
    xs=states(e,b,m);M=max(map(abs,xs))
    expected=dict(minus5=[5,7],minus17=[17,25,37,55,41,61,91],
                  negative5=[-5,-7],negative17=[-17,-25,-37,-55,-41,-61,-91],
                  five13=[13,33,83],five17=[17,43,27])
    need(xs==expected[name],'named actual integer control')
    need(all(x.denominator==1 and x.numerator%2 for x in xs),'ordinary source integers')
    need(all(m*xs[i]+b==2**e[i]*xs[(i+1)%K] for i in range(K)),'all control source rows')
    G=sp.Poly(Y**K-2**A,Y,domain=sp.QQ)
    common=sp.gcd(polynomial(e),G)
    need(common.degree()==0,'regular control source')
    inv=sp.invert(polynomial(e),G)
    nvalid=0;admitted=0;hits=[];safe_hits=0
    for h0 in product(range(-radius,radius+1),repeat=K-1):
        h=[0,*h0]
        v=[e[i]+h[(i+1)%K]-h[i] for i in range(K)]
        if min(v)<1:continue
        nvalid+=1
        ys=states(v,b,m)
        if not all(y.denominator==1 for y in ys):continue
        admitted+=1
        need(all(y!=0 and y.numerator%2 for y in ys),'odd target')
        need(all(m*ys[i]+b==2**v[i]*ys[(i+1)%K] for i in range(K)),'literal target')
        if period(v)<=1 or (period(v),max(map(abs,ys)))>=(period(e),M):continue
        Q=sp.rem(polynomial(v)*inv,G)
        cs=[F(Q.nth(i)) for i in range(K)]
        safe=gcd(lcm(*(c.denominator for c in cs)),abs(D))==1
        safe_hits+=safe
        hits.append(dict(word=v,states=list(map(str,ys)),rank=[period(v),str(max(map(abs,ys)))],
                         multiplier_coefficient_denominators=list(sorted({c.denominator for c in cs})),
                         full_D_unit_multiplier=safe))
    return dict(name=name,source=e,b=b,m=m,D=D,radius=radius,valid=nvalid,admitted=admitted,
                strict_hits=hits,full_D_unit_strict_hits=safe_hits)

def small_balance_counterexample():
    K,A=306,485
    S=[i*A//K for i in range(K+1)]
    eligible=[i for i in range(1,K) if 20*(i*A%K)>19*K]
    bumped=eligible[::2]
    for i in bumped:S[i]+=1
    e=[S[i+1]-S[i] for i in range(K)]
    xs=states(e)
    need(set(e) == {1, 2}, 'positive binary balance word')
    need(all(3*xs[i]+1 == 2**e[i]*xs[(i+1)%K] for i in range(K)),
         'every rational balance source row including closure')
    lo,hi=min(xs),max(xs)
    need(lo>3 and period(e)==K,'positive primitive rational source above three')
    distance=min(sum(a!=b for a,b in zip(e,v)) for v in mechanical(K,A))
    need(distance>2,'farther than a single swap from every mechanical word')
    # ln 2 > 2/3, so these exact rational inequalities prove B < 11/10.
    need((hi/lo)**100 < 2**109,'logarithmic spread less than 109/100')
    need(100*K < 2*lo,'correction K/(3*m*ln2) less than 1/100')
    return dict(K=K,A=A,word=e,bumped_prefixes=bumped,minimum=str(lo),maximum=str(hi),
                closest_mechanical_hamming=distance,
                B_diagnostic=log2(float(hi/lo))+K/(3*float(lo)*log(2)),
                certified_B_upper='11/10',ordinary_integrality=all(x.denominator==1 for x in xs),
                closest_mechanical_comparison='all 306 intercepts at the same length and sum')

def main():
    specs=[('minus5',[1,2],-1,3,2),('minus17',[1,1,1,2,1,1,4],-1,3,1),
           ('negative5',[1,2],1,3,2),('negative17',[1,1,1,2,1,1,4],1,3,1),
           ('five13',[1,1,5],1,5,2),('five17',[1,3,3],1,5,2)]
    out=dict(controls=[profile_control(*s) for s in specs],
             small_balance=small_balance_counterexample())
    need(not any(r['strict_hits'] for r in out['controls'][:4]),'minus and mirror fixed-density controls do not descend')
    need(any(r['rank']==[3,'43'] for r in out['controls'][4]['strict_hits']),'recover 83 to 43')
    need(not out['controls'][5]['strict_hits'],'least period-three five control has no same-period descent')
    (HERE/'profile_controls.json').write_text(json.dumps(out,indent=2)+'\n')
    for r in out['controls']:
        print(r,flush=True)
    print('balance counterexample', {k:v for k,v in out['small_balance'].items() if k not in ('minimum','maximum','word')},flush=True)

if __name__=='__main__':main()
