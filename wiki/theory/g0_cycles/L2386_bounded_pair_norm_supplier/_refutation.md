---
name: theory/g0_cycles/L2386_bounded_pair_norm_supplier/_refutation
desc: "A bounded smooth-weight pair supplier fails on a primitive large-minimum coprime rational word. Argument and exact scope."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# theory/g0_cycles/L2386_bounded_pair_norm_supplier/_refutation

***

Take the primitive word

```text
(2,1,1,1,2,2,1,1,1,1,2,1,2,2,2,2,2,1,2,1,1,
 1,2,2,1,2,2,2,2,1,2,2,1,2,1,2,2,2,1,2,2).
```

Its totals are (41,65), Delta=q=420491770248316829, minimum
163501538409219679187/q>388, maximum 1774347281370148593565/q, and
reduced denominator q. Its fine-clock half length is 53. Replaying all
398242 unordered-phase and weight choices (53 choose 2, times 17^2)
gives minimum J_6(N(Gamma)) exactly one. Reversing the pair inverts the
weight and multiplies Gamma by a smooth scalar; the domain is closed
under that operation. Thus every ordered distinct pair is covered.
The equality S_0/2-S_1=-sqrt(6) attains the minimum.

The finite check uses integer coordinate numerators over q. If the weight
is p/d in lowest terms, its norm numerator is
(p*a_i-d*a_j)^2-6*(p*b_i-d*b_j)^2. Removing its powers of two and three
and dividing by q^2 computes J_6 exactly, because d is smooth and q is
prime to six. The evidence checks the entire stated finite set; all
rotations are already represented by the full phase set.
