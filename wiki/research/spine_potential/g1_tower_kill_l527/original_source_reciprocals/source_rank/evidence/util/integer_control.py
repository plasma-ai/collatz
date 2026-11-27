"""Same polynomial pencil at actual ordinary integers; no finite realizer swap."""
import json
from pathlib import Path
from math import gcd,log2
from flint import fmpz_poly
import guarded_pair_lattice as g
h=g.h;here=Path(__file__).resolve().parents[1]/'output'
inp=json.loads((here/'paired_forcing.json').read_text())
out=[]
for n in (2,4):
 polys=[list(map(int,next(r for r in inp['pencils'] if r['N']==n and r['kind']==k)['polynomial'])) for k in ('pair','state')]
 for M in (1,5,7,27):
  vals=[int(fmpz_poly(c)(M)) for c in polys]
  div=gcd(*vals);relation=[vals[1]//div,-vals[0]//div]
  root=[relation[0]*x+relation[1]*y for x,y in zip(*polys)]
  h.require(any(root) and int(fmpz_poly(root)(M))==0,'permanent actual-integer root relation')
  h.require(not g.guarded(root)[0],'complete guard rejects actual root direction')
  for K in (128,512,2048):
   v=list(vals);cs=[list(x) for x in polys];e=min(map(h.v2,v))
   if h.v2(v[0])!=e:v.reverse();cs.reverse()
   modulus=1<<(K-e);rho=(v[1]>>e)*pow(v[0]>>e,-1,modulus)%modulus
   left,right,_=g.gauss([modulus,0],[-rho,1],cs)
   records=[]
   # This checks every vector in the declared strip, even where no vector is
   # root-free; it does not claim the strip is a complete cone optimization.
   for u in range(-3,4):
    for w in range(-3,4):
     if not(u or w):continue
     a=u*left[0]+w*right[0];b=u*left[1]+w*right[1]
     raw=[a*x+b*y for x,y in zip(*cs)];content=gcd(*raw)
     poly=[x//content for x in raw];value=int(fmpz_poly(poly)(M));norm=sum(map(abs,poly))
     h.require((a*v[0]+b*v[1])%(1<<K)==0,'actual integer congruence retained')
     if not value:
      h.require(not g.guarded(poly)[0],'no zero actual value is accepted by the guard')
      continue
     V=h.v2(value);degree=len(poly)-1
     while degree and not poly[degree]:degree-=1
     h.require((1<<V)<=abs(value)<=M**degree*norm,'exact original-integer ceiling')
     if degree:records.append((V-log2(norm))/degree)
   out.append(dict(N=n,M=M,K=K,maximum_finite_strip_gain=max(records),integer_ceiling=log2(M)))
cycles=[]
for multiplier,offset,seed,word in ((3,1,1,'10'),(3,-1,5,'110'),(5,1,1,'11000')):
 clock=0;odd=0;carry=0;actual=seed
 for letter in word:
  h.require(actual%2==int(letter),'control parity is the actual orbit word')
  if letter=='1':
   carry=multiplier*carry+offset*(1<<clock);odd+=1
   actual=(multiplier*actual+offset)//2
  else:actual//=2
  clock+=1
 h.require(actual==seed,'signed or quinary control closes its actual cycle')
 h.require((2**clock-multiplier**odd)*seed==carry,'cycle retains exact affine root')
 for n in (2,4):
  polys=[list(map(int,next(r for r in inp['pencils'] if r['N']==n and r['kind']==k)['polynomial'])) for k in ('pair','state')]
  values=[int(fmpz_poly(c)(seed)) for c in polys]
  root=[values[1]*x-values[0]*y for x,y in zip(*polys)]
  h.require(int(fmpz_poly(root)(seed))==0 and not g.guarded(root)[0],'cycle source relation is never a nonzero guard')
 cycles.append(dict(multiplier=multiplier,offset=offset,seed=seed,word=word))
print(json.dumps(dict(checks=h.CHECKS,rows=out,cycles=cycles),indent=2))
(here/'integer_control.json').write_text(json.dumps(dict(checks=h.CHECKS,rows=out,cycles=cycles),indent=2)+'\n')
