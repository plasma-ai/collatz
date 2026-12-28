"""Rebuild K's cost table. Prove uniform bounds used in LiftCheck by finite intervals."""
from signK import A
from pathlib import Path
import struct
assert __debug__ and max(A)==15000000 and A[0]==15000000
assert sum(A[:-1])<595000*40000
assert all(a>=b for a,b in zip(A,A[1:]))
Path('capsL.bin').write_bytes(struct.pack('<40001i',*A))
assert 9*(595000*155+28000000)<7000000*155
assert 9*29*(595000*155+15000000)<28*7000000*155
def bound(t):
    # shifts in [0,1/2] by reflection, including endpoints.
    # Return separately with and without a possible collision.
    B=1000
    v=w=0
    for j in range(B//2):
        s=sum(A[80000*min(i*B+j,(t-i)*B-j-1)//(t*B)] for i in range(t))
        v=max(v,s)
        w=max(w,s+(13000000 if j==0 else 0))
    return ((v+t-1)//t,(w+t-1)//t)
V={t:bound(t) for t in range(25,155)}
a=max((v,t) for t,(v,w) in V.items())
b=max((v,t) for t,(v,w) in V.items() if t>=29)
c=max((w,t) for t,(v,w) in V.items() if t>=62)
assert 9*a[0]<7000000 and 9*29*b[0]<28*7000000 and 9*c[0]<7000000
print('noncollision 25..154, 29..154 and unrestricted 62..154',a,b,c)
print('PASS')
