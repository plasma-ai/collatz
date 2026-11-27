"""Diagnostic first test of Haar-L2 control for complete Green prefixes.
Fixed K=9 positive horizon law, exact integer states, floating moments.
The analytic finite-atom limit, not these numbers, shows the CS bound diverges.
"""
import json
from collections import defaultdict
from pathlib import Path
q=.25;z=3**q;kap=(1+z)/2**(1+q);kap2=(1+3**(2*q))/2**(1+2*q);K=9
mu=defaultdict(float)
for E in range(1<<K,1<<(K+1)):
 x=E;o=0
 for _ in range(K):
  o+=x&1;x=(3*x+1)//2 if x&1 else x//2
 mu[x]+=z**o/(1+z)**K
rows=[]
for m in (8,16,32,64,128):
 dist=defaultdict(float)
 for y,w in mu.items():dist[y%(1<<m)]+=w
 D=2**m*sum(w*w for w in dist.values())-1
 mean=sum(kap**s for s in range(m))
 second=sum(kap2**min(s,t)*kap**abs(t-s)for s in range(m)for t in range(m))
 var=second-mean**2;cs=mean+(D*var)**.5
 actual=0.
 for y,w in mu.items():
  x=y;term=w
  for _ in range(m):
   actual+=term;odd=x&1;term*=1.5**q if odd else .5**q
   x=(3*x+1)//2 if odd else x//2
 rows.append({'K':K,'m':m,'density_energy':D,'Haar_mean':mean,'Haar_variance':var,'CS_bound':cs,'actual_mu_Green_prefix':actual})
print(json.dumps(rows))
