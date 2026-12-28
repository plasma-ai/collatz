"""Exact integer comparisons for the optional smaller cutoff in I."""
from math import prod,factorial
assert __debug__
b=[2,450]
for k in range(4,8):
    b.append(255**(k-1)*prod(b))
for r in range(3,7):
    assert (9-r)**r<=b[r-2]
assert (1584-6)**6<=b[4]
M=sum(b[1:])
assert M>1584
assert 8*M*M>7*23660605369569462068576431187798758200975150**2
assert 8*M*M>(4*1575+2)*1575**2
assert 2*M*(2*M+1584)<12*M*M-1-1584
print("M",M)
print("digits of M",len(str(M)))
print("exponent of 9 in the bound before expanding 8!",8*M*M)
