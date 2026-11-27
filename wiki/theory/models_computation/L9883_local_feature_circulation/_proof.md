---
name: theory/models_computation/L9883_local_feature_circulation/_proof
desc: "Author-recorded argument, with exact scope and remaining limitations."
tags: []
sources: []
created: 2026-10-28T04:00:00Z
updated: 2026-10-28T04:25:28Z
---

# theory/models_computation/L9883_local_feature_circulation/_proof

***

Write E for the halted unit
edges: n>1, 3 does not divide n, and T(n)=n/2 for even n or (3n+1)/2 for odd
n. The explicit machine starts at pair (0,0); breadth-first discovery visits
digits 0,1,2 in that order. An edge (s,d) has index 3s+d.

The literal segments

```text
1097 -> 1646 -> 823 -> 1235 -> 1853,
22082 -> 11041 -> 16562
```

have equal endpoint f values (79,11,0,1,0) and (33,15,1,0,2), respectively.
Every integer shown is an active ternary unit. Any function or tuple of f
has equal endpoint values, contrary to strict descent along either path.

For the stronger additive extension, `evidence/assets/circulation.json`
contains 579 distinct sources n<=7874 and positive integer weights w_n.
The exact checker establishes the two identities

```text
sum_n w_n (1_[f(n)=z] - 1_[f(T(n))=z]) = 0   for every occurring z,
sum_n w_n (C_D(n)-C_D(T(n))) = 0.
```

The first identity cancels every arbitrary Phi_i, since only finitely many
feature values occur. The second cancels every fixed linear readout a_i.
Thus the weighted sum of the proposed coordinate drops is the zero vector.
A positive finite combination of lexicographically positive real vectors
is lexicographically positive: choose the earliest coordinate which is the
first nonzero coordinate of any summand. All earlier coordinates vanish,
and that coordinate has at least one strictly positive contribution and
no negative contribution. This contradicts the zero sum. The argument
does not assume a common scalar margin or a global lower bound.

For additional finite scope, the retained pattern returns preserve f and
the complete contiguous k-block count vector for k=1,2,3. At k=1 the
path is 161,242,121,182,91,137,206,103,155,233, with words 12222 and
22122 at its endpoints. The k=2 and k=3 literal segments are retained as
inputs and replayed, not inferred from a search flag.

The eight-digit word 22222222 resets every one of the 20916 states to 41.
This independently checked table property is used by the subsequent native
tail constructions.

The exact positive 3x-1 cycles through 5 and 17 and the 5x+1 cycles through
13 and 17 also obstruct every global strict rank. The control check uses
the multiplier's own unit condition and never discards quinary cycle
points merely because they are multiples of three.
