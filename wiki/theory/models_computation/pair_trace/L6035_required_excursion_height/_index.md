---
name: theory/models_computation/pair_trace/L6035_required_excursion_height
desc: "Actual gaining endpoints can require arbitrarily large excursions for every gaining head, even with a small final rational anchor."
tags: []
sources: []
id: L6035
statement: |
  For the shortcut 3x+1 map, for every integer C>=1 there are explicit positive
  integers n>7 and 0<m<n, both coprime to 3, and a literal head from m to n
  of clock 3^P/2^M>1, such that every positive integer head into n of clock
  greater than one has an intermediate integer greater than (n-7)C/8.
  All incoming lengths, odd counts and ternary conductors are allowed, and
  the universally quantified heads need not have unit sources. With formal
  endpoint anchor -1, every gaining head has an intermediate anchor -Y with
  Y>C, although the displayed head's final anchor has 0<Y<9. One construction
  uses K=min{k:(1+1/(2C))^k>=8}, has n congruent to 7 modulo 3^K, and satisfies
  3^K<n<3^(9K+2) and K<=6C. For the same C and K, an arbitrary prescribed
  finite binary residue of n can be imposed while retaining the conclusions
  other than the displayed upper bound on n. In particular, the necessary
  maximum integer divided by n is unbounded among endpoints admitting a
  strict gaining unit head. No assertion concerns all later original endpoints.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T12:14:27Z
updated: 2026-10-27T12:14:27Z
---

# theory/models_computation/pair_trace/L6035_required_excursion_height

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L6035_required_excursion_height/_proof|_proof]]: Full guard transfer from the tight endpoint seven forces every gaining head out of a prescribed corridor; an added odd stem plants a gain beyond it.

[[theory/models_computation/pair_trace/L6035_required_excursion_height/evidence/_index|evidence/]]: Exact whole-head checks, fixed-endpoint source pools and complete finite corridor graphs for the required-excursion theorem.

***

The [proof](_proof.md) constructs the endpoints and proves the lower bound
for **every** gaining head. It uses positivity, the complete ternary guard
of each actual word, and the closed source pool below 7. No Collatz
convergence assumption, minimum-completion hypothesis or density argument
is used. The result is author-recorded, tier 0, with no independent review
or Lean warrant.

**Research role.** [[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/guarded_head_repair/center_bridge_supply/negative_anchor_corridors|Negative-anchor corridors]]
give finite search domains. This theorem refutes compressing every existing
gain into a universal corridor or a constant multiple of endpoint height.
The research page retains stronger finite cap tests and the still-open
transport to later endpoints. The theorem does not refute all-start JOIN.

**Related scope.** [[theory/models_computation/pair_trace/L6033_incoming_height_obstruction/_index|L6033 supplies the sharp 1567 calibration]]
and an unbounded family of displayed peaks. The present theorem needs no
premise from L6033 and quantifies its lower bound over all gaining heads
at each constructed endpoint.

## Verification

Read the [proof](_proof.md) for the universal quantifiers and run the
[evidence](evidence/_index.md) for full source guards, retained exact
integers, control maps and complete finite corridor certificates.

## Roadmap

The stated construction and necessary-excursion bound are closed at author
standing. A source-conditioned return estimate across changing original
endpoints remains an open obligation of the related JOIN construction.
