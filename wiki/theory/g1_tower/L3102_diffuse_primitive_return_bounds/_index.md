---
name: theory/g1_tower/L3102_diffuse_primitive_return_bounds
desc: |
  Bounded-increment increasing-depth H1 words defeat all nontrivial binary
  complementary period certificates and the anchor all-ones/deep-period
  pair, after complete primitive division and original-prefix cost.
tags: []
sources: []
id: L3102
statement: |
  Let w=product_i 1^d_i 0 with d_0>=4 and 1<=d_(i+1)-d_i<=h for a
  fixed positive integer h. Define d_w(n) as the remaining initial run
  of ones and call n present-dominated when 3d_w(n)>=3d_w(m)-2(m-n)
  for every m>=n. Then w has attained future maxima, infinitely many
  present-dominated times, and depths tending to infinity along them.
  At multiplier 3 and sign +1 use the primitive original-x-seed period
  form U M+V, precision K=t+ell+lambda with lambda the full endpoint
  suffix agreement, and surplus K-log_2(|U|+|V|). Over every nontrivial
  binary complementary window u bar(u), whose two distinct macros have
  common length and odd count and whose half length is k>=2 macros,
  this surplus is globally bounded and tends uniformly to minus infinity
  as the index of its starting run tends to infinity. Such windows
  necessarily have k=2 and one zero per macro. The same boundedness and
  decay hold for the all-ones and single-deep-period continuation forms
  at every run anchor and their rotations within that initial run.
  No bound on arbitrary periods, k=1 pairs, growing-phase relations, or
  integer realizability of w is asserted. [map: formal shortcut-T words]
status: proved
tier: 0
depends_on: [L3100, L3101]
created: 2026-10-26T06:14:50Z
updated: 2026-10-26T06:14:50Z
---

# theory/g1_tower/L3102_diffuse_primitive_return_bounds

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3102_diffuse_primitive_return_bounds/_proof|_proof]]: Formal H1 clearance, forced four-macro geometry, bounded residual content,
exact prefix normalization, and two elementary continuation-bank bounds.

[[theory/g1_tower/L3102_diffuse_primitive_return_bounds/evidence/_index|evidence/]]: Finite equal-clock scans and exact primitive formulas on linear and
aperiodic depth ramps, including full prefix cost and periodic-bank rotations.

***

**Standing.** Proved, tier 0: author-recorded. The
[proof](_proof.md) retains all prefix factors, the full content, exact
suffix precision, and the formal H1 quantifier. No independent verification
is claimed.

**Dependency roles.**
[[theory/g1_tower/L3101_convex_zero_gap_phase_bound/_index|L3101]] reduces
binary complements to two pairs. The period factorization and certificate
conventions are those proved by
[[theory/g1_tower/L3100_signed_complementary_pullback/_index|L3100]].

**Scope.** This defeats specific proposed suppliers on diffuse H1 words.
It does not prove or refute
[[theory/spine_potential/L527_g1_tower_kill/_index|L527's integer-orbit
statement]]. The class includes the linear ramp and strictly aperiodic
depth increments of one plus binary digit-sum parity.

## How to verify

From the repository root run:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3102_diffuse_primitive_return_bounds/evidence/main.py
```

The finite checks exercise equal-clock occurrences, complete contents,
prefix formulas, and rotations. The infinite conclusion is proved in the
written argument, not extrapolated from a finite profile.

## Roadmap

The stated restricted-family bound has no open proof step. The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/signed_return_selection/_index|remaining
selection problem]] permits other periods, increasing phase counts, or an
integer-specific reason excluding these formal words.
