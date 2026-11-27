"""Peak-height rerooting and finite prefix-escape first tests.
A passing finite test is not the uniform integer escape theorem.
"""
from core import *
from height_prefix import base_numerator
import json

def exact_escape(y,K,E):
 S=0
 for j in range(1,K+1):
  v=3*y+1;e=(v&-v).bit_length()-1;S+=e;y=v>>e
  if S>(E*j+K-1)//K:return j
 return None

out={'controls':[]}
for a,c,ystart in [(3,1,1),(3,-1,5),(3,-1,17),(5,1,13),(5,1,17),(3,5,19),(3,5,23),(3,5,187),(3,59,217)]:
 y=ystart;ys=[];e=[]
 while not ys or y!=ystart:
  ys.append(y);w=a*y+c;t=(w&-w).bit_length()-1;e.append(t);y=w>>t
 K,E=len(e),sum(e);ee,eps,T,s=normalize(e,K,E)
 shift=next(j for j in range(K) if e[j:]+e[:j]==ee); yy=ys[shift:]+ys[:shift]
 p=max(range(K),key=lambda j:s[j]);SS=0
 for j in range(1,K+1):
  SS+=ee[(p+j-1)%K]
  assert SS<=(E*j+K-1)//K
 bound=None
 if c>0 and (1<<E)>a**K:
  D=(1<<E)-a**K;ns=numerators([1]*K,eps,T,a,D)
  assert yy[p]*D<=c*ns[p]
  bound=str(Fraction(c*ns[p],D))
 out['controls'].append({'a':a,'c':c,'start':ystart,'peak_phase_value':yy[p],'phase_bound':bound,'all_prefix_caps':True})
K,E=47468,75235;eps,T=balanced(K,E);D=(1<<E)-3**K
N=base_numerator(eps,3);Nmax=N;imax=0
for i in range(K-1):
 N=3*N+D;assert N%(1<<eps[i])==0;N>>=eps[i]
 if N>Nmax:Nmax=N;imax=i+1
B=Nmax//D
seeds={3,5,7,9,27,165,463,479,837799,1042433}
for q in range(2,32):
 for delta in [-3,-1,1,3]:
  v=(1<<q)+delta
  if 3<=v<=B and v%2:seeds.add(v)
rows=[{'seed':v,'exit':exact_escape(v,K,E)} for v in sorted(seeds) if v<=B]
assert all(v['exit'] is not None for v in rows)
out['critical']={'B':B,'phase_at_max':imax,'tested_seeds':len(rows),'max_exit':max(v['exit'] for v in rows),'worst':[v for v in rows if v['exit']==max(u['exit'] for u in rows)],'seed_27':next(v for v in rows if v['seed']==27),'rows':rows}
print(json.dumps(out))
