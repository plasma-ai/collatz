from pathlib import Path
from fractions import Fraction as F
import json

def need(x,s):
 if not x: raise RuntimeError(s)

def step(x):return (3*x+1)/2 if x.numerator%2 else x/2
# A periodic source and a periodic companion need not have equal odd densities.
x=F(-1);y=F(8);e=0;out=[]
for t in range(12):
 out.append((t,str(x),str(y),e))
 e+=(y.numerator%2)-(x.numerator%2);x,y=step(x),step(y)
need(out[5][2]==out[3][2] and out[5][3]==out[3][3]-1,'cycle-entry alone does not freeze exponent defect')
# An exact obstruction to closing only with the single (9U+2,U) return state.
x=F(-7);y=F(-1);ox=oy=0;no_match=True;no_return=True
for t in range(1,13):
 ox+=x.numerator%2;oy+=y.numerator%2;x,y=step(x),step(y)
 need(x!=y,'negative pair stays numerically disjoint')
 need(not(x==9*y+2 and ox==oy),'no positive-time exact return to initial affine pair')
need(x==-7 and y==-1 and ox==8 and oy==12,'exact negative-pair cycle counts')
# Conditional two-letter merger and return calibrations in positive integers.
cal=[]
for h in range(1,17):
 for u in range(1,100,2):
  X=(1<<h)*u-1;Y=X-1
  if X<=1:continue
  a,b=X,Y
  for t in range(h):
   a=(3*a+1)//2 if a%2 else a//2;b=(3*b+1)//2 if b%2 else b//2
  Z=3**(h-1)*u
  need((a,b)==(3*Z-1,Z-1),'variable-h native pair endpoint')
  aa,bb=a,b
  for t in range(2):
   aa=(3*aa+1)//2 if aa%2 else aa//2;bb=(3*bb+1)//2 if bb%2 else bb//2
  if Z%4==3:need(aa==bb,'conditional nested merger')
  else:need((aa,bb)==(9*((Z-1)//4)+2,(Z-1)//4),'complement reusable pair')
# Exact exit from the complementary OEO / O shadow pair, with no fixed
# positive original confused with the negative rational center.
for ell in range(1,25):
 for z in [9,27,45]:
  U=(1<<ell)*z-1
  need(U%3==2 and (4*U+1)%9 in [3,6], 'same ternary domain at negative-pair lifts')
  x,y=9*U+2,U
  for t in range(ell):
   need(x%2==int(t%3!=1) and y%2==1, 'two native shadow words')
   x=(3*x+1)//2 if x%2 else x//2
   y=(3*y+1)//2
  r=ell%3;o=2*(ell//3)+int(r>=1)
  need(x==[-7,-10,-5][r]+9*3**o*z and y==3**ell*z-1, 'variable negative-pair exit formula')
  need(x%2!=int(ell%3!=1) and y%2==0, 'exact simultaneous shadow exit')
print(json.dumps({'density_counterexample':out,'negative_pair_period':3,'positive_nested_calibrations':'h=1..16, odd u<100, X>1'}))
open(str(WORK / 'extra_checks.json'),'w').write(json.dumps({'density_counterexample':out,'negative_pair_period':3},indent=2)+'\n')
