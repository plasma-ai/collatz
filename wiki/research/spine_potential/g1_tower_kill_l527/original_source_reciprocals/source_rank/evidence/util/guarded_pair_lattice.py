"""Two full positive source pencils, exact source lattice, paid Sturm guard."""
import json,sys
from pathlib import Path
from math import gcd,log2
from flint import fmpz,fmpq_poly
import paired_forcing as p
h=p.h

def dot(a,b):return sum(x*y for x,y in zip(a,b))
def nearest(a,b):return (2*a+b)//(2*b)
def gauss(left,right,polys):
 def image(v):return [v[0]*a+v[1]*b for a,b in zip(*polys)]
 for steps in range(100000):
  x,y=image(left),image(right);xx=dot(x,x);yy=dot(y,y)
  h.require(xx and yy,'nonzero image rows')
  if yy<xx:left,right=right,left;continue
  xy=dot(x,y)
  if 2*abs(xy)<=xx:return left,right,steps
  mu=nearest(xy,xx);right=[a-mu*b for a,b in zip(right,left)]
 raise RuntimeError('Gauss iteration bound')

def sign(z):return int(z>0)-int(z<0)
def variations(s):
 s=[x for x in s if x];return sum(x!=y for x,y in zip(s,s[1:]))
def guarded(cs):
 if all(x>=0 for x in cs) and cs[0]>0:return True,0
 if all(x<=0 for x in cs) and cs[0]<0:return True,0
 f=fmpq_poly(cs)
 if f(0)==0:return False,-1
 chain=[f,f.derivative()]
 while not chain[-1].is_zero():
  _,r=divmod(chain[-2],chain[-1])
  if r.is_zero():break
  chain.append(-r)
 if chain[-1].is_zero():chain.pop()
 atzero=variations([sign(f(0)) for f in chain])
 atinfty=variations([sign(f.leading_coefficient()) for f in chain])
 n=atzero-atinfty
 h.require(n>=0,'Sturm nonnegative root count')
 return n==0,n

def evalmod(cs,x,m):
 z=fmpz(0)
 for c in reversed(cs):z=(z*x+c)%m
 return z

def run(n,k):
 data=json.loads((Path(__file__).resolve().parents[1]/'output'/'paired_forcing.json').read_text())
 cs=[]
 for kind in ('pair','state'):
  r=next(r for r in data['pencils'] if r['N']==n and r['kind']==kind)
  cs.append(list(map(int,r['polynomial'])))
 h.require(len(cs[0])==len(cs[1]),'same original degree')
 prec=k+128;mod=fmpz(2)**prec;xi,_=p.fast_source('thue',prec);xi=fmpz(xi)
 values=[evalmod(c,xi,mod) for c in cs]
 vals=[h.v2(x) for x in values];floor=min(vals)
 h.require(k>floor,'contact exceeds base source precision')
 if vals[0]!=floor:cs.reverse();values.reverse();vals.reverse()
 m=fmpz(2)**(k-floor)
 rho=int((values[1]//(fmpz(2)**floor))*pow(values[0]//(fmpz(2)**floor),-1,m)%m)
 left=[int(m),0];right=[-rho,1]
 left,right,steps=gauss(left,right,cs)
 h.require(abs(left[0]*right[1]-left[1]*right[0])==int(m),'full congruence index preserved')
 out=[]
 for u in range(-4,5):
  for v in range(-4,5):
   if not(u or v) or gcd(u,v)!=1:continue
   a=u*left[0]+v*right[0];b=u*left[1]+v*right[1]
   h.require((a*int(values[0])+b*int(values[1]))%(1<<k)==0,'exact original source congruence')
   raw=[a*x+b*y for x,y in zip(*cs)];g=gcd(*raw)
   poly=[x//g for x in raw]
   if poly[-1]<0:poly=[-x for x in poly]
   guard,roots=guarded(poly)
   norm=sum(map(abs,poly));ev=evalmod(poly,xi,mod)
   V=h.v2(ev) if ev else prec
   if not guard:continue
   h.require(V>=k-h.v2(g),'full gcd binary payment')
   out.append(dict(V=V,exact_value=bool(ev),norm_bits=norm.bit_length(),gain=(V-log2(norm))/(len(poly)-1),degree=len(poly)-1,positive_roots=roots,coefficient_sign_guard=all(c>=0 for c in poly),coordinates=[str(a),str(b)],full_content=str(g),polynomial=list(map(str,poly))))
 h.require(out,'at least one guarded candidate in specified finite strip')
 best=max(out,key=lambda r:r['gain'])
 result=dict(N=n,contact=k,base_valuations=vals,gauss_steps=steps,guarded_candidates=len(out),source_precision=prec,best=best)
 print(json.dumps({**{a:b for a,b in result.items() if a!='best'},'best':{a:b for a,b in best.items() if a not in ('polynomial','full_content','coordinates')}}),flush=True)
 return result

def main():
 out=[]
 for n in (2,4,6,8):
  data=json.loads((Path(__file__).resolve().parents[1]/'output'/'paired_forcing.json').read_text())
  base=max(r['V'] for r in data['pencils'] if r['N']==n and r['kind'] in ('pair','state'))
  for more in (128,512,2048):
   out.append(run(n,base+more))
   (Path(__file__).resolve().parents[1]/'output'/Path(__file__).with_suffix('.json').name).write_text(json.dumps(dict(checks=h.CHECKS,rows=out),indent=2)+'\n')
 extra=run(8,19086+8192)
 (Path(__file__).resolve().parents[1]/'output'/'guarded_pair_extension.json').write_text(json.dumps(extra,indent=2)+'\n')
 print('PASS',h.CHECKS,flush=True)
if __name__=='__main__':main()
