---
name: theory/g0_cycles/L2506_two_doubling_canonicalization/_proof
desc: >-
  Argument and exact scope for L2506.
tags: []
sources: []
created: 2026-10-27T17:23:50Z
updated: 2026-10-27T17:23:50Z
---

# theory/g0_cycles/L2506_two_doubling_canonicalization/_proof

***

The inverse of M is entrywise positive, by the explicit inverse in
[[theory/g0_cycles/L2494_balanced_closure_stabilization/_index|L2494]].
Put a=M^(-1)1, b=M^(-1)(p-1) and x=M^(-1)f.
For every stable quotient z, inverse positivity gives

```text
0<=z<=b<=3a<=3x,
```

because p_i-1<=3 and f_i>=1. Thus for s>=3 the starting quotient
s*x lies above every stable representative in its coset. L2494
characterizes stabilization as the greatest stable representative
below its starting quotient, so it is now greatest in the whole coset.
The batch identity sigma(2*sigma(f))=sigma(2f) shows that iterated
stabilized doubling has the same states sigma(2^t f); 2^t>=3 for t>=2.

For sharpness use epsilon=(2,2,1) and f=(1,1,1). These are the
normalized data of the primitive unit word (1,2,2), of minimum 23/5.
Direct stabilization gives sigma(2f)=(2,3,0). The stable forcing
(3,3,1) belongs to the same quotient coset and has quotient larger
by (5,4,3), since M*(5,4,3)=(1,0,1). It is the greatest representative:
starting above the whole stable box and stabilizing gives precisely
(3,3,1), as the exact evidence verifies. For sharpness, the existence
of this larger stable representative already suffices. Thus one
doubling need not be canonical, whereas two always suffice.
