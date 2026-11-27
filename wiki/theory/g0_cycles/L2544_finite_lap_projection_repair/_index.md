---
name: theory/g0_cycles/L2544_finite_lap_projection_repair
desc: "For a fixed positive convolution, a finite-lap dyadic source projection exists exactly when the target conductor divides the source conductor."
tags: []
sources: []
id: L2544
statement: |
  Let m>=3 be odd, b be a nonzero odd integer, and w,v be positive
  exponent words with common length K and sum A, D=2^A-m^K nonzero.
  Let x,y be their closed literal rational phases for mx+b, with
  reduced denominators q,r. Extend their prefixes S,H periodically
  with increment A. Suppose B_t are nonnegative rationals, not all
  zero, for 0<=t<K, and integer periodic carries c_j make
  sigma(j)=j-c_j bijective modulo K and
  U_j=sum_t B_t 2^S(j-t)=m^c_j 2^H(j-c_j).
  Then r divides q if and only if there is a finite nonnegative
  rational family beta_s at nonnegative integer shifts, reducing to
  B_t=sum_(n>=0) beta_(t+nK)2^(-nA), for which
  alpha=(sum_s beta_s m^(-s))/U_0 and
  gamma=y_(-c_0)-alpha*x_0 are dyadic rationals.
  One additional positive atom beyond the nonzero entries of B suffices.
  Every window, actual weighted source sum, target phase and crossing
  correction is unchanged. The affine incidence recursion of L2542
  preserves dyadic coefficients and closes after K steps. The criterion
  does not construct a target with r dividing q or improve its rank.
status: proved
tier: 0
depends_on: [L2542]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T18:56:55Z
---

# theory/g0_cycles/L2544_finite_lap_projection_repair

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2544_finite_lap_projection_repair/_proof|_proof]]: A rational split across one lap moves the formal slope through an interval; a dyadic grid and one congruence select a closed dyadic projection.

***

**Standing.** Author-recorded proof, tier 0. The
[_proof.md](_proof.md) proves both directions and full affine closure.
No independent review or ordinary target-selection theorem is claimed.

**Dependency roles.**
[[theory/g0_cycles/L2542_joint_source_projection_transport/_index|L2542 supplies the finite crossing identity and the literal affine incidence recursion]].
Its source identity extends to finite shift support by the lap reduction
proved here.

**Verification.** From the repository root run
`uv run --no-sync python wiki/research/g0_cycles/higher_support_literal_descent/source_filters/literal_transport/evidence/main.py --only lap-repair`.
The checker reconstructs the primitive-102 and primitive-174 inputs,
performs the rational split, and checks every window, affine edge,
dyadic denominator and seam. Native controls include exact cases where
target conductor containment fails. The universal theorem has a written
proof; finite replay supplies examples and scope tests.

## Roadmap

The fixed-target projection criterion is complete at author standing.
The [[research/g0_cycles/higher_support_literal_descent/source_filters/literal_transport/lap_repair|retained repairs and conductor failures]]
separate this criterion from the remaining selection of a changed ordinary
target. The uniform selector still has the full strength of L526 by
leastness and vacuity.
