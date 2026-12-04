---
name: theory/g2_divergence/L4369_bounded_span_odd_firing
title: "Uniform odd firing for bounded-span return banks"
desc: "Under finite deposits each fixed bank span has a uniform finite horizon for an odd aligned value, independent of coefficients and absolute location; no growth rate is asserted."
tags: []
sources: []
id: L4369
statement: |
  Let a positive divergent shortcut Collatz orbit have finite total
  deposit c_infinity and canonical quotient u_t from L4358. For each
  integer L>=0 there are a finite J and an onset such that every primitive
  integral vector (gamma_1,...,gamma_n,mu) on distinct sufficiently late
  starts t_i in an interval of span at most L has an odd aligned value
  N_j=sum_i gamma_i lambda_(i,j) u_(t_i+j)+mu at some 0<=j<=J.
  Here the alignment factors lambda_(i,j) are powers of three from any
  integral common modified count. The horizon and onset may depend on
  the fixed orbit and L, but not on the coefficient sizes or absolute
  location of the bank. Source survival and an asymptotic bound on J(L)
  are not asserted.
status: proved
standing: stale
tier: 0
depends_on: ["L4368", "L4367", "L4361"]
created: 2026-10-26T22:00:00Z
updated: 2026-12-04T02:10:50Z
---

# Uniform odd firing for bounded-span return banks

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4369_bounded_span_odd_firing/_proof|_proof]]: Under finite deposits each fixed bank span has a uniform finite horizon for an odd aligned value, independent of coefficients and absolute location; no growth rate is asserted.

***

**Standing.** Author-recorded proof, tier 0, stale. No independent examination
or Lean warrant is claimed. This result does not prove L528.
It is stale because it rests on
[[theory/g2_divergence/L4358_adaptive_residue_normalization/_index|L4358, which is refuted as stated]],
and on L4361 and L4367, which are stale for the same reason; only an
independent re-verification of the whole card lifts the mark.

The [proof](_proof.md) establishes the stated scope.

**Dependency roles.** [[theory/g2_divergence/L4368_full_phase_integral_lattice/_index|L4368 supplies independence of finite parity translates via its jump product]]; [[theory/g2_divergence/L4367_clean_pd_bank_extraction/_index|L4367 supplies fixed-window exception packing]]; [[theory/g2_divergence/L4361_finite_deposit_shadow_alignment/_index|L4361 identifies actual and ideal quotients off the exception set]].

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/pd_phase_completion|The phase analysis uses this to separate waiting-time existence from selected height]].

**How to verify.** Read the proof and run
`uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/main.py`
from the repository root. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/_index|evidence page specifies the finite domains, arithmetic and limitations]].
The infinite conclusion rests on the written proof, not on finite samples.

## Roadmap

The proposition is proved at author standing. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/_index|whole-target sketch retains the selected primitive-height gap]].

Lifting the stale mark needs an independent re-verification of the whole card, with L4358's clauses taken from [[theory/g2_divergence/L13250_divergent_adaptive_residue_normalization/_index|L13250, which states them with their divergence hypotheses]], once L4361 and L4367 are re-verified.

- [ ] The statement takes the canonical quotient u_t from L4358, the proof
  takes its canonical quotient data from L4358, and Standing says this claim
  rests on L4358, but `depends_on` does not list L4358. Declaring the edge
  would close this: to L4358, or to L13250 once the text cites L13250
  instead.
