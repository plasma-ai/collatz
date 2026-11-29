---
name: theory/g2_divergence/L4706_drop_charged_occupancy
title: Drop-charged occupancy of a distinct ternary orbit
desc: A lower-shell arrival charge and a parity-word count give a uniform power saving and summable reciprocal heights.
tags: []
sources: []
id: L4706
statement: >-
  Let x_t, t>=0, be a pairwise distinct positive integer orbit of the
  shortcut map T(x)=(3x+1)/2 for odd x and x/2 for even x. For every
  integer m>=98, the number N_m of its visits to [2^m,2^(m+1)) satisfies
  N_m<=(m+3)*2^(49*m/50). Consequently there is an absolute constant C
  such that #{t:x_t<Y}<=C*Y^(49/50)*(1+log Y) for Y>=2, and
  sum_t 1/x_t is finite. If P_L=3^(o_L)/2^L and
  x_L=P_L*(n+S_L), then S_L has a finite limit and P_L tends to infinity.
status: proved
tier: 0
lean: Collatz.L4706.claim
depends_on: []
created: 2026-10-27T17:11:09Z
updated: 2026-11-24T18:27:42Z
---

# Drop-charged occupancy of a distinct ternary orbit

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4706_drop_charged_occupancy/_proof|_proof]]: Dropping visits pay a distinct low arrival; non-dropping visits have an entropy-thin parity word.

***

**Standing.** Complete author-recorded proof by Plasma AI, tier 0.
The [proof](_proof.md) uses distinct ordinary positive integers in its
arrival charge and exact parity-word injectivity in its complementary count.
It does not require H2 and does not exclude a divergent orbit.
The declaration named in the `lean:` field, `Collatz.L4706.claim`, exists in
the Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide). No `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are retained,
so the tier stays as recorded (tier 0).

This is an independent elementary derivation of the summability input
recorded by [[theory/spine_potential/L683_garcia_tal_floor/_index|L683]],
not a novelty claim or a change to that claim's standing. Together with
[[theory/g2_divergence/div/L325_divclose_equivalence_package/_index|L325(c),(e)'s forcing and tame-time implications]],
it supplies the real-convergence input used in the
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/_index|seed-residue sketch]].
The proof below derives forcing convergence directly as well.

**How to verify.** Read the charging and entropy arguments. The shared
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/evidence/_index|evidence entry point]]
checks 133 finite distinct-prefix shell cases and the exact entropy inequality.
Those cases test the count mechanisms at finite thresholds; the infinite
bound follows from the proof, not an extrapolation.

## Roadmap

The occupancy and summability claims are established at author standing.
Their use does not control the arithmetic endpoint phase or supply small
original-source images at shallow returns.
