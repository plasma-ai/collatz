from core import *
import json

def lfp(eps,a=3):
 t=1
 while True:
  z=orbit(t,eps,a)
  if z[-1]==t:return z[:-1]
  assert z[-1]>t
  t=z[-1]

def depth(eps,a=3):
 V=lfp(eps,a); Z=gfp(eps,a)
 j=0
 while any((1<<j)*v<z for v,z in zip(V,Z)):j+=1
 h=forcing(V,eps,a)
 for _ in range(j):h,_=odometer([2*t for t in h],eps,a)
 assert h==forcing(Z,eps,a)
 return V,Z,j
out={'cells':0,'max_depth':0,'hist':{},'witness':None,'controls':[]}
for a,Kmax in [(3,50),(5,15)]:
 for K in range(1,Kmax+1):
  for E in range(K+1,(a.bit_length())*K+1):
   if (1<<E)<=a**K:continue
   eps,_=balanced(K,E);V,Z,j=depth(eps,a)
   out['cells']+=1;out['hist'][j]=out['hist'].get(j,0)+1
   if j>out['max_depth']:
    out['max_depth']=j;out['witness']={'a':a,'K':K,'E':E,'V':V,'Z':Z}
for e,a,c in [([1,1,5],5,1),([1,3,3],5,1),([3,1,1],3,5),([2,2,1],3,5),([3,1,2,1,2,1],3,59),([2],3,1)]:
 K,E=len(e),sum(e); ee,eps,T,s=normalize(e,K,E);F=[c*(1<<v) for v in s]
 V,Z,j=depth(eps,a);h,u=odometer(F,eps,a)
 for _ in range(j):h,_=odometer([2*v for v in h],eps,a)
 assert h==forcing(Z,eps,a)
 out['controls'].append({'a':a,'c':c,'e':e,'depth':j,'returns':True})
print(json.dumps(out))
