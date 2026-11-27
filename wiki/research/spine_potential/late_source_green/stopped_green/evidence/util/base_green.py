"""Finite Green base from the held Base(8) moment bound and exact cycle entry.
All 511 original positive sources are replayed. L11960's u_t(K)<=9/8 is
an explicit author premise, not re-proved by this small check.
"""
import json
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
S=1<<100

def check(p,msg):
 if not p:raise ArithmeticError(msg)
def root(n,d=1):
 r=isqrt(isqrt(n*S**4//d));check(r**4*d<=n*S**4<(r+1)**4*d,'root enclosure')
 return F(r,S),F(r+1,S)
zl,zh=root(3);tl,th=root(2);rl,rh=root(3,4)
check((1+zh)/(2*tl)<F(39,40),'free contraction')
check(rh<F(15,16),'cycle contraction')
rows=[]
for K in range(9):
 h=0;arg=1<<K
 for E in range(1<<K,1<<(K+1)):
  x=E;t=0
  while x!=1:
   x=(3*x+1)//2 if x&1 else x//2;t+=1
   check(t<1000,'unpaid source')
  if t>h:h=t;arg=E
 bound=F(9*h,8)+36
 check(bound<=F(1107,8),'base Green price')
 rows.append({'K':K,'hit':h,'arg':arg,'green_upper':str(bound)})
# Genuine positive laws delta_1 and delta_2: partial sums compare at A=6/5,
# but each odd-age multiplier row has ratio 3^(1/4)>6/5.
al,ah=root(1,2);bl,bh=root(3,2)
check(5*(1+bh)<6*(1+al),'partial-sum comparison')
check(zl>F(6,5),'individual-row failure')
print(json.dumps(rows))
print('Exact base and genuine positive partial-sum/row separation checked.')
