---
name: theory/g2_divergence/L4367_clean_pd_bank_extraction
title: "Clean banks and long descents at original pd times"
desc: "Bounded score drops give dense predecessor banks; finite-deposit exception packing gives clean banks, and deep-to-shallow excursions force long consecutive pd blocks."
tags: []
sources: []
id: L4367
statement: |
  For a positive shortcut Collatz orbit put d_t=v_2(x_t+1) and B_t=3d_t-2t,
  and call t pd if B_t is a suffix maximum. Consecutive pd times t<u satisfy
  0<=B_t-B_u<=5, strictly below 5 when u>t+1. Consequently consecutive
  pd times p_0<...<p_k satisfy 2(p_k-p_0)<=5k+3(d_(p_k)-d_(p_0)).
  Assume H2: pd depths at most a fixed V recur cofinally. If also the
  ordinary total deposit c_infinity is finite, for every m>=1 there are
  arbitrarily late 2m+2 original pd starts in a span at most 5m+4, clean
  through shift m for the L4361 ideal shadow. Put R=(z_0+c_infinity)/(1+c_infinity)
  and B_R=1+#{k in Z:R<k<3R}. For L=ceil((5(B_R+2)(m+1)+3V)/2), every
  sufficiently late pd time T of depth at most V has such a clean bank in
  (T-L,T], with all starting depths at most V+L. No uniform onset is claimed.
  If H2 holds and the pd depths are unbounded, then arbitrarily long
  consecutive blocks of original pd times occur cofinally, without the
  finite-deposit hypothesis. Under finite deposits these blocks can be
  chosen clean; for each fixed order they realize every aligned phase column.
  If the pd depths are bounded, all original depths are bounded.
status: proved
standing: stale
tier: 0
lean: Collatz.L4367.claim
depends_on: ["L4361"]
created: 2026-10-26T22:00:00Z
updated: 2026-12-04T04:30:16Z
---

# Clean banks and long descents at original pd times

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4367_clean_pd_bank_extraction/_proof|_proof]]: Bounded score drops give dense predecessor banks; finite-deposit exception packing gives clean banks, and deep-to-shallow excursions force long consecutive pd blocks.

***

**Standing.** Author-recorded proof, tier 0, stale. No independent examination
is claimed. The declaration named in the `lean:` field,
`Collatz.L4367.claim`, exists in the Lean corpus and passes the axiom audit
(propext, Classical.choice, Quot.sound; no sorry, no native_decide). No
`Fidelity.lean` pins and no independent whole-statement fidelity audit of that
declaration are retained, so the tier stays as recorded. This result does not
prove L528.
It is stale because it rests on
[[theory/g2_divergence/L4358_adaptive_residue_normalization/_index|L4358, which is refuted as stated]],
and on L4361, which is stale for the same reason; only an independent
re-verification of the whole card lifts the mark.

The [proof](_proof.md) establishes the stated scope.

**Dependency roles.** [[theory/g2_divergence/L4361_finite_deposit_shadow_alignment/_index|L4361 supplies the exact shadow and shrinking clock and value errors]]. The score and depth arguments need no deposit premise.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/pd_phase_completion|The phase-completion analysis explains the use and the bounded-depth obstruction]].

**How to verify.** Read the proof and run
`uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/main.py`
from the repository root. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/_index|evidence page specifies the finite domains, arithmetic and limitations]].
The infinite conclusion rests on the written proof, not on finite samples.

## Roadmap

The proposition is proved at author standing. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/_index|whole-target sketch retains the selected primitive-height gap]].

Lifting the stale mark needs an independent re-verification of the whole card, with L4358's clauses taken from [[theory/g2_divergence/L13250_divergent_adaptive_residue_normalization/_index|L13250, which states them with their divergence hypotheses]], once L4361 is re-verified.

- [ ] The proof takes its canonical quotient data from L4358, which is
  refuted as stated, and Standing says this claim rests on it, but
  `depends_on` lists L4361 alone.
  Declaring the edge would close this: to L4358, or to L13250 once the proof
  cites L13250 instead.
