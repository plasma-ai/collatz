"""All-source prefix sieve for normalized literal height 0<=s<=H.
No source word, carry, or integrality divisor is supplied as input.
Each row is the exact integer map x_next=(a*x+c*lowbit(x))/2^eps.
The root has odd x0; the bound follows from M^-1 and f<=c*2^H.
"""
from core import *
import json,sys,time

def v2(n):return (n&-n).bit_length()-1

def base_numerator(eps,a):
 n=0;T=0
 for e in eps:n=a*n+(1<<T);T+=e
 return n

def sieve(eps,H,L,U,a=3,c=1,maxdepth=200,cap=200000):
 rows=[(1,2,1,2)];counts=[]
 for i,e in enumerate(eps[:maxdepth]):
  b=1<<e;out=[]
  for r,m,v,A in rows:
   for s in range(H+1):
    q=max(s+1,e);p=1<<q
    oddmod=1<<max(1,e-s)
    y=(-c*pow(a,-1,oddmod))%oddmod
    xr=(1<<s)*y
    g=min(v2(A),q);dg=1<<g
    if (xr-v)%dg:continue
    p//=dg
    k=((xr-v)//dg*pow(A//dg,-1,p))%p if p>1 else 0
    rr=r+m*k;mm=m*p
    low=max(0,(L-rr+mm-1)//mm);high=(U-rr)//mm
    if low>high:continue
    vv=(a*(v+A*k)+c*(1<<s))//b
    AA=a*A*p//b
    assert a*A*p%b==0
    # store the least positive residue in the original root convention
    out.append((rr,mm,vv,AA))
  rows=out
  n=sum((U-r)//m-max(0,(L-r+m-1)//m)+1 for r,m,v,A in rows)
  counts.append({'depth':i+1,'classes':len(rows),'starts':n})
  if not rows:break
  if len(rows)>cap:return {'counts':counts,'bounded':False,'reason':'state cap','L':L,'U':U,'H':H}
 survivors=[]
 for r,m,v,A in rows:
  low=max(0,(L-r+m-1)//m);high=(U-r)//m
  if len(survivors)+high-low+1>100000:break
  for k in range(low,high+1):survivors.append({'start':r+m*k,'end':v+A*k})
 return {'counts':counts,'bounded':True,'L':L,'U':U,'H':H,'survivors':survivors}

if __name__=='__main__':
 K,E=47468,75235;eps,T=balanced(K,E);D=(1<<E)-3**K
 N=base_numerator(eps,3);out={}
 for H in map(int,sys.argv[1:] or ['0','1','2','3','4']):
  st=time.monotonic();r=sieve(eps,H,1,((1<<H)*N)//D);r['seconds']=time.monotonic()-st
  out[H]=r
  print(json.dumps({'H':H,'last':r['counts'][-1],'peak':max(v['classes'] for v in r['counts']),'seconds':r['seconds']}),file=sys.stderr,flush=True)
 print(json.dumps(out))
