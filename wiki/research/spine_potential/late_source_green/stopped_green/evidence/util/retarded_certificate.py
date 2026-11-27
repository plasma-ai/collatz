"""Exact author check of two mixed-clock Green boundary certificates.
The floating LP selects coefficients only; the rational witness is separate.
This program reads that witness, reconstructs all fixed source/reference bands, encloses each quarter-power
by integer fourth roots, and checks the full finite boundary and prefix cost.
It certifies only K=9,H=85 and K=12,H=90, not a uniform supplier.
"""
import json
from collections import Counter,defaultdict
from fractions import Fraction as F
from functools import lru_cache
from math import isqrt
from pathlib import Path
D=Path(__file__).resolve().parents[1]/'assets';S=1<<100;DEN=10**6;GAMMA=F(400)
def check(p,msg):
 if not p:raise ArithmeticError(msg)
def step(x):return (3*x+1)//2 if x&1 else x//2
@lru_cache(None)
def roots(o,t):
 n=3**o;d=1<<t;r=isqrt(isqrt(n*S**4//d))
 check(r**4*d<=n*S**4<(r+1)**4*d,'enclosure')
 return r,r+1

def law(J,c,upper):
 xs=list(range(1<<J,1<<(J+1)));os=[0]*len(xs);pref=0
 for t in range(c):
  counts=Counter(os)
  pref+=sum(num*roots(o,t)[int(upper)]for o,num in counts.items())
  for i,x in enumerate(xs):os[i]+=x&1;xs[i]=step(x)
 boundary=defaultdict(int)
 for x,o in zip(xs,os):boundary[x]+=roots(o,c)[int(upper)]
 den=S*(1<<J)
 return {x:F(w,den)for x,w in boundary.items()},F(pref,den),xs

results=[]
for rec in json.loads((D/'retarded_witnesses.json').read_text()):
 K,H=rec['K'],rec['H']
 check(rec['Gamma']==400,'Gamma')
 coeffs=[(r['J'],r['c'],F(r['numerator'],r['denominator']))for r in rec['coefficients']]
 check(all(a>=0 and 0<=c<H for J,c,a in coeffs),'retarded clock and positive price')
 mu,pre,originals=law(K,H,True)
 cover=defaultdict(F);cost=pre
 refprefix=[]
 for J,c,a in coeffs:
  nu,pref,_=law(J,c,False)
  check(pref+F(c,S)<=GAMMA,'reference finite prefix upper bound must fit proposed Gamma')
  cost+=a*(GAMMA-pref)
  refprefix.append({'J':J,'c':c,'a':str(a),'prefix_lower':str(pref)})
  for x,w in nu.items():cover[x]+=a*w
 check(pre<=GAMMA,'whole original prefix')
 check(cost<=GAMMA,'full future price minus computed comparison prefixes')
 for x,w in mu.items():check(w<=cover[x],f'unpaid boundary state {x}')
 check(any(x>=1<<K for x in originals),'test occurs before all-original descent')
 result={'K':K,'H':H,'Gamma':str(GAMMA),'coefficients':refprefix,'prefix_upper':str(pre),'cost_upper':str(cost),'prefix_upper_diagnostic':float(pre),'cost_upper_diagnostic':float(cost),'coefficient_sum':str(sum(a for J,c,a in coeffs)),'min_boundary_cover_ratio':float(min(cover[x]/w for x,w in mu.items())),'original_boundary_states':len(mu),'originals_at_or_above_birth_band':sum(x>=1<<K for x in originals),'outside_cycle':sum(x>2 for x in originals),'max_state':max(originals)}
 results.append(result)
 print(json.dumps({k:v for k,v in result.items() if k not in ('coefficients','prefix_upper','cost_upper')}),flush=True)
print(json.dumps(results))
