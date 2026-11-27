---
name: theory/g0_cycles/unit_support/L7854_balanced_source_finite_completion
desc: |
  A product-balanced multiset from one ordinary orbit has an exact thirteen-pair completion closure.
tags: []
sources: []
id: L7854
statement: |
  The eight literal 3x+1 edges consisting of 65->49, two copies of
  7->11->17->13, and 13->5 all occur on the positive ordinary orbit of 65.
  Their input and successor products both equal 1447891445, their total
  2-adic exponent is 13, and their input and successor multisets differ.
  Starting from their pair parameters 3n together with 1,2,3,8, the least set
  closed under every integral Phi(a,b)=a(b+1)/(b-a), a<b, is exactly
  {1,2,3,8,21,33,39,49,51,169,195,220,1274}.
  Its prime support is {2,3,5,7,11,13,17}; its rational coordinate rank is 7,
  and its six-symmetry solution set has 75 ordered solutions and pair rank 14.
status: proved
tier: 0
depends_on: [L7850, L7853]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T10:01:49Z
---

# theory/g0_cycles/unit_support/L7854_balanced_source_finite_completion

[[theory/g0_cycles/unit_support/_index|..]]

[[theory/g0_cycles/unit_support/L7854_balanced_source_finite_completion/_proof|_proof]]: Self-contained author proof with its exact scope and limitations.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is not independently reviewed.

This is a counterexample to a growth supplier using only positivity,
ordinary unit-offset edges, one ordinary origin, and the cycle product balance.
It is not a periodic orbit and does not refute the periodic-point target.

**Dependency roles.**
[[theory/g0_cycles/unit_support/L7850_integral_completion/_index|L7850 supplies the completion rule and support inclusion]];
[[theory/g0_cycles/unit_support/L7853_cubic_character_rank/_index|L7853 supplies the general symmetry pair-rank formula]].
The exact finite closure certificate is retained with
[[theory/g0_cycles/unit_support/L7850_integral_completion/evidence/_index|the completion evidence]].

## Roadmap

The stated result is proved at author standing. [[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/_index|The support-generation sketch]] retains the separate ordered-source growth gap; this result does not settle the positive periodic-point target.
