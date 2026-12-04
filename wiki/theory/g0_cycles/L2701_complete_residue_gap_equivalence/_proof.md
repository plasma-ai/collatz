---
name: theory/g0_cycles/L2701_complete_residue_gap_equivalence/_proof
desc: "An explicit residue of a nonintegral gap and the exponent-one argument for source integrality."
tags: []
sources: []
created: 2026-10-27T21:55:03Z
updated: 2026-10-27T21:55:03Z
---

# theory/g0_cycles/L2701_complete_residue_gap_equivalence/_proof

***

For integer d>=0 its least nonnegative residue modulo 2^b is at most d.
Conversely write d=N/f in lowest terms with f>1 odd, and choose 2^b>N.
There is a unique k in {0,...,f-1} with N+k*2^b divisible by f. Since
f does not divide N, k is nonzero. The integer

```text
r_b=(N+k*2^b)/f
```

lies between zero and 2^b, represents d modulo 2^b, and exceeds d.
This proves the first equivalence.

Every rational unit source phase has odd reduced denominator. If every
phase difference is an integer, write x_i=c+n_i with n_i integral.
At an exponent-one edge the source recurrence reads

```text
2*(c+n_(i+1))=3*(c+n_i)+1,
c=2*n_(i+1)-3*n_i-1 in Z.
```

All phases are then ordinary. Conversely ordinary phases have integral
differences. Thus a nonordinary source with an exponent-one edge has a
nonintegral phase gap; order its endpoints to make the gap positive and
apply the first equivalence. When the exponent mean is below two, some
positive exponent must be one.

On the full-U domain the remaining conductor condition is ordinary S,
so this test simply detects its failure. A theorem forcing such a gap
from an admitted ordinary source would already exclude that source.
The result diagnoses this complete-residue repair and places no general
restriction on other uses of dyadic cylinders.
