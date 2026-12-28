import json
from math import gcd,lcm,comb,isqrt
from functools import cache
from itertools import combinations
assert __debug__
raw=json.load(open('means9.json'))
V=[{int(n):v[j] for n,v in raw.items()} for j in (0,1)]
def explore(P):
 T=685000
 A,B=V
 W={i:((100-P)*v+P*B[i]+99)//100 for i,v in A.items()}
 high=sorted([n for n in A if W[n]>T],key=W.get,reverse=True)
 print('high',len(high))
 @cache
 def div(n):
  s={n}
  for k in range(2,isqrt(n)+1):
   if n%k==0:s.update([k,n//k])
  return s
 @cache
 def nxt(a,b):
  l=lcm(a,b)
  return sorted([c for c in div(l) if tri(a,b,c)],key=lambda t:-W.get(t,T))
 @cache
 def v3(x):
  return 0 if x%3 else 1+v3(x//3)
 def tri(i,j,k):
  return lcm(i,j)==lcm(i,k)==lcm(j,k) and not (i%2==0 and (i&-i)==(j&-j)==(k&-k))
 X={(n,):W[n] for n in high if W[n]*36>=28000000}
 for k in range(3,10):
  pairs=list(combinations(range(k-1),2))
  goal=(comb(k,2)*28000000+35)//36
  slack=goal-max(X.values())-(k-1)*T
  print(k,len(X),max(X.values()),slack,flush=True)
  assert slack>0
  Y={}
  for x,score in X.items():
   M=dict(zip(pairs,x));M.update({(j,i):q for (i,j),q in list(M.items())})
   for h in high:
    if score+(k-1)*W[h]<goal:break
    for i in range(k-1):
     new={i:h}
     order=sorted([j for j in range(k-1) if i!=j],key=lambda j:len(nxt(h,M[i,j])))
     def grow(t,v):
      if t==len(order):
       U={**M,**{(j,k-1):q for j,q in new.items()}}
       U.update({(k-1,j):q for j,q in new.items()})
       sig=[tuple(sorted(U[j,i] for i in range(k) if i!=j)) for j in range(k)]
       pi=sorted(range(k),key=lambda i:sig[i])
       key=tuple(U[pi[a],pi[b]] for a,b in combinations(range(k),2))
       Y[key]=v
       return
      j=order[t]
      for n in nxt(h,M[i,j]):
       w=W.get(n,T)
       if w>W[h]:continue
       if v+w+(len(order)-t-1)*W[h]<goal:break
       if all(tri(n,M[j,b],u) for b,u in new.items()):
        if v3(n):
         close=[b for b,u in new.items() if v3(u)==v3(n)==v3(M[j,b])]
         if any(v3(M[a,b])==v3(n) for a,b in combinations(close,2)): continue
        new[j]=n
        grow(t+1,v+w)
        del new[j]
     grow(0,score+W[h])
  X=Y
  if not X:print('empty',k);break
 return X

if __name__=='__main__':
 X=explore(16)
 print('9-point arrays',len(X),'joint orders',sorted(set(lcm(*x) for x in X)))
 A,B=V
 scores=[]
 for x in X:
    D=lcm(*x)
    assert D==1260
    assert (4*D+120)**2*1000>=167*(10*D)**2
    assert all(n in A and B[n]<=A[n] for n in x)
    scores.append(sum((833*A[n]+167*B[n]+999)//1000 for n in x))
 print('after spacing correction',max(scores,default=0))
 assert max(scores,default=0)<28000000
 print('PASS ordinary orbits at f*phi(m)>=4')
