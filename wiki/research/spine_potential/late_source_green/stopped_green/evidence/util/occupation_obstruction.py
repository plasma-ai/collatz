"""Exact K=9 obstruction to cumulative-occupation domination for every block.
q=1/4; all source and comparison atoms retained; arithmetic is integer/rational.
It replays the full finite comparison support until 1; no tail can revisit Y>2.
Output is diagnostic. Failed obligations raise also under python -O.
"""
import json
from collections import Counter, defaultdict
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
K=9;Y=2*3**K-1;S=1<<100

def check(p,msg):
 if not p:raise ArithmeticError(msg)
def step(x):return (3*x+1)//2 if x&1 else x//2
def root(n,d=1):
 r=isqrt(isqrt(n*S**4//d))
 check(r**4*d<=n*S**4<(r+1)**4*d,'root enclosure')
 return F(r,S),F(r+1,S)

bands=defaultdict(Counter)
for E in range(1<<K,1<<(K+1)):
 x=E;o=0
 for _ in range(K):o+=x&1;x=step(x)
 bands[x.bit_length()-1][o]+=1
hits=Counter();maxhit=0;maxcycle=0;maxarg=0
for j in bands:
 for E in range(1<<j,1<<(j+1)):
  x=E;t=0;h=0
  while x!=1:
   if x==Y:hits[j,h,t]+=1;maxhit=max(maxhit,t)
   h+=x&1;x=step(x);t+=1
   check(t<1000,'incomplete comparator tail')
  if t>maxcycle:maxcycle=t;maxarg=E
Dupper=F(0)
for (j,h,t),number in hits.items():
 for o,count in bands[j].items():
  _,hi=root(3**(h+o),1<<t)
  Dupper+=F(number*count,1<<j)*hi
zl,zh=root(3);tl,th=root(2)
lower=zl**K/Dupper
Aupper=F(9,10)*(2*th/(1+zl))**K
check(lower>F(17,5),'all-block ratio > 3.4')
check(Aupper<F(23,20),'allowed A < 1.15')
out={'K':K,'Y':Y,'ratio_lower':float(lower),'allowed_A_upper':float(Aupper),'max_comparator_hit_of_Y':maxhit,'max_comparator_cycle_time':maxcycle,'arg_cycle':maxarg,'support_size':sum(1<<j for j in bands),'hits':[{'band':j,'odd':h,'age':t,'count':n}for (j,h,t),n in sorted(hits.items())],'band_odd_histograms':{j:dict(v)for j,v in bands.items()}}
print(json.dumps({k:v for k,v in out.items() if k not in ('hits','band_odd_histograms')}))
