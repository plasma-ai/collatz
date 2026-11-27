import json,sys
from pathlib import Path
OUT=Path(__file__).resolve().parents[1]/"output"
OUT.mkdir(exist_ok=True)
from first_tests import N
from simulation_core import need
pairs=[(5,7,'OOE','OEO'),(5,10,'OOE','EOO'),(7,10,'OEO','EOO')]
checks=0
for c,d,w0,w1 in pairs:
 alpha=d-c
 for g in range(3,4097):
  if g%8 not in (0,7):continue
  e=(-g)%8;n=alpha*g-c
  if n<=0:continue
  value=n;word=''
  for _ in range(3):
   word+='O' if value%2 else 'E'
   value=(3*value+1)//2 if value%2 else value//2
  need(word==[w0,w1][e] and value==alpha*((9*g+e)//8)-c,'whole native macro conjugacy')
  checks+=1
states={'original':(512,-1129,6),'entry':(16384,-29567,8),
        'adjacent_left':(2**26,-131171006,12),
        'adjacent_right':(2**26,-130639565,12)}
rows=[]
for name,(A,B,k) in states.items():
 for c,d,w0,w1 in pairs:
  alpha=d-c;mod=8*alpha;den=3**k
  raw=(A*pow(2,N,den*mod)+B)%(den*mod)
  need(raw%den==0,'full actual source divisor')
  z=raw//den
  integral=(z+c)%alpha==0
  gmod=((z+c)//alpha)%8 if integral else None
  rows.append({'state':name,'alpha':alpha,'offset':-c,'value_mod_8alpha':z,
               'integral':integral,'g_mod8':gmod,'first_native':integral and gmod in (0,7)})
result={'calibration_edges':checks,'pairs':pairs,'source_checks':rows,
        'scope':'All three affine conjugacies using two of the length3/two-odd macro maps; only admission at the named source cuts. No all-clock exclusion.'}
(OUT/'embedding_test.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
