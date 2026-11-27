---
name: theory/g2_divergence/L4844_ternary_full_pd_completions
title: "Ternary completions preserving a shallow full-pd cut"
desc: "A finite ternary word with an even boundary has infinitely many collision-free completions preserving a shallow full-pd cut; the resulting limitation is uniform in the seed only."
tags: []
sources: []
id: L4844
statement: |
  For the positive shortcut 3x+1 map, fix a realizable length-M parity word
  containing an odd step and ending in an even step. Fix 2<=N<M such that
  the state at N is odd, its word-determined depth d_N=v2(x_N+1) lies in
  [1,V], and d_(N+h)<=d_N+floor(2h/3) for 0<=h<M-N.
  Infinitely many positive seeds realizing the word have distinct states
  through N, zero equal same-lag displacement count P_N, and N full pd for
  the whole future. Along these completions every fixed prefix state tends
  to infinity, sum_(t<N)1/x_t tends to zero, and
  log(sigma_N/sigma_0) tends to zero, where sigma_t=2^t x_t/3^(o_t).
  Each completion has M_N>=N log(2N)/(2N-1).
  Consequently any valid bound M_N<=Phi(word,N,V)+kappa Ch(n)+C_0,
  uniform over these completions with fixed finite kappa,C_0 and Ch(n)->0,
  requires Phi+C_0>=N log(2N)/(2N-1). This conclusion does not restrict
  an arbitrary source-dependent allowance C(n,V).
status: proved
tier: 0
depends_on: [L4823]
created: 2026-10-28T02:51:41Z
updated: 2026-10-28T02:59:03Z
---

# Ternary completions preserving a shallow full-pd cut

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4844_ternary_full_pd_completions/_proof|_proof]]: Author proof of L4844 with its exact quantifiers and limitations.

***

**Standing.** Author-recorded proof, tier 0; no independent examination or
formal verification. The finite evidence supports only the stated clauses.

[[theory/g2_divergence/L4823_lag_collision_price_and_finite_lifts/_index|L4823 supplies exact cylinder lifts, the finite exceptional collision set, and the collision-free logarithmic lower bound]].
The even boundary determines the depths of all measured odd runs. The
conclusion concerns a uniform finite-word upper-bound expression; it
neither bounds the allowance of one different seed nor excludes a
true-weight integral depending on that seed's spatial exponents.

[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/_index|The source-correction construction explains the remaining permanent signed payment]].
[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/evidence/_index|The finite evidence replays the exact witnesses and declared error bounds]].

## How to verify

Read the proof and run from the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/evidence/main.py
```

## Roadmap

The stated result is complete at author standing. The original-source
permanent signed estimate and L528 remain open.
