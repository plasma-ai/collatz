---
name: theory/models_computation/pair_trace/L6068_haar_mean_transfer/_refutation
desc: "Exact positive finite sum at height 4616 exceeds the ternary Haar mean."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/models_computation/pair_trace/L6068_haar_mean_transfer/_refutation

***

A word with P odd inputs has full ternary conductor 3^P and Haar
measure 3^(-P). Its weight is (3^P/2^t)^(3/2). Summing over length-t
words gives m^t, with m=(1+sqrt(3))/(2sqrt(2))<1, so the formal
ternary Green sum has mean 1/(1-m).

Its square is m^2=(2+sqrt(3))/4. The integer inequality
3*225^2<391^2 gives sqrt(3)<391/225, hence m<29/30 and
1/(1-m)<30.

Use rational lower edge weights e=3535/10000 and o=18371/10000.
Their comparisons with 2^(-3/2) and (3/2)^(3/2) follow respectively
from 8*3535^2<10000^2 and 8*18371^2<27*10000^2. Retain only
actual edges y->T(y) with both states in {1,...,4616}.

The checker starts v_0(x)=1. For j=0,...,127 it uses the exact
integer recurrence

```text
d_j=10000^j,
v_(j+1)(x)=d_(j+1)+sum_(y:T(y)=x,1<=y<=4616)w_y*v_j(y),
w_y=3535 if y even, 18371 if y odd.
```

Thus v_128(x)/10000^128 is exactly the sum of the lower-kernel
powers of depths 0 through 128. The checker verifies
sum_x v_128(x)>37*4616*10000^128 by integer arithmetic. The average
is approximately 37.83131, but that decimal is not used as evidence.
The full G includes every retained positive contribution, so its
integer average is greater than 37 and cannot be at most the Haar
mean, which is less than 30.

Every edge is an actual positive integer edge; composing edges retains
the whole incoming guard. No convergence assumption or source-length
cutoff is used as an exhaustive search. A larger universal constant is
not contradicted by this finite witness. The control p=5 has no
subcritical Haar multiplier for exponents above one, as explained in
[[theory/models_computation/pair_trace/L6066_green_source_flux/duality|the multiplier analysis]].
