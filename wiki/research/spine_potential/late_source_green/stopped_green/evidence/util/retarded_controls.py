"""Fixed-original controls for the mixed-clock certificate construction.
Checks exact integer states, raw flat-boundary prices and native failures.
The raw price is NOT a lower bound for mixed-clock or mixed-ancestor covers.
"""
import json
from fractions import Fraction as F
from pathlib import Path

def check(p,msg):
 if not p:raise ArithmeticError(msg)
def walk(E,H,a=3,b=1):
 x=E;o=0
 for _ in range(H):
  if x&1:o+=1;x=(a*x+b)//2
  else:x//=2
 return x,o
rows=[]
for E,H in ((13,85),(20,85),(27,85),(31,85),(63728127,275),(81809,187),(319804831,308)):
 x,o=walk(E,H);K=E.bit_length()-1;J=x.bit_length()-1
 price4=F(3**o,1<<H)*F(2**(4*J),2**(4*K))
 rows.append({'E':E,'K':K,'H':H,'state':x,'odd':o,'J':J,'single_atom_flat_price_fourth':str(price4)})
 if E==63728127:
  check((x,o,J)==(8885169058,178,33),'retained exact spike')
  check(price4>879**4,'raw boundary cost spike')
for K in (9,12,16,25,64,256):
 E=(1<<(K+1))-1;x,o=walk(E,K)
 check((x,o)==(2*3**K-1,K),'moving all-odd family')
for x,y in ((5,7),(7,10),(10,5)):
 check(walk(x,1,3,-1)[0]==y,'native minus cycle')
check(walk(5,3,3,-1)==(5,2),'minus cycle multiplier 9/8')
check(walk(1,1,3,-1)==(1,1),'minus fixed multiplier 3/2')
# kappa_5(q) is the arithmetic mean of 2^(-q), (5/2)^q;
# their product=(5/4)^q>1, so kappa_5(q)>1 for every q>0.
print(json.dumps(rows))
