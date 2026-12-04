---
name: theory/models_computation/L9924_paired_reserve_counterexample/_proof
title: "A native failure of the signed paired reserve: proof"
desc: "The 149-term finite-fit reserve fails at core 541 to 203 with deficit 11; the finite test stated in L9917 holds."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T02:54:22Z
---

# A native failure of the signed paired reserve: proof

***

Let F be the exact rational formula in
[[theory/models_computation/L9917_paired_odd_core_finite_reserve/_index|L9917]],
whose coefficients and feature definitions are retained with its research
owner. Its natural lower bound and its finite payment statement are not
being negated.

At m=541 the complete odd/even run is computed without a relaxed domain:

```text
541+1=2*271, E(541)=3*271-1=812=4*203,
U(541)=203, k=1, a=2, w=3.
F(541)=768, F(203)=776, F(541)-F(203)-3=-11.
```

The last line is an exact evaluation of the 149 rational coefficients,
the literal canonical ternary state, both actual profiles, the positive
part and the final integer ceiling. The retained evidence recomputes it;
no numerical optimizer or rounded coefficient is used. The canonical
terminal states q(1082) and q(406) are 355 and 196.

The actual full path and lifted rank values are

```text
1082 -> 541 -> 812 -> 406 -> 203,
769, 779, 778, 777, 729.
```

Thus the normalized even reserve has S(1082)=769 while its compressed
payment requires S(812)+k+1=780. Equivalently the first native edge
1082->541 increases the lifted rank. Every source on this path is a
positive ternary unit and no halt occurs prematurely.

The evidence checks each odd unit from 513 through 539 and finds no
earlier failure. Every odd unit from 5 through 511 is among L9917's
retained paying inputs. Hence 541 is the least failing odd-unit source.
The 32 declared creation inputs m=2^k*u-1, with k in
{5,9,13,21,33,48,64,100} and u in {1,3,5,9,11,13}, restricted to units,
give exactly five failures:

| k | u | F(m)-F(U(m))-w(m) |
| --- | --- | --- |
| 9 | 13 | -13 |
| 13 | 1 | -84 |
| 13 | 13 | -66 |
| 21 | 13 | -118 |
| 33 | 13 | -52 |

These failures concern one coefficient list. They do not exclude every
signed paired-profile formula. The bound F(m)=O(bitlen(2m)^2) in L9917
remains proved. No uniform expansion F(m)=bitlen(2m)^2+O(bitlen(m)) is
inferred from sampled medians or a few small changes under digit edits.
The formula contains a positive k^2 term, and cancellation with its other
terms would require a separate estimate.

The exact signed and quinary control cycles are retained in the same
evidence owner. The native counterexample here is already sufficient:
no probabilistic input, independent endpoint realization, or control-map
analogy enters its deduction.
