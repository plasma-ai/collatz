"""Rebuild the cost table and check the uniform tail bounds."""
from signK import A


assert __debug__ and max(A)==15000000 and A[0]==15000000
assert sum(A[:-1])<595000*40000 and all(x>=y for x,y in zip(A,A[1:]))

def bound(t):
    # Include a possible collision at shift zero. Reflection halves the range.
    B=400
    v=0
    for j in range(B//2):
        s=sum(A[80000*min(i*B+j,(t-i)*B-j-1)//(t*B)] for i in range(t))
        v=max(v,s+(13000000 if j==0 else 0))
    return (v+t-1)//t
V={t:bound(t) for t in range(62,251)}
a=max((v,t) for t,v in V.items())
b=max((v,t) for t,v in V.items() if t>=121)
print('upper peaks',a,b,flush=True)
assert a[0]*9<7000000
assert max(b[0],595000+28000000//250)*1042**2*9<7000000*1000**2
print('PASS')
