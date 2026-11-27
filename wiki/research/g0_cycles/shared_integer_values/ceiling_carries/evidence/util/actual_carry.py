from core import *
import json,subprocess,time
HERE=Path(__file__).parent
K,E=47468,75235;eps,T=balanced(K,E)
f=[1+int(i in (1,5,6,11)) for i in range(K)]
Z=orbit(2122153487,eps)[:-1];assert orbit(2122153487,eps)[-1]==Z[0]
iota=forcing(Z,eps);assert all(0<=h<(1<<e) for h,e in zip(iota,eps))
h=f;out=[];qs=[]
for j in range(1,3):
 inp=f'{K}\n'+' '.join(map(str,eps))+'\n'+' '.join(str(2*v) for v in h)+'\n'
 r=json.loads(subprocess.run([str(HERE/'legal_sweep')],input=inp,text=True,capture_output=True,check=True).stdout)
 hh,u=r['h'],r['u'];q=forcing(u,eps);qs.append(q)
 assert u[0]=={1:2062824779,2:2113303175}[j]
 if j==2:assert min(w-v for v,w in zip(h,hh))==-3 and max(w-v for v,w in zip(h,hh))==3
 assert q==[2*v-w for v,w in zip(h,hh)]
 assert all(0<=w<(1<<e) for w,e in zip(hh,eps))
 low=lambda z:z&-z
 out.append({'carry':j,'stable_equals_identity':hh==iota,'stable_identity_differences':sum(v!=w for v,w in zip(hh,iota)),
 'difference_forcing_min':min(w-v for v,w in zip(h,hh)),
 'difference_forcing_max':max(w-v for v,w in zip(h,hh)),
 'odometer_lowbit_failures':sum(qi!=low(ui) or ui<=0 for qi,ui in zip(q,u)),
 'odometer_forcing_values':sorted(set(q)),
 'first_bad_lowbit':next(({'phase':i,'u':u[i],'forcing':q[i],'lowbit':low(u[i])} for i in range(K) if q[i]!=low(u[i]) or u[i]<=0),None)})
 h=hh
 print(json.dumps(out[-1]),flush=True)
print(json.dumps({'carries':out,'binary_sites':eps.count(1)}))

# Every unmarked row has f_i=1, so positivity of f-a*q1-b*q2
# imposes a*q1_i+b*q2_i<=0 for integer a,b.
from itertools import combinations
pairs={tuple((qs[0][i],qs[1][i])):i for i in range(K) if f[i]==1}
proof=None
for v,w,t in combinations(pairs,3):
 det=lambda p,q:p[0]*q[1]-p[1]*q[0]
 lam=[det(w,t),det(t,v),det(v,w)]
 if all(x<0 for x in lam):lam=[-x for x in lam]
 if all(x>0 for x in lam):
  assert all(sum(lam[j]*p[k] for j,p in enumerate((v,w,t)))==0 for k in range(2))
  proof={'rows':[pairs[p] for p in (v,w,t)],'pairs':[v,w,t],'weights':lam};break
print(json.dumps({'two_carry_positive_remainder_cone':proof,'distinct_unmarked_pairs':len(pairs)}))

expected={(2-v,2*v-w) for v in range(4) for w in range(4)}
assert set(pairs)==expected
print(json.dumps({'full_unmarked_pair_grid':True,
 'forcing_test_rows':[{'phase':pairs[p],'q1':p[0],'q2':p[1]} for p in [(2,0),(2,-1),(2,-2),(0,1)]]}))
