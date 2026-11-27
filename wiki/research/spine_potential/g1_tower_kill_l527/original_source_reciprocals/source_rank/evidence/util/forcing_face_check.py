"""Formal Q face after the exceptional first two original-head entries."""
import json
from pathlib import Path
from fractions import Fraction as F
from flint import fmpq,fmpq_poly
import paired_forcing as p
h=p.h

def rat(x):return fmpq(x.numerator,x.denominator)
def det(a):
 a=[list(row) for row in a];prev=fmpq_poly([1]);n=len(a)
 for k in range(n-1):
  pivot=a[k][k];h.require(not pivot.is_zero(),'formal pivot nonzero')
  for i in range(k+1,n):
   for j in range(k+1,n):
    quotient,rem=divmod(pivot*a[i][j]-a[i][k]*a[k][j],prev)
    h.require(rem.is_zero(),'exact formal Bareiss division')
    a[i][j]=quotient
  prev=pivot
 return a[-1][-1]
rows=[]
for n in (2,4,6,8,12,16):
 row=p.forcing_face(n,3);h.require(row['nonzero'],'retained offset-three forcing face')
 rows.append(row);print('FACE',row,flush=True)
for n in (2,3,4):
 a=3;_,_,_,forcing=p.setup(a+2*n+2)
 face=h.exact_det([[forcing[a+i+j-1] for j in range(n)] for i in range(n)])
 for X in (0,1):
  u=[fmpq_poly([rat(F(27*X+35)/h.bank)])]
  for k in range(a+2*n):
   shift=fmpq_poly([0]*k+[1])
   u.append(shift*(u[-1]+rat(forcing[k])))
  # Exceptional heads must survive at indices 1 and 2.
  h.require(u[1][0]==rat(F(27*X+35)/h.bank+forcing[0]),'first full original head retained')
  h.require(u[2][1]==rat(F(27*X+35)/h.bank+forcing[0]+forcing[1]),'second full original head retained')
  d=det([[u[a+i+j] for j in range(n)] for i in range(n)])
  order=n*(a+n-2)
  h.require(all(d[j]==0 for j in range(order)),'formal lower coefficient orders vanish')
  h.require(d[order]==rat(face) and d[order]!=0,'exact complete-head formal leading coefficient')
 print('FORMAL',n,'ok',flush=True)
(Path(__file__).resolve().parents[1]/'output'/Path(__file__).with_suffix('.json').name).write_text(json.dumps(dict(checks=h.CHECKS,faces=rows,formal_orders=[2,3,4],original_heads=[0,1]),indent=2)+'\n')
print('PASS',h.CHECKS,flush=True)
