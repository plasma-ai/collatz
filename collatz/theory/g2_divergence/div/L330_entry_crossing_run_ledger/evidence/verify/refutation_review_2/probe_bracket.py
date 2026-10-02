"""Probe: the bracket leg on 4 reference orbits accepts the false constant 3/4.
Show (3/4) M < S is false in general: any run whose points sit at the top of
their block (x = 2^{j+1}-1) has S/M -> 1/2 as j grows. And on real orbits
find the minimum S/M ratio over seeds < 2^20 to show 1/2 is approached."""
from fractions import Fraction
def v2(n): return (n & -n).bit_length() - 1
def syr(x):
    y = 3*x+1; v = v2(y); return y >> v
def orbit(s):
    p=[s]
    while p[-1]!=1: p.append(syr(p[-1]))
    return p
# single top-of-block point
for j in (5, 20, 60):
    x = 2**(j+1)-1
    print(f"x=2^{j+1}-1: S/M = {float(Fraction(1,x)/Fraction(1,2**j)):.6f}")
# real orbits: min S/M
best = (Fraction(1), None)
for s in range(3, 2**16, 2):
    p = orbit(s)
    S = sum(Fraction(1,x) for x in p)
    M = sum(Fraction(1, 2**(x.bit_length()-1)) for x in p)
    r = S/M
    if r < best[0]: best = (r, s)
print(f"min S/M over odd seeds < 2^16: {float(best[0]):.5f} at seed {best[1]} (3/4 constant would fail below 0.75)")
