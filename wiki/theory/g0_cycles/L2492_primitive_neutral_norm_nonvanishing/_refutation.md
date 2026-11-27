---
name: theory/g0_cycles/L2492_primitive_neutral_norm_nonvanishing/_refutation
desc: >-
  Argument for L2492, with its hypotheses and limitations explicit.
tags: []
sources: []
created: 2026-10-27T12:01:00Z
updated: 2026-10-27T12:01:00Z
---

# theory/g0_cycles/L2492_primitive_neutral_norm_nonvanishing/_refutation

***

Concatenate twelve blocks, using (3,1,1) at block positions
0,1,4,7,8 and (2,2,1) elsewhere. The retained word has

```text
K=36, E=60, g=12, k=3, e=5, u=-1, v=2,
D=1002826869309847855,
N=8177133791308672307,
gcd(N,D)=833521, q=1203121300255,
min y=3829271884457/1203121300255>1.
```

Every nonzero rotation differs from the word. In T the relations are
t^3=2z and z^12=1. Set S(z)=sum_(j=0)^11 z^j and
B(z)=1+z+z^4+z^7+z^8. Reduction of the normalized P gives coefficients
S,S+B,S in the t basis. Both S and B vanish on primitive twelfth roots
of unity: B is the sum of the triangle 1+z^4+z^8 and the pair z+z^7.
Equivalently, both are divisible by Phi_12(z)=z^4-z^2+1. Therefore
P vanishes on that entire component, so its multiplication determinant
is zero. The exact rank-thirty-six matrix gives the same result.

The denominator sectors Phi_d(32,27), d=1,2,3,4,6,12, are
5,59,2617,1753,889,833521. The numerator is coprime to the first five
and divisible by the last. In particular N=2 modulo five already
rejects integrality. A zero global norm loses this distinction; the
source is not an integer-cycle counterexample.
