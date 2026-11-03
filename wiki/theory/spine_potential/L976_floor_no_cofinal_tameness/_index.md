---
name: theory/spine_potential/L976_floor_no_cofinal_tameness
desc: |
  L976: no divergent positive T-orbit is cofinally tame -- for every
  start and every fixed W it has only finitely many W-tame times. The
  composition of L683 (FLOOR, tier 0) with L325(e) (DIV-CLOSE, tier 1),
  bounded by L683's standing. Map: T.
tags: []
sources: []
id: L976
statement: |
  Map convention: T(x) = (3x+1)/2 for odd x and T(x) = x/2 for even x,
  on Z_{>=1}. On the T-clock of a positive T-orbit, for times s_0 < k
  put N = k - s_0 and O_k = #odd steps in [s_0, k), and call k W-tame
  iff 3^{O_k} <= 2^{N+W}. Then every divergent positive T-orbit has,
  for every start s_0 and every fixed W, only finitely many W-tame times
  k: no divergent positive T-orbit is cofinally tame. [map: T]
status: proved
tier: 0
lean: Collatz.L976.claim
depends_on: [L325, L683]
created: 2026-10-22T05:36:31Z
updated: 2026-10-22T05:36:31Z
---

# theory/spine_potential/L976_floor_no_cofinal_tameness

[[theory/spine_potential/_index|..]]

***

## Significance

In the two-by-two classification of divergent positive orbits by tameness
and by the reciprocal sum over odd points, FLOOR empties the divergent-sum
column and this composition empties the cofinally-tame row: the one cell
left is a divergent orbit that is not cofinally tame and has a convergent
reciprocal sum. The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/garcia_tal_floor_import/_index|FLOOR
import lead]] names the composition, and the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/_index|post-floor
residual]] uses it to show that its residual configuration is equivalent to
[[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528]].

## Proof

[[theory/spine_potential/L683_garcia_tal_floor/_index|L683]] states that every
divergent positive T-orbit has a convergent reciprocal sum over its odd
points, sum_p 1/x_p < infinity. That is verbatim the hypothesis of
[[theory/g2_divergence/div/L325_divclose_equivalence_package/_index|L325]](e),
which then gives, for every divergent positive T-orbit, every start s_0 and
every fixed W, only finitely many W-tame times. Nothing else is used: no
clause of L393 is consumed.

## Scope

This claim decides nothing beyond the cofinally-tame side. It does not decide
L528 or L529, does not say whether divergent orbits exist, and does not
address the surviving cell, a divergent orbit that is not cofinally tame and
has a convergent reciprocal sum.

## Current standing

Proved, tier 0, author-recorded: a one-step composition of L683 (proved,
tier 0) and L325(e) (proved, tier 1), whose standing is bounded by L683's
tier 0. No independent review has examined it. The declaration named in
the `lean:` field, `Collatz.L976.claim`, exists in the Lean corpus and
passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry,
no native_decide). No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, so the
card stays author-recorded (tier 0).

## Roadmap

- [x] Statement and proof from the two filed rows.
- [ ] Independent whole-statement review, once L683 itself has a reviewed
  standing that can carry it.

**Next:**

1. Any upgrade starts at L683; this composition adds no step of its own.
