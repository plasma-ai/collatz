"""Exact fixed-root, at-most-two-interval strand-flip residue tests.

Both baselines are tested, with the actual periodic seam. This does not
exhaust all profiles, all cyclic rotations or arbitrary signed corrections.
"""
import math
from model import profile


def Nq(source, q):
    return sum(c*2**v for c, v in zip(source['c'], q))


def test(w, forcing, need):
 s=profile(w);t=s['t'];D=s['D'];ell=s['ell'][:t];rr=s['rr'][:t];al=s['alpha'][:t];H=[abs(h) for h in s['h'][:t]]
 G=D//math.gcd(D,forcing)
 A=[0]
 for a in al:A.append(A[-1]+a)
 Y=[3**(t-i)*2**A[i]*s['U'][i] for i in range(t+1)]
 def legal(q):return all(al[i]+q[(i+1)%t]-q[i]>=1 for i in range(t))
 seams=[]
 for i in range(t+1):
  q=ell[:i]+rr[i:];N=Nq(s,q)
  need(N == D*s['P'][0]+Y[i], 'exact twisted-seam numerator')
  seams.append(dict(i=i,legal=legal(q),residue=str(N%D),Ymod=str(Y[i]%D)))
 summaries=[]
 for base,alt,label in ((rr,ell,'r'),(ell,rr,'ell')):
  N=Nq(s,base);delta=[0]
  for i in range(t):delta.append(delta[-1]+3**(t-1-i)*2**A[i]*(2**alt[i]-2**base[i]))
  entry=[a==0 or al[a-1]+alt[a]-base[a-1]>=1 for a in range(t)]
  leave=[b==t or al[b-1]+base[b]-alt[b-1]>=1 for b in range(1,t+1)]
  def seam(start,end):return al[-1]+(alt[0] if start else base[0])-(alt[-1] if end else base[-1])>=1
  hits=[];one=0;two=0;residues=0
  if legal(base) and N%G==0:hits.append([])
  intervals=[]
  for a in range(t):
   if not entry[a]:continue
   for b in range(a+1,t+1):
    if not leave[b-1]:continue
    interval=(a,b,(delta[b]-delta[a])%G)
    intervals.append(interval)
    if seam(a==0,b==t):
     one+=1
     if (N+interval[2])%G==0:hits.append([[a,b]])
  byend={}
  for a,b,z in intervals:byend.setdefault(b,[]).append((a,b,z))
  table={};counts=[0,0]
  for c in range(t):
   for a,b,z in byend.get(c-1,[]):
    table.setdefault(z,[]).append((a,b));counts[a==0]+=1
   if not entry[c]:continue
   for d in range(c+1,t+1):
    if not leave[d-1]:continue
    two+=sum(counts[z] for z in (0,1) if seam(bool(z),d==t))
    need=(-N-delta[d]+delta[c])%G
    for a,b in table.get(need,[]):
     if not seam(a==0,d==t):continue
     q=base.copy()
     for i in list(range(a,b))+list(range(c,d)):q[i]=alt[i]
     need(legal(q) and Nq(s,q) % G == 0, 'admitted two-interval profile')
     hits.append([[a,b],[c,d]])
  summaries.append(dict(baseline=label,legal_one_interval_presentations=one,legal_two_interval_presentations=two,admitted=hits))
 return dict(t=t,a=s['a'],gate=G,forcing=forcing,fullU=all(u.denominator==1 for u in s['U']),ordinaryS=all(z.denominator==1 for z in s['S']),seams=seams,flip_tests=summaries)
