from core import *
from height_prefix import sieve
import subprocess,json,random
HERE=Path(__file__).parent

def brute(eps,H,U,a,c):
 out=[]
 for t in range(1,U+1,2):
  x=t
  for e in eps:
   s=(x&-x).bit_length()-1
   if s>H:break
   z=a*x+c*(1<<s)
   if z<=0 or z%(1<<e):break
   x=z>>e
   if x>U:break
  else:out.append(t)
 return out

def cpp(eps,H,U,a,c):
 inp=f'{a} {c} {H} {len(eps)}\n'+' '.join(map(str,eps))+'\n'+' '.join([str(U)]*(len(eps)+1))+'\n'
 return json.loads(subprocess.run([str(HERE/'height_tree')],input=inp,text=True,capture_output=True,check=True).stdout)
rng=random.Random(51601);n=0
for a,c in [(3,1),(3,5),(3,59),(5,1)]:
 for H in range(5):
  for _ in range(15):
   e=[rng.randrange(1,4) for i in range(rng.randrange(1,12))];U=rng.randrange(20,1500)
   b=brute(e,H,U,a,c);z=cpp(e,H,U,a,c)
   assert len(b)==z['survivors'],(a,c,H,e,U,b,z)
   assert (min(b) if b else 0)==z['first'] or (z['first'] in b if b else z['first']==0)
   n+=1
# Exact closed physical controls, with negative forcing replayed in their own domain.
controls=[]
for a,c,start in [(3,1,1),(3,-1,5),(3,-1,17),(5,1,13),(5,1,17),(3,5,19),(3,5,23),(3,5,187),(3,59,217)]:
 y=start;e=[];ys=[]
 while not ys or y!=start:
  assert len(ys)<1000
  ys.append(y);v=a*y+c;s=(v&-v).bit_length()-1;e.append(s);y=v>>s
 K,E=len(e),sum(e);ee,eps,T,s=normalize(e,K,E);shift=next(i for i in range(K) if e[i:]+e[:i]==ee)
 yy=ys[shift:]+ys[:shift];xx=[(1<<v)*y for v,y in zip(s,yy)]
 assert all((a*xx[i]+c*(xx[i]&-xx[i]))==(1<<eps[i])*xx[(i+1)%K] for i in range(K))
 assert all(((xx[i]&-xx[i]).bit_length()-1)==s[i] for i in range(K))
 returned=None
 if (1<<E)>a**K:
  Z=gfp(eps,a);target=forcing(Z,eps,a);F=[c*(1<<v) for v in s]
  h,_=odometer(F,eps,a)
  for _ in range((a-1).bit_length()):h,_=odometer([2*v for v in h],eps,a)
  assert h==target;returned=True
  if a==3 and F!=[1]*K:
   h1,_=odometer([2*v for v in F],eps,a);h2,_=odometer([2*v for v in h1],eps,a)
   assert h1==h2==target
 controls.append({'a':a,'c':c,'start':start,'K':K,'E':E,'H':max(s),'Dsign':((1<<E)>a**K)-((1<<E)<a**K),'all_lowbit_rows':True,'uniform_depth_returns':returned})
print(json.dumps({'brute_comparisons':n,'controls':controls}))
