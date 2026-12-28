"""Verify the proposed trigonometric upper bound, in units of 10^-9."""
from signK import A
from fourM import roots,load,Q
from struct import unpack
from pathlib import Path
assert __debug__
a=load('poly')
assert len(a)==513 and sum(map(abs,a))<19*10**9 and max(map(abs,a))<1100000000
c=roots(80000)
assert tuple(c)==unpack('<80000q',Path('cosM.bin').read_bytes())
curv=sum(abs(x)*i*i for i,x in enumerate(a))
assert 2*sum(map(abs,a))<Q
assert 62832**2*curv<8*80000**2*10000**2*25000
worst=(10**20,)
for i in range(40001):
    y=sum(x*c[i*h%80000] for h,x in enumerate(a))//Q-1
    v=y-1000*A[max(0,i-1)]
    worst=min(worst,(v,i))
print('grid lower margin in billionths and node',*worst,'curvature allowance 25000')
assert worst[0]>25000
print('PASS')
