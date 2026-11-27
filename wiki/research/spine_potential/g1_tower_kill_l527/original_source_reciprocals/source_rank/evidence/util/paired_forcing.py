"""Exact full-source paired and signed-cancellation pencils; author tests."""
import sys,json,time
from pathlib import Path
from fractions import Fraction as F
from math import gcd,lcm,log2
import positive_hankel as h
from flint import fmpz_poly, fmpq_mat, fmpq, fmpz
sys.set_int_max_str_digits(0)
def fast_source(name,precision):
 mod=fmpz(2)**precision; total=fmpz(0); e=0;k=0
 inv5=pow(fmpz(5),-1,mod)
 while True:
  e+=h.eps(name,k);t=10*h.choose2(k)+38*k+e
  if t>=precision:break
  total+=-51*(fmpz(2)**t)*inv5*pow(fmpz(3),-(8*h.choose2(k)+27*k+e),mod)
  total+=7*(fmpz(2)**(t+28+5*k))*inv5*pow(fmpz(3),-(8*h.choose2(k)+30*k+e+15),mod)
  total%=mod;k+=1
 bank=fmpz(h.bank.numerator)*pow(fmpz(h.bank.denominator),-1,mod)%mod
 return int(-(35+bank*total)*pow(fmpz(27),-1,mod)%mod),k

q4=h.q**4
Q=1/q4
alpha=(1+h.r)/2
beta=(1-h.r)/2
nodes=[h.r*h.q*h.z0**2,h.r*h.q*h.z1**2,h.r*h.q**3*h.z0**2,h.r*h.q**3*h.z1**2]
coeff=[h.c0,h.c1,h.r*h.c0*h.z0,h.r*h.c1*h.z1]

def add(p,q):
 r=[F(0)]*max(len(p),len(q))
 for j,c in enumerate(p):r[j]+=c
 for j,c in enumerate(q):r[j]+=c
 return r

def mul(p,q):
 r=[F(0)]*(len(p)+len(q)-1)
 for i,a in enumerate(p):
  for j,b in enumerate(q):r[i+j]+=a*b
 return r

def val(p,x):
 z=F(0)
 for c in reversed(p):z=z*x+c
 return z

def setup(kmax):
 fs,es,heads=h.sequence('thue',2*kmax+5)
 u=[];a=[];b=[];g=[]
 for k in range(kmax+1):
  scale=Q**h.choose2(k)
  u.append([scale*(35/h.bank+heads[2*k]),27*scale/h.bank])
  aa=h.c0*nodes[0]**k+h.c1*nodes[1]**k
  bb=coeff[2]*nodes[2]**k+coeff[3]*nodes[3]**k
  a.append(beta*aa);b.append(alpha*aa+bb)
  g.append(b[-1]+(-1)**(k.bit_count()%2)*a[-1])
  h.require(g[-1]*q4**h.choose2(k)==fs[2*k]+fs[2*k+1],'complete pair split')
  h.require(b[-1]>a[-1]>0,'both forcing states positive')
  h.require(b[-1]<u[-1][0],'uniform real head domination')
 return u,a,b,g

def run(n,kind,start=1):
 kmax=4*(start+2*n)+4
 u,a,b,g=setup(kmax)
 aff=[]
 for j in range(start+2*n):
  if kind=='pair':p=u[j]
  elif kind=='state':p=[x*h.r**(-h.eps('thue',j)) for x in u[j]]
  elif kind=='norm':
   p=add(mul(add(u[j],[b[j]]),add(u[j],[b[j]])),[-a[j]**2])
  elif kind=='cross':
   k=2*j
   p=add(mul(add(u[k],[b[k]]),add(u[k+1],[b[k+1]])),[a[k]*a[k+1]])
  else:raise ValueError(kind)
  aff.append(p)
 # The real-X guard has a proved uniform curvature; these finite checks
 # independently catch indexing/clearing errors.
 for x in (0,1,7,101):
  values=[val(p,F(x)) for p in aff]
  for j in range(max(1,start),len(aff)-1):
   h.require(values[j-1]*values[j+1]>6*values[j]**2,'positive Hankel curvature')
 rows=[];clear=1
 for i in range(n):
  entries=[aff[start+i+j] for j in range(n)]
  den=lcm(*(c.denominator for p in entries for c in p));clear*=den
  rows.append([fmpz_poly([int(den*c) for c in p]) for p in entries])
 raw=h.det_bareiss(rows)
 if n<=4:h.require(raw==h.det_polynomial(rows),'independent subset determinant')
 cs=list(map(int,raw.coeffs()));content=gcd(*cs);p=[x//content for x in cs]
 h.require(len(p)==(n if kind in ('pair','state') else 2*n)+1,'full original degree')
 for x in (0,1):
  matrix=[[val(aff[start+i+j],F(x)) for j in range(n)] for i in range(n)]
  h.require(F(int(raw(x)),clear)==h.exact_det(matrix),'literal full polynomial evaluation')
  h.require(int(raw(x))>0,'positive original root guard')
 norm=sum(map(abs,p));bits=norm.bit_length();prec=bits+128
 xi,terms=fast_source('thue',prec);mod=fmpz(2)**prec;xi=fmpz(xi);ev=fmpz(0)
 for c in reversed(p):ev=(ev*xi+c)%mod
 h.require(ev!=0,'exact nonzero full-source valuation')
 V=h.v2(ev);d=len(p)-1
 h.require(V<prec,'source valuation decided')
 odd=content>>h.v2(content);v3=0
 while odd%3==0:odd//=3;v3+=1
 out=dict(N=n,kind=kind,start=start,degree=d,V=V,norm_bits=bits,gain=(V-log2(norm))/d,content_v2=h.v2(content),content_v3=v3,other_odd_bits=odd.bit_length(),all_coeff_positive=all(c>0 for c in p),polynomial=list(map(str,p)),content_other=str(odd),source_precision=prec,source_terms=terms)
 print(json.dumps({k:v for k,v in out.items() if k not in ('polynomial','content_other')}),flush=True)
 return out

def forcing_face(n,offset=3):
 _,a,b,g=setup(offset+2*n+4)
 m=fmpq_mat([[fmpq(g[offset+i+j-1].numerator,g[offset+i+j-1].denominator) for j in range(n)] for i in range(n)])
 z=m.det()
 return dict(N=n,offset=offset,nonzero=bool(z),num_bits=abs(int(z.p)).bit_length(),den_bits=int(z.q).bit_length())

def main():
 out={'faces':[],'pencils':[]}
 for prec in (64,256,1024):h.require(fast_source('thue',prec)==h.source('thue',prec),'FLINT and original source agree')
 for n in (2,4,6,8,12,16):
  if any(x['N']==n for x in out['faces']):continue
  row=forcing_face(n);out['faces'].append(row);print('FACE',json.dumps(row),flush=True)
 for n in (2,4,6,8):
  for kind in ('pair','state','norm','cross'):
   if any(x['N']==n and x['kind']==kind for x in out['pencils']):continue
   print('START',n,kind,flush=True)
   out['pencils'].append(run(n,kind))
   out['checks']=h.CHECKS
   (Path(__file__).resolve().parents[1]/'output'/Path(__file__).with_suffix('.json').name).write_text(json.dumps(out,indent=2)+'\n')
 print('PASS',h.CHECKS,flush=True)
if __name__=='__main__':main()
