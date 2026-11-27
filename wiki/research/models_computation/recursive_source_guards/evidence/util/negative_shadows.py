from pathlib import Path
from fractions import Fraction as F
import json

def step(x):return (3*x+1)/2 if x.numerator%2 else x/2
rows=[]
for d in range(-12,41):
 x=F(13,35);y=F(363,35)*F(3)**d-1;e=d
 for t in range(326):
  e+=(y.numerator%2)-(x.numerator%2);x,y=step(x),step(y)
 D=y-F(3)**e*x
 x=F(-7);y=F(3)**e*x+D
 init=(str(y),e)
 seen={};status=None
 for t in range(20000):
  if x==y:
   status={'kind':'formal' if e==0 else 'numerical','t':t,'e':e,'value':str(x)};break
  if y>=0:
   status={'kind':'positive','t':t,'e':e,'value':str(y)};break
  if (y,t%3) in seen:
   t0,e0=seen[(y,t%3)]
   status={'kind':'disjoint','t':t,'enter':t0,'period':t-t0,'delta_e':e-e0,'e':e,'value':str(y)};break
  seen[(y,t%3)]=(t,e)
  e+=(y.numerator%2)-(x.numerator%2);x,y=step(x),step(y)
 if status is None:status={'kind':'cap','t':20000,'e':e,'value':str(y)}
 rows.append({'d':d,'initial':init,**status})
 print(rows[-1],flush=True)
open(str(WORK / 'nested_shadow.json'),'w').write(json.dumps(rows,indent=2)+'\n')
