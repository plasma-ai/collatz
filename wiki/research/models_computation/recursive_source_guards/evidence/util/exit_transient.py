from pathlib import Path
import sys,json
sys.path.insert(0, str(Path(__file__).resolve().parent))
from window import native,A0,DA

def dlog(y,m):
 a=0
 for k in range(4,m+1):
  if pow(3,a,1<<k)!=y%(1<<k):a+=1<<(k-3)
 return a

def probe(v,sigma,L=32):
 o=4*(v//8)+min(v%8,4);M=v+L+4;mod=1<<M
 Y=(363+(1<<v)*35*pow(3,-o,mod)*sigma)*pow(35,-1,mod)%mod
 a=dlog(Y,M);j=(a-A0)//4*pow(DA//4,-1,1<<(M-4))%(1<<(M-4))
 S,_=native(Y,-10,v+L);best=None
 for d in range(-12,41):
  C,_=native(Y,-1,v+L,d)
  for t,((so,sc),(co,cc)) in enumerate(zip(S,C)):
   if (so,sc)==(co+d,cc):
    if best is None or t<best['t']:best={'t':t,'d':d,'lag':t-v}
    break
 return dict(v=v,sigma=sigma,L=L,j=j,first=best)

found=[probe(24,3),probe(32,3)]
if found[0]['first'] != {'t':26,'d':1,'lag':2} or found[1]['first'] is not None:
 raise RuntimeError('transient counterexample failed')
open(str(WORK / 'nonmonotone.json'),'w').write(json.dumps(found,indent=2)+'\n')
print(json.dumps(found))
