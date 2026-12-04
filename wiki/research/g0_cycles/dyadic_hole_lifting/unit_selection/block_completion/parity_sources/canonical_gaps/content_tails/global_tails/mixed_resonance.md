---
name: research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/content_tails/global_tails/mixed_resonance
desc: "The exact two-cluster closing-defect inequality and why existing separation inputs leave an intermediate-height gap."
tags: []
sources: []
created: 2026-10-27T23:10:00Z
updated: 2026-10-27T23:10:00Z
---

# research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/content_tails/global_tails/mixed_resonance

***

Use [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/content_tails/global_tails/conventions|the literal PS law, canonical recipes, actual normalization and retained-constant conventions]]. Every probabilistic statement includes recipe realization in its event; no conditioning on actual heights or branches preserves the product law.

The proof uses [[theory/g0_cycles/L8561_actual_canonical_prime_tails/_index|L8561 supplies its stated input]], [[theory/g0_cycles/L8568_mixed_window_gap_decay/_index|L8568 supplies its stated input]].

For climb and descent windows X,Y with first active labels x,y, write

    R_X=a+U*b,       U=P_(x,y),       Uv=rho/U.

a,b include the actual normalizing units. A distinct close gap has R_X!=0
and the retained-constant estimate |R_X|<=2^(2W+15-H). The exact
complementary-arc identity is

    Uv*R_X=Uv*a+rho*b=(Uv*a+b)-delta*b.                    (M1)

For b!=0, tau=1+Uv*a/b therefore satisfies

    |tau-delta| <= |Uv|*2^(2W+15-H)/|b|.                  (M2)

The local coefficient height is O(W+lambda), where lambda is bounded by
|s1-s2| ln 2+|t1-t2| ln 3. The peak arc may have Theta(K) rows; the valley
arc has O(H-h+W+1). After fixing label blocks and height recipes, complete
block products are deterministic. Local leading sums acquire no fresh entropy
from unexposed long complete blocks.

Attempts and exact outcomes:

* **Group two S-unit clusters before separation.** LF3 costs
  O((W+lambda+1)log(K+2)). The qualified S-unit theorem costs epsilon times
  the projective exponent diameter, possibly Theta(K). Grouping does not
  reduce that diameter: primitive coordinates still contain U. An additive
  loss O(W+lambda+log K), or sufficient separation of this actual sparse
  ratio set, is unproved here, not disproved. The finite selected W=6 tests
  have relative leading losses up to about 30.33 bits; this proves no such
  uniform inequality.
* **Use the short valley arc.** M1 repairs the algebra and exposes a small
  rational target approximating the closing defect. LF3 now has log(H+12),
  but the available forcing is h, not H. This yields MX's low-height
  range; the medium range still needs M2 to be excluded.
* **Use the polynomial number of ratios.** This removes coefficient entropy
  but does not bound the probability of one deterministic resonance. A
  union bound still needs that input. Varying K and invoking density alone
  also fails: arbitrarily small-total-measure open intervals can cover any
  specified countable dense orbit. A quantitative avoidance theorem for
  these particular targets would be additional mathematics, absent here.

Post-mortem: M remains an arithmetic separation problem involving short
canonical sums and a long closing unit. The internal-cylinder repair in L8561
removes a different cost from future forcing estimates. Polynomial recipe
count by itself is not arithmetic separation.

## Effect of global branch truncation

L8561 makes the local ratio height becomes
O(W+log K), not O(log K). Complete-block products are still deterministic
once endpoint blocks are fixed. LF3 still loses O((W+log K)log K) on the
peak arc, while the short-arc identity still contains delta. In the middle
range it gives neither separation of tau from delta nor randomization of tau.
The missing input remains M2. A polynomial number of candidate branches is
not an arithmetic lower bound.

## Next arithmetic input

A sufficient repair is an additive separation loss O(W+lambda+log K), or a quantitative avoidance theorem for the actual sparse ratios tau and closing defects delta. Neither is proved or refuted by the finite tests. A count of recipes and a dense parameter orbit supply neither statement.
