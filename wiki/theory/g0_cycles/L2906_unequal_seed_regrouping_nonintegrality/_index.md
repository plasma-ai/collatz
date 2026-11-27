---
name: theory/g0_cycles/L2906_unequal_seed_regrouping_nonintegrality
desc: "Qualified uniform nonintegrality for recursive unequal-seed pairs and certified arbitrary seed pairs, with a complete finite remainder."
tags: []
sources: []
id: L2906
statement: |
  Put A(Y)=(531441Y+607537)/131072, B(Y)=(59049Y+70025)/65536,
  and F_j=B^j composed with A for each integer j>=0. Assume the L328
  consequence 2^a-3^v>3^v/(720*v^14) for positive integers a,v
  with 2^a>3^v. For every 0<=r<s, let P_(r,s) be the least set of
  ordered pairs of affine maps containing (F_r,F_s) and closed under
  (F,G)->(F,FG),(F,GF),(FG,G),(GF,G), where FG means apply F and
  then G. For every (F,G) in P_(r,s) and every k,l>=1, the map
  F^k G^l has no positive integer fixed point. There is no bound on
  r,s, the number of pair operations, k or l. Arbitrary power
  insertions during pair generation are not included. More generally,
  take any nonempty A/B words P=(pY+c)/q and Q=(sY+b)/r0. Let v0
  be their combined odd count, with 12 per A and 10 per B. Put
  kappa=c*(r0-s)-b*(q-p), assume kappa!=0, and obtain K23 from
  abs(kappa) by removing every factor of 2 and 3. Assume v0>=60. If
  2^(95*v0) > [720^2*K23^2*v0^30]^30, the same exclusion holds
  for every pair generated from (P,Q) by the four operations and
  every final pair of positive powers. The same conclusion holds under
  the alternative condition 3^(2*v0)>720^2*K23^2*v0^30.
  Alternatively, put
  V=v0+min(odd_count(P),odd_count(Q)), D0=q*r0-p*s and
  c0=s*c+b*q. The same conclusion holds if (D0<0 or D0 does not
  divide c0) and 2^(47*V+48*v0) > [720^2*K23^2*V^30]^30.
  Without the logarithm premise, every nonempty cyclic A/B word containing at most two
  A letters likewise has no positive integer fixed point.
status: proved
tier: 0
depends_on: [L328]
created: 2026-10-26T11:21:50Z
updated: 2026-10-26T13:30:42Z
---

# theory/g0_cycles/L2906_unequal_seed_regrouping_nonintegrality

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2906_unequal_seed_regrouping_nonintegrality/_proof|_proof]]: Two integer centerings, the unequal-run commutator core, uniform far and near estimates, and the complete finite remainder.

[[theory/g0_cycles/L2906_unequal_seed_regrouping_nonintegrality/evidence/_index|evidence/]]: Exact complete near-cell remainder, uniform-tail constants, recursive commutator identities, rational coverage control and literal integer shadows.

***

The [proof](_proof.md) retains both seed blocks in its numerator bound.
The cross-difference core for the initial pair is
111031013*(65536^(s-r)-59049^(s-r))/6487; it is not constant when s-r varies.
The four concatenations preserve this core. Two integral centerings force
its two geometric numerators to contain the full conductor, whereas the
proved product bound is strictly smaller than the conductor squared.

**Dependency role.** [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 supplies the effective lower bound on the positive difference of powers]]
used for the near-critical infinite tail. Rhin's published Proposition remains
claims checked, proof unverified. The far-cell estimate and the stated
at-most-two-A subcase do not use that premise.

**Standing.** Author-recorded, tier 0. The argument combines an analytic
reduction with a required exact finite computation. It has no independent
review or Lean warrant and changes no standing of L526.

**Verification.** From the repository root run
`uv run --no-sync python -O wiki/theory/g0_cycles/L2906_unequal_seed_regrouping_nonintegrality/evidence/main.py`.
It recomputes all 250 remaining near cells and 11766 seed-count
representations, checks the tail constants and composition identities, and
accepts the signed and multiplier controls. It also reconstructs a primitive
three-length rational source and a finite ordinary shadow that does not close.
The finite calculation does not verify the external logarithm premise.

## Roadmap

No gap remains in the stated conditional family exclusion at author standing.
The [[research/g0_cycles/small_seed_return_composition/unequal_regrouping|whole-target continuation]]
still owes arbitrary interleavings, source coverage by the macro alphabet,
and an ordinary integer contradiction or strict rank decrease for every
source of [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]].
A three-length rational word lies outside the original unequal-run grammar; finite ordinary
shadows retain that shape, so local integrality alone cannot supply coverage.
