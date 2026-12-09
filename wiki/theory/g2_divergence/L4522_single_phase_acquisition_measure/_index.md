---
name: theory/g2_divergence/L4522_single_phase_acquisition_measure
title: "A measure bound for acquisition of one inverse phase"
desc: "Finite inverse-word dictionaries and their profinite union cover less than 0.769 of the specified source space at final price at most 206/9."
tags: []
sources: []
id: L4522
statement: |
  For the positive shortcut Collatz map, let E(z)=2z and
  O(z)=(2z-1)/3, the latter legal only when z=2 mod3.
  A word w of length L with o odd inverse steps has final
  price 2^L/3^o, with no restriction on intermediate prices.
  For C>=1 put S(C)=sum_{o>=1} 3^(-o)*binom(L_C(o),o),
  where L_C(o) is the greatest integer L with 2^L<=C*3^o.
  Every finite dictionary of words of price at most C acquires
  an integer ancestor x=189 mod206 on a periodic set of positive
  sources of density at most S(C)/103+1/206. The union over
  all such words has the same upper bound in product Haar
  measure on (Z/2Z) x Z_3 x (Z/103Z). The bounds are less
  than 0.539 for C=16 and less than 0.769 for C=206/9.
  No ordinary-integer upper-density bound for the infinite
  union or exclusion of a hypothetical counterexample is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T09:45:00Z
updated: 2026-12-09T08:08:24Z
---

# A measure bound for acquisition of one inverse phase

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4522_single_phase_acquisition_measure/_proof|_proof]]: One ternary congruence per word, one additional phase residue, and a summable exact word-count bound.

[[theory/g2_divergence/L4522_single_phase_acquisition_measure/evidence/_index|evidence/]]: Integer length cutoffs, rational sums through odd count 1600, a certified tail, and finite word-class calibrations.

***

**Standing.** Author-recorded proof, tier 0. The [proof](_proof.md)
and [[theory/g2_divergence/L4522_single_phase_acquisition_measure/evidence/_index|exact rational checks]]
establish the stated finite-dictionary and product-measure bounds.
They do not locate any actual divergent integer orbit in the
uncovered part of the source space.

The phase condition may be strengthened by $x\ge395$ without
increasing coverage. Words with large intermediate inverse prices
are included throughout. A countable union has no corresponding
upper natural density conclusion from countable subadditivity.

The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/weighted_source_order|original-source descent sketch]]
still needs a source operation on the actual hypothetical minimum;
a measure estimate on other sources cannot supply or refute that
operation.

## How to verify

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L4522_single_phase_acquisition_measure/evidence/main.py
~~~

The entry point recomputes the finite sums and a rational tail
bound, rather than accepting rounded decimal output.

## Roadmap

The stated profinite acquisition-measure ceiling is closed at author standing (tier 0; no independent review or Lean formalization). Constructing a source-descent operation directly on a hypothetical least divergent integer in [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/weighted_source_order|the weighted-source-order sketch]] remains open.
