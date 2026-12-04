---
name: theory/g0_cycles/L2714_proximity_signed_return_supplier/_refutation
desc: "Full integer U, source values above one and the exact relative proximity bound do not force a repeated signed state."
tags: []
sources: []
created: 2026-10-28T02:53:09Z
updated: 2026-10-28T02:53:09Z
---

# theory/g0_cycles/L2714_proximity_signed_return_supplier/_refutation

***

Take the exact physical word

```text
(1,2,1,1,1,1,1,1,1,3,1,2,1,1,3,2,1,2,4,2).
```

Its (t,a) is (10,16), D=6487, M=124585, reduced denominator
499 and minimum 4513/499>1. Its first-half coordinates are

```text
h=(-3,-3,-3,-3,-3,-1,0,0,1,4),
U=(-3,-1,1,5,11,5,4,6,9,13).
```

The second half negates both arrays. All twenty pairs are distinct.
The word is primitive and all U are integers. Direct reconstruction
from rotated cyclic numerators gives

```text
max_i abs(U_i)/S_i = 998/28311 < 6487/124585 = D/M.
```

The exact evidence checks the full word and every phase, including
primitivity, the reduced denominator and the minimum. The source
lacks ordinary unit S. Hence the witness refutes only the stated
proximity/full-U/size relaxation. It does not refute a supplier that
uses both ordinary planes and global leastness.

For context, the proximity bound itself holds for every positive
rational unit source. If Pi1 and Pi2 are the two half products of
1+1/(3x), then Pi1*Pi2=(2^a/3^t)^2 and
Q/P=(3^t/2^a)*Pi1. Since both products exceed one, writing
r=2^a/3^t gives 1/r<Q/P<r. Consequently
abs(P-Q)/(P+Q)<(r-1)/(r+1)=D/M. This is a necessary
bound, not a source-conditioned return theorem.
