---
name: theory/g0_cycles/L2682_fixed_active_core_weights/_refutation
desc: "Exact physical macro words and two ordinary paths give incompatible inequalities for any fixed active-center weights."
tags: []
sources: []
created: 2026-10-27T09:28:50Z
updated: 2026-10-27T09:28:50Z
---

# theory/g0_cycles/L2682_fixed_active_core_weights/_refutation

***

The paired physical exponent words, applied respectively to (8Y+1,Y), are

```text
A: (2,1,2,1,2,3,1,3,1,1,2,1), (1,1,1,1,1,2,2,1,1,1,1,1),
B: (2,1,2,1,3,1,1,3,4,1),     (1,1,1,1,2,2,1,2,1,1).
```

Their endpoints are (A(Y),8A(Y)+1) and (B(Y),8B(Y)+1). A literal ordinary
path means every physical value is a positive odd integer and every exponent
is the exact valuation of 3x+1. This is stronger than merely obtaining an
integer affine endpoint.

The ordinary paths

```text
1339708014623 --B--> 1207098671807 --A--> 4894269754367,
2187093607103 --A--> 8867730817055 --B--> 7989969436895
```

satisfy every physical exponent and have positive integral W,Z at all three
macro phases. Direct evaluation, retained in the executable evidence, gives

```text
core(Z(B(1339708014623)))/core(W(1339708014623))
    =6401338685/460449107,
core(W(A(2187093607103)))/core(Z(2187093607103))
    =1523891285/2577406331.
```

The product of these two rational numbers exceeds one. The asserted
inequalities would require their product, multiplied by
(c_A/c_B)(c_B/c_A)=1, to be at most one. This is a contradiction.

For the first path the complete pairs (core(W),core(Z)) are

```text
(460449107,1862422076761123),
(460449107,6401338685),
(110240027418433,6401338685).
```

Consequently the unweighted product core(W)core(Z) decreases on B but
increases on the following A edge. Paying one reset is insufficient for
an all-edge descent. Neither finite path is asserted to be a closed cycle.
