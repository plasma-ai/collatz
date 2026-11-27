from core import *
import random,json
rng=random.Random(223)
cases=0;intcases=0
for a in [3,5]:
 for _ in range(80):
  K=rng.randrange(1,12);E=(a**K).bit_length()+rng.randrange(0,3)
  eps,T=balanced(K,E);D=(1<<E)-a**K;Z=gfp(eps,a);ident=forcing(Z,eps,a)
  nb=numerators([1]*K,eps,T,a,D)
  assert all(z*D<=D+(a-1)*n for z,n in zip(Z,nb))
  C=max(1<<e for e in eps)+a
  q=[(C*n+D-1)//D for n in nb];F=forcing(q,eps,a);assert min(F)>0
  sources=[F,[1]*K,[rng.randrange(1,6) for i in range(K)]]
  for f in sources:
   xnum=numerators(f,eps,T,a,D);integ=all(v%D==0 for v in xnum);intcases+=integ
   h,_=odometer([a*v for v in f],eps,a);assert (h==ident)==integ
   J=(a-1).bit_length();h,_=odometer([(1<<J)*v for v in f],eps,a);assert (h==ident)==integ
   if a==3 and f!=[1]*K:
    h,_=odometer([2*v for v in f],eps,a);assert (h==ident)==integ
    h2,_=odometer([2*v for v in h],eps,a);assert (h2==h)==integ
   cases+=1
print(json.dumps({'source_cases':cases,'integral_cases':intcases,'checks':'multiplier a, ceil(log2 a) doublings, and a=3 nonconstant one doubling'}))
