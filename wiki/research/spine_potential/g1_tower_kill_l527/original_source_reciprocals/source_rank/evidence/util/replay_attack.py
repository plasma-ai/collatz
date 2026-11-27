"""Fresh exact replay: literal word source, primitive values and Sturm guard."""
import sys,json
from pathlib import Path
from math import gcd
from fractions import Fraction as F
from flint import fmpz,fmpz_poly
import paired_forcing as p
import guarded_pair_lattice as g
h=p.h
here=Path(__file__).resolve().parents[1]/'output'

def literal_source(precision):
 mod=fmpz(2)**precision
 # x after 1110 is (27*x+19)/16.
 a=fmpz(19);odds=3;clock=4;k=0
 while clock<precision:
  d=7+5*k+(k.bit_count()%2);m=5+k
  a=(pow(fmpz(3),d,mod)*a+(fmpz(2)**clock)*(fmpz(3)**d-fmpz(2)**d))%mod
  odds+=d;clock+=d+1
  c=23*(fmpz(32)**m-fmpz(27)**m)//5
  a=(pow(fmpz(27),m,mod)*a+(fmpz(2)**clock)*c)%mod
  odds+=3*m;clock+=5*m;k+=1
 return int(-a*pow(fmpz(3),-odds,mod)%mod)

def entries(n,kind,start):
 u,a,b,forcing=p.setup(4*(start+2*n)+4)
 out=[]
 for j in range(start+2*n):
  if kind=='pair':z=u[j]
  elif kind=='state':z=[x*h.r**(-h.eps('thue',j)) for x in u[j]]
  elif kind=='norm':z=p.add(p.mul(p.add(u[j],[b[j]]),p.add(u[j],[b[j]])),[-a[j]**2])
  else:
   k=2*j
   z=p.add(p.mul(p.add(u[k],[b[k]]),p.add(u[k+1],[b[k+1]])),[a[k]*a[k+1]])
  out.append(z)
 return out

out=[]
data=json.loads((here/'paired_forcing.json').read_text())
for row in data['pencils']:
 cs=list(map(int,row['polynomial']));n=row['N'];start=row['start']
 h.require(gcd(*cs)==1,'full primitive coefficient content')
 precision=row['V']+109
 xi=literal_source(precision)
 h.require(xi==p.fast_source('thue',precision)[0],'literal entire shortcut word gives same original source')
 ev=g.evalmod(cs,fmpz(xi),fmpz(2)**precision)
 h.require(ev and h.v2(ev)==row['V'],'fresh exact source valuation at independent precision')
 h.require(sum(map(abs,cs)).bit_length()==row['norm_bits'],'full original coefficient norm')
 # Ratios between literal determinants and the claimed primitive polynomial
 # must agree at three fresh points; algebraic exact divisions in the producer
 # are the full coefficient certificate, not these evaluation diagnostics.
 seq=entries(n,row['kind'],start);ratios=[]
 for x in (2,3,5):
  d=h.exact_det([[p.val(seq[start+i+j],F(x)) for j in range(n)] for i in range(n)])
  ratios.append(d/F(int(fmpz_poly(cs)(x))))
 h.require(ratios[0]==ratios[1]==ratios[2]>0,'fresh literal determinant ratios')
 h.require(g.guarded(cs)[0],'exact nonnegative-real root exclusion')
 out.append(dict(N=n,kind=row['kind'],V=row['V'],literal_precision=precision))
 print('PENCIL',n,row['kind'],'ok',flush=True)
ldata=json.loads((here/'guarded_pair_lattice.json').read_text())['rows']
ext=here/'guarded_pair_extension.json'
if ext.exists():ldata.append(json.loads(ext.read_text()))
for row in ldata:
 n=row['N'];best=row['best'];cs=list(map(int,best['polynomial']));a,b=map(int,best['coordinates']);full=int(best['full_content'])
 bases=[next(r for r in data['pencils'] if r['N']==n and r['kind']==kind) for kind in ('pair','state')]
 if bases[0]['V']>bases[1]['V']:bases.reverse()
 raw=[a*x+b*y for x,y in zip(*[list(map(int,r['polynomial'])) for r in bases])]
 h.require(gcd(*raw)==full,'signed pair full content reconstructed')
 h.require(cs==[x//full for x in raw] or cs==[-x//full for x in raw],'signed output is exact original pair')
 h.require(gcd(*cs)==1 and g.guarded(cs)[0],'primitive signed output and complete root guard')
 prec=best['V']+109;xi=literal_source(prec)
 h.require(xi==p.fast_source('thue',prec)[0],'signed pair uses original shortcut source')
 ev=g.evalmod(cs,fmpz(xi),fmpz(2)**prec)
 h.require(ev and h.v2(ev)==best['V'],'signed actual value is exact at larger precision')
 h.require(sum(map(abs,cs)).bit_length()==best['norm_bits'],'signed full norm')
 print('SIGNED',n,row['contact'],'ok',flush=True)
# All-order guard constants are rational inequalities, not numerical samples.
Q=p.Q
h.require(Q>1000,'paired Gaussian curvature')
for c in (Q*F(35,64)**2, F(4,9)*Q*F(35,64)**2,Q**2*F(35,64)**4/16,Q**8*F(35,64)**4/25):
 h.require(c>6,'uniform curvature for every positive original source')
h.require(p.alpha*h.c1+h.r*h.c1*h.z1 < 35/h.bank,'uniform paired forcing domination')
# Exact Sturm negative controls prevent a vacuous positivity check.
for cs in ([1,1], [1,0,1], [-1,1], [-4,0,1], [1,-2,1]):
 h.require(g.guarded(cs)[0]==(cs in ([1,1],[1,0,1])),'Sturm positive-root negative control')
(here/'replay_attack.json').write_text(json.dumps(dict(checks=h.CHECKS,pencils=len(out),signed=len(ldata),literal_word_source=True),indent=2)+'\n')
print('PASS',h.CHECKS,flush=True)
