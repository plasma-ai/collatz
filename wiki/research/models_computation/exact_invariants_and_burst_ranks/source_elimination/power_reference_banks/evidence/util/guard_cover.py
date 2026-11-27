"""Sufficient native cylinder cover, with explicit finite search limits."""
import argparse,json,time,sys
from pathlib import Path
from guard_code import P,need,data
OUT=Path(__file__).resolve().parent.parent/'output'
OUT.mkdir(parents=True,exist_ok=True)
class Search:
 def __init__(self,r,j,emax,omax,cap):
  self.r,self.j=r,j;self.emax,self.omax=emax,omax;self.cap=cap
  self.p3=[3**i for i in range(omax+3)]
  self.pp=[P%(2*self.p3[i]) for i in range(omax+2)]
  self.cover=set();self.certs=[];self.vis=0;self.cut=False
  self.sample={x:None for x in (r,r+3**j,r+2*3**j)}
 def contained(self,r,j):
  return any((r%self.p3[k],k) in self.cover for k in range(self.j,j+1))
 def mark(self,r,j,w,l,o,C):
  if self.contained(r,j):return
  self.certs.append({'r':r,'j':j,'word':w,'l':l,'o':o,'C':C})
  for t in self.sample:
   if self.sample[t] is None and t%self.p3[j]==r:self.sample[t]=w
  self.cover.add((r,j))
  while j>self.j:
   parent=r%self.p3[j-1]
   sib=[(parent+d*self.p3[j-1],j) for d in range(3)]
   if not all(x in self.cover for x in sib):break
   for x in sib:self.cover.remove(x)
   r,j=parent,j-1;self.cover.add((r,j))
 def legal(self,l,o,C,r,j):
  jj=max(j,o-7)
  rs=[r] if jj==j else [r+d*self.p3[j] for d in range(3)]
  for rr in rs:
   exp=(526+self.pp[o-1]*rr+l)%(2*self.p3[o-1])
   if (3*pow(2,exp,self.p3[o])-C)%self.p3[o]==0:
    yield rr,jj
 def visit(self,l,o,C,w,r,j):
  if self.contained(r,j):return
  self.vis+=1
  if self.vis>self.cap:self.cut=True;return
  D=1024*self.p3[o]-2187*(1<<l)
  F=729*C-1129*self.p3[o]
  need(526+P>abs(F).bit_length()+2 and 526+P>C.bit_length()+2,'uniform ordinary sign bound')
  if D>0 or D==0 and F>0:
   self.mark(r,j,w,l,o,C);return
  if o==self.omax:return
  for e in range(self.emax-(l-o)+1):
   ll=l+e+1;CC=(C<<(e+1))+self.p3[o]
   for rr,jj in self.legal(ll,o+1,CC,r,j):
    self.visit(ll,o+1,CC,w+'E'*e+'O',rr,jj)
    if self.cut or self.contained(self.r,self.j):return
 def run(self):
  start=time.monotonic();self.visit(0,0,1,'',self.r,self.j)
  maxj=max((j for _,j in self.cover),default=self.j)
  covered=sum(3**(maxj-j) for _,j in self.cover)
  r={'r':self.r,'j':self.j,'E_max':self.emax,'O_max':self.omax,'cap':self.cap,
     'visited':self.vis,'search_complete':not self.cut,'whole_cylinder_paid':self.contained(self.r,self.j),
     'payer_certificates':len(self.certs),'cover_nodes':len(self.cover),
     'coverage_numerator':covered,'coverage_denominator':3**(maxj-self.j),
     'representative_words':self.sample,'seconds':time.monotonic()-start}
  fn=OUT/f'cover_{self.r}_{self.j}_{self.emax}_{self.omax}.json'
  fn.write_text(json.dumps({'summary':r,'certificates':self.certs,'cover':sorted(self.cover)},indent=2)+'\n')
  print(json.dumps(r),flush=True)
if __name__=='__main__':
 a=argparse.ArgumentParser()
 for x in ('r','j','e','o'):a.add_argument(x,type=int)
 a.add_argument('--cap',type=int,default=500000)
 z=a.parse_args();Search(z.r,z.j,z.e,z.o,z.cap).run()
