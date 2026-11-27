"""Exact residue tree for every integer ceiling orbit start in [L,U].
At row i require Mx_i=c*2^s with s>=0 and Mx_i<2^eps_i.
An empty tree is an all-forcings stable-domain exclusion, not a word census.
"""
from core import *
import json

def tree(eps,L,U,a=3,c=1,maxdepth=None):
 # (r, x_at_r), with x_i(r+m*k)=x_at_r+a^i*k; r in [0,m).
 rows=[(0,0)];m=1;A=1;counts=[];witness=[]
 for i,e in enumerate(eps[:maxdepth]):
  b=1<<e;allowed=set();p=c
  while 0<p<b:allowed.add(p);p*=2
  out=[]
  for r,v in rows:
   for k in range(b):
    h=(-a*(v+A*k))%b
    if h not in allowed:continue
    rr=r+m*k;mm=m*b
    lo=max(0,(L-rr+mm-1)//mm);hi=(U-rr)//mm
    if lo>hi:continue
    vv=(a*(v+A*k)+h)//b
    out.append((rr,vv))
  rows=out;m*=b;A*=a
  n=sum(max(0,(U-r)//m-max(0,(L-r+m-1)//m)+1) for r,v in rows)
  counts.append({'depth':i+1,'modulus_bits':m.bit_length()-1,'classes':len(rows),'starts':n})
  if not rows:break
  if len(rows)>1000000:raise RuntimeError('state ceiling')
 survivors=[]
 for r,v in rows:
  for k in range(max(0,(L-r+m-1)//m),(U-r)//m+1):
   survivors.append({'start':r+m*k,'end':v+A*k})
 return {'L':L,'U':U,'a':a,'c':c,'counts':counts,'survivors':survivors}

if __name__=='__main__':
 out={}
 for K,E in [(3,5),(5,8),(17,27),(41,65),(47468,75235)]:
  eps,T=balanced(K,E)
  Z0=top(eps) if K==47468 else gfp(eps)[0]
  r=tree(eps,1,Z0,maxdepth=min(K,100))
  out[f'{K},{E}']=r
 # actual stable 5x+1 control, and the literal trivial cycle
 eps,_=balanced(3,7);out['5x+1']=tree(eps,1,gfp(eps,5)[0],a=5)
 eps,_=balanced(1,2);out['trivial']=tree(eps,1,gfp(eps)[0])
 print(json.dumps(out))
