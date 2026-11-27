"""Exact image flags and grouped normal-order transfer prices."""
from fractions import Fraction as Q
from math import gcd, log2
from .contact import word,data,space,evaluate,gauss
from .transfer import paid_matrix,row_norm,valuation2,determinant,reduced_pair
from .words import check,val

def lq(x):
 x=Q(x);return log2(x.numerator)-log2(x.denominator)

def matmul(a,b):return [[sum(a[i][r]*b[r][j] for r in range(2)) for j in range(2)] for i in range(2)]
def profile(name,i,last):
 ds,gaps=word(name,i+2*last+8);f=data(ds,gaps);M=f['M'];out=[];old=None;allrows={};steps={}
 for h in range(1,last+1):
  vs,d,_,_=space(f,i,h,h,integral=True)
  if len(vs)!=2 or not determinant(vs,h):continue
  raw=[evaluate(f,i,h,d,v)[0] for v in vs]
  det=raw[0][0]*raw[1][1]-raw[0][1]*raw[1][0]
  a=val(gcd(*(x for r in raw for x in r)),2)
  W=val(det,2)-2*a
  bs=[[x//2**a for x in r] for r in raw]
  vals=[x*M+y for x,y in bs]; V=min(val(x,2) for x in vals if x)
  rows=reduced_pair([[x//gcd(*r) for x in r] for r in raw]);allrows[h]=rows
  ent=dict(name=name,i=i,h=h,a=a,W=W,V=V,source_bits=M.bit_length(),prefix_N=f['N'][i],prefix_S=f['S'][i],clock=f['N'][i+h])
  oddrows=[r for r in bs if r[0]%2]
  if oddrows:
   x,y=oddrows[0];rho=(-y*pow(x,-1,2**W))%2**W if W else 0
   check(all((y+rho*x)%2**W==0 for x,y in bs),'complete image in source-congruence flag')
   canon=[[1,-rho],[0,2**W]]
   change=paid_matrix(canon,bs)
   check(all(q.denominator%2 for r in change for q in r),'canonical flag has odd-denominator coefficient lifts')
   reverse=paid_matrix(bs,canon)
   check(all(q.denominator==1 for r in reverse for q in r),'actual image has integral flag coordinates')
   delta=val(M-rho,2);exp=W if delta is None else min(W,delta)
   check(V==exp,'exact source direction precision of entire image')
   ent.update(matches=V==W,delta=delta,canonical_lift_bits=max(abs(q.numerator).bit_length()+q.denominator.bit_length() for r in change for q in r))
  else:ent.update(matches=False,odd_x=False)
  values=[x*M+y for x,y in rows]
  prec=min(val(v,2) for v in values if v)
  norm=max(sum(abs(x) for x in r) for r in rows)
  ent.update(reduced_precision=prec,reduced_norm_bits=norm.bit_length(),reduced_gain=prec-log2(norm))
  if old is not None:
   t=paid_matrix(rows,allrows[old]);steps[h]=t
  old=h;out.append(ent)
 block=[]
 for h in allrows:
  prod=[[Q(1),Q(0)],[Q(0),Q(1)]];normprod=Q(1)
  for k in allrows:
   if k<=h:continue
   prod=matmul(steps[k],prod);normprod*=row_norm(steps[k])
   direct=paid_matrix(allrows[k],allrows[h]);check(prod==direct,'exact grouped transfer telescopes')
   nr=row_norm(direct);check(nr<=normprod,'submultiplicative full product bound')
   ov=[x*M+y for x,y in allrows[h]];nv=[x*M+y for x,y in allrows[k]]
   v=min(val(x,2) for x in nv if x)-min(val(x,2) for x in ov if x)
   gain=Q(2)**v/nr
   block.append(dict(h=h,k=k,positive=gain>1,valuation_step=v,norm_log2=lq(nr),gain_log2=lq(gain),overpayment_log2=lq(normprod/nr)))
 return dict(name=name,i=i,last=last,rows=out,blocks=block)
