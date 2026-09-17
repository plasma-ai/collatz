#!/usr/bin/env python3
"""Exact theta-word and far-event audit fixed in ../FORMULATION.md."""
from fractions import Fraction
from pathlib import Path
import json,math,time
HERE=Path(__file__).resolve().parent
N=60000; QS=(8,16,32,64,128,256,512,1024); XCAP=200000

class Mu:
 def __init__(self):self.pl,self.ql,self.pu,self.qu=1,1,2,1
 def refine(self,steps=80):
  for _ in range(steps):
   p,q=self.pl+self.pu,self.ql+self.qu
   if q>2_000_000:return
   if 3**q>2**p:self.pl,self.ql=p,q
   else:self.pu,self.qu=p,q
 @property
 def lo(self):return Fraction(self.pl,self.ql)
 @property
 def hi(self):return Fraction(self.pu,self.qu)
MU=Mu();MU.refine(100)

def ge_root(A,B,j,p,d):
 """Certify A*mu-B >= j^(p/d)."""
 if j==0:return 3**A>=2**B
 for _ in range(10):
  lo=A*MU.lo-B;hi=A*MU.hi-B
  if hi<0:return False
  lo=max(lo,Fraction(0))
  if lo**d>j**p:return True
  if hi**d<j**p:return False
  MU.refine(20)
 raise RuntimeError(('ge_root unresolved',A,B,j,p,d,MU.ql))

def ceil_F(j,p,d):
 if j==0:return 0
 mu=math.log2(3);theta=p/d
 a=max(0,int((j**theta+j*(2-mu))/(mu-1))-3)
 while a>0 and ge_root(a-1+j,a-1+2*j,j,p,d):a-=1
 while not ge_root(a+j,a+2*j,j,p,d):a+=1
 return a

def gen(p,d,J0):
 w=bytearray([2])*J0;prev=ceil_F(J0-1,p,d)
 for j in range(J0,N):
  cur=ceil_F(j,p,d);inc=cur-prev
  assert inc in (0,1),(j,cur,prev)
  w.append(1+inc);prev=cur
 return bytes(w)

def sam_counts(s):
 L=[0];link=[-1];nxt=[{}];last=0
 for ch in s:
  cur=len(L);L.append(L[last]+1);link.append(-1);nxt.append({});q=last
  while q!=-1 and ch not in nxt[q]:nxt[q][ch]=cur;q=link[q]
  if q==-1:link[cur]=0
  else:
   r=nxt[q][ch]
   if L[q]+1==L[r]:link[cur]=r
   else:
    clone=len(L);L.append(L[q]+1);link.append(link[r]);nxt.append(dict(nxt[r]))
    while q!=-1 and nxt[q].get(ch)==r:nxt[q][ch]=clone;q=link[q]
    link[r]=link[cur]=clone
  last=cur
 diff=[0]*(len(s)+2)
 for v in range(1,len(L)):
  lo=L[link[v]]+1;hi=L[v];diff[lo]+=1;diff[hi+1]-=1
 out=[0]*(len(s)+1);z=0
 for q in range(1,len(s)+1):z+=diff[q];out[q]=z
 return out,len(L)

def x0_ceil(q,p,d,J0):
 # minimal n with (d*(mu-1))^d n^(d-p) >= (p*q)^d
 def cond(n):
  lo=d*(MU.lo-1);hi=d*(MU.hi-1);rhs=(p*q)**d
  if lo**d*n**(d-p)>=rhs:return True
  if hi**d*n**(d-p)<rhs:return False
  MU.refine(20);return cond(n)
 hint=max(J0,math.ceil(((p*q/d)/(math.log2(3)-1))**(d/(d-p))))
 while hint>J0 and cond(hint-1):hint-=1
 while not cond(hint):hint+=1
 return max(J0,hint)

def iroot(n,k):
 if n<2:return n
 x=1<<((n.bit_length()+k-1)//k)
 while True:
  y=((k-1)*x+n//(x**(k-1)))//k
  if y>=x:break
  x=y
 while (x+1)**k<=n:x+=1
 while x**k>n:x-=1
 return x
ROOTCACHE={}
def root_iv(n,p,d,bits=96):
 key=(n,p,d,bits)
 if key in ROOTCACHE:return ROOTCACHE[key]
 S=1<<bits;z=iroot((n**p)*(S**d),d)
 ans=(Fraction(z,S),Fraction(z+1,S));ROOTCACHE[key]=ans;return ans

def G_iv(k,y,p,d,bits=96):
 a,b=root_iv(y+k,p,d,bits);c,e=root_iv(y,p,d,bits)
 hlo,hhi=a-e,b-c
 lo=((2-MU.hi)*k+hlo)/(MU.hi-1)
 hi=((2-MU.lo)*k+hhi)/(MU.lo-1)
 return lo,hi

def floor_cert(iv):
 lo,hi=iv;a=lo.numerator//lo.denominator;b=hi.numerator//hi.denominator
 if a!=b:raise RuntimeError(('floor interval straddles',float(lo),float(hi),a,b))
 return a

def event_census(q,p,d,X0):
 total=0;maxpair=0;hist={0:0,1:0};bad=[]
 for k in range(1,q+1):
  for i in range(0,q-k+1):
   fs=floor_cert(G_iv(k,X0+i,p,d));fe=floor_cert(G_iv(k,XCAP+i,p,d))
   cnt=fs-fe # endpoints nonintegral; number of integer levels crossed
   total+=cnt;maxpair=max(maxpair,cnt);hist[cnt]=hist.get(cnt,0)+1
   if cnt>1:bad.append((i,k,fs,fe))
 return {'pairs':q*(q+1)//2,'crossings':total,'max_per_pair':maxpair,'hist':hist,'bad':bad[:10]}

def main():
 specs=[(1,4,3),(2,5,6)];allrows=[]
 for p,d,J0 in specs:
  t=time.time();w=gen(p,d,J0);counts,nstates=sam_counts(w)
  rows=[]
  for q in QS:
   X0=x0_ceil(q,p,d,J0)
   theorem=X0+(q+1)+q*(q+1)//2+(J0+1)
   smoke=X0+q*(q+1)//2+2*q+64
   ev=event_census(q,p,d,X0)
   row={'q':q,'X0_ceil':X0,'p_prefix':counts[q],'theorem_display_bound':theorem,
        'smoke_bound':smoke,'display_pass':counts[q]<=theorem,'smoke_pass':counts[q]<=smoke,
        'events':ev};rows.append(row);print(f'THETA {p}/{d} '+json.dumps(row),flush=True)
  allrows.append({'theta':[p,d],'J0':J0,'N':N,'twos':w.count(2),'sam_states':nstates,
                  'word_sha256':__import__('hashlib').sha256(w).hexdigest(),'rows':rows,
                  'seconds':time.time()-t})
 result={'formulation':'FORMULATION.md',
         'digest_note':'word_sha256 is the digest of the computed theta-bracket depth word for that theta, not of a repository file',
         'mu_interval':[str(MU.lo),str(MU.hi)],
         'N':N,'XCAP':XCAP,'theta_rows':allrows,
         'all_display_bounds_pass':all(x['display_pass'] for a in allrows for x in a['rows']),
         'all_smoke_bounds_pass':all(x['smoke_pass'] for a in allrows for x in a['rows']),
         'all_pair_crossing_caps_pass':all(x['events']['max_per_pair']<=1 for a in allrows for x in a['rows']),
         'root_cache_entries':len(ROOTCACHE)}
 (HERE/'output').mkdir(exist_ok=True); (HERE/'output'/'results.json').write_text(json.dumps(result,indent=2)+'\n')
 print('RESULT',json.dumps({k:result[k] for k in ('all_display_bounds_pass','all_smoke_bounds_pass','all_pair_crossing_caps_pass','root_cache_entries')}))
if __name__=='__main__':main()
