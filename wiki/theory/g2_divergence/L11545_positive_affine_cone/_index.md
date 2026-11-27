---
name: theory/g2_divergence/L11545_positive_affine_cone
title: A positive affine cone without recurring exact states
desc: The cone b>=9a is invariant for actual three-step source transport over I/K
  and contains no exact-state cycle, without forbidding literal integer joins.
tags: []
sources: []
id: L11545
statement: >-
  Let I=110,K=011 and g=9/8 in shifted positive shortcut coordinates.
  For an actual native source block w of length three put F_w(Y)=qY+h;
  h>=0. Transport Y=aX+b across target u in {I,K} by
  a'=qa/g,b'=qb+h-a'B_u, where B_I=1/2,B_K=9/8.
  The region a>0,b>=9a is forward invariant and contains no directed
  cycle of exact affine states, even with arbitrary odd denominators.
  Starting at a=2^(3-j)/27,b=0 with next target I, for j=3,4,5,
  the actual three-letter transition enters this cone regardless of whether
  the next target block is I or K. This does not forbid bounded odd-count
  defect with unbounded intercept, source H2, or a literal common future
  at one ordinary integer and possibly unequal clocks.
status: proved
tier: 0
depends_on: []
created: '2026-10-29T00:00:00Z'
updated: 2026-10-29T07:12:31Z
---

# A positive affine cone without recurring exact states

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L11545_positive_affine_cone/_proof|_proof]]: A nonnegative-increment recurrence excludes only exact affine state cycles.

***

The [proof](_proof.md) is author-recorded, tier 0. The obstruction concerns
exact coefficient pairs, not the orbit of a positive integer. In particular
it does not rule out the bounded-defect consumer of
[[theory/g2_divergence/L11544_guarded_return_atlas/_index|L11544]].
The [[research/g2_original_source_carry/original_atlas/evidence/_index|shared evidence]]
replays the first transitions and six unchanged ordinary inputs, and checks
the positive integer diagonal showing the limit of this obstruction.
No independent review is claimed.

## Roadmap

The stated cone theorem is closed. A source-conditioned bound with unbounded
intercept or a literal common future remains a live replacement in the
[[research/g2_original_source_carry/original_atlas/_index|whole-target sketch]].
