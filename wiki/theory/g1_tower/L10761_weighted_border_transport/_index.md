---
name: theory/g1_tower/L10761_weighted_border_transport
desc: A weighted plateau contact pair refutes automatic transport of the odd-symbol half-border map.
tags: []
sources: []
id: L10761
statement: |
  Let G be the truncation below X^31 of (1+6X)/(1-8X^10).
  For every integer contact pair QG-R divisible by X^31 with deg Q<=18
  and deg R<18, put ell=sum_(j=1..18)q_j G_(31-j). Then q_0+ell is even,
  so (q_0,(q_0+ell)/2) is an integer-valued border map.
status: refuted
tier: 0
depends_on: []
created: 2026-10-29T00:20:00Z
updated: 2026-10-29T00:31:43Z
---

# theory/g1_tower/L10761_weighted_border_transport

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10761_weighted_border_transport/_refutation|_refutation]]: The exact plateau has an odd first coordinate and an even residual coefficient, making the proposed half-border nonintegral.

***

**Standing.** Refuted, tier 0, by the explicit pair in the
[refutation](_refutation.md). This defeats the stated transfer lemma,
not source irrationality or L527.

**Context.** [[theory/g1_tower/L10758_one_flip_contact_border/_index|The half-border map is valid for odd sign coefficients]].
The actual weighted source has zeros and unequal powers of two;
the hypothesis cannot be transported by notation alone.

**How to verify.** The counterexample is exposed exact arithmetic;
`uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/degree_extension/primitive_cross_roots/short_spaces/evidence/main.py`
also checks it and the retained weighted-source repairs.

## Roadmap

The claimed automatic transport is refuted. The
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/degree_extension/primitive_cross_roots/short_spaces/weighted_sources|weighted-source repair retains the original border, complete cross and adaptive grade]],
with its cofinal norm and root obligations still open.
