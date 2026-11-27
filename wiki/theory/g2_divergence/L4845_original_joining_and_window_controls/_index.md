---
name: theory/g2_divergence/L4845_original_joining_and_window_controls
title: "Original-source joining and cumulative payment controls"
desc: "Exact complete sources violate a local joining sign and two cumulative scale-bank charges, even beyond the decoding horizon with strict prefix counts."
tags: []
sources: []
id: L4845
statement: |
  Let T be the positive shortcut 3x+1 map, F_N=sum_(t<N)s^t u^(x_t),
  Q_N=sum_(1<=t<=N)s^t u^(x_t), and W_r(Y)=integral 4^(-r)Y/(1+4^(-r)Y).
  Put S_F(N)=sum_(r>=3)W_r(|F_N|^2) and S_Q analogously.
  Full pd means d_(k+h)<=d_k+floor(2h/3) for every h>=0,
  with d_t=v2(x_t+1); o_t counts odd inputs before t and e_t=t-o_t.
  (i) At source27,N61, the source-parity diagonal densities Z_F,Z_Q of
  L4841 have second moments5709 and5705, and
  W_12(Z_Q)-W_12(Z_F)>3*4^(-24)>0.
  The terminal is full pd of depth1, 10o_61>17e_61 and27<2^61.
  (ii) For source63728127,A33,B97, S_Q(B)-S_Q(A)>1/5 while
  log(sigma_B/sigma_A)<1/4000000000, sigma_t=2^t x_t/3^(o_t).
  (iii) For source2081751768559,A172,B644, both S_F and S_Q increase
  by more than13/1000, while (n+1)sum_(A<=t<B)(3/4)^t<27/10^10.
  In (ii) and (iii), A and B are full-pd cuts of depth at most3,
  n<2^A, all prefixes t in [A,B] satisfy10o_t>17e_t, and all states
  through B are distinct. In (iii), both source and successor prefixes
  have P_N=0 for every N<=B. These are finite-window failures, not
  refutations of a permanent source-dependent allowance.
status: proved
tier: 0
depends_on: [L4823, L4841]
created: 2026-10-28T02:51:41Z
updated: 2026-10-28T02:59:03Z
---

# Original-source joining and cumulative payment controls

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4845_original_joining_and_window_controls/_proof|_proof]]: Author proof of L4845 with its exact quantifiers and limitations.

***

**Standing.** Author-recorded proof, tier 0; no independent examination or
formal verification. The finite evidence supports only the stated clauses.

[[theory/g2_divergence/L4841_nonlinear_reset_and_packet_transport/_index|L4841 supplies the source-parity diagonal densities and the signed joining in the joint reset identity]].
[[theory/g2_divergence/L4823_lag_collision_price_and_finite_lifts/_index|L4823 supplies the exact fourth moment used for the full-bank lower bounds]].
The witnesses retain the true successor endpoint and every scale. In the
last witness a potential solely of accumulated pair collisions has no
increment and cannot repair the geometric charge. A denominator-sensitive
or higher-correlation potential is outside that exclusion.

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
