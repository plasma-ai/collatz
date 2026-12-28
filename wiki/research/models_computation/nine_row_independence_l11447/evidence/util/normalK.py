"""Capped ordinary costs and small order patterns using J's enumeration."""
from means9 import make,orders
from math import gcd
import orders9 as old
import inspect
assert __debug__
A,_=make()
A=[min(15000000,t) for t in A]
assert sum(A[:-1])<595000*40000 and 595000*610+15000000<620000*610
W=old.V[0]
assert sorted(W)==orders()
for n in W:
    # Old upper means only get smaller. No recomputation needed below the tail.
    if W[n]<=620000:continue
    s=k=0
    for i in range(1,n//2+1):
        if gcd(n,i)==1:s+=A[80000*i//n];k+=1
    W[n]=min(W[n],(s+k-1)//k)
print('integral numerator',sum(A[:-1]),'maximum',max((v,n) for n,v in W.items()),flush=True)
# J uses 685000 as a default, here change just that parameter.
src=inspect.getsource(old.explore)
assert src.count('T=685000')==1
exec(src.replace('T=685000','T=620000'),old.__dict__)
assert not old.explore(0)
print('PASS ordinary')
