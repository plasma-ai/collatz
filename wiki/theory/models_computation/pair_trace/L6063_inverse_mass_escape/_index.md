---
name: theory/models_computation/pair_trace/L6063_inverse_mass_escape
desc: "Pointwise inverse-clock decay coexists with escaping completion mass."
tags: []
sources: []
id: L6063
statement: |
  For the positive shortcut 3x+1 map, define
  Kf(x)=f(2x)/4+(9/4)1_(x=2 mod3)f((2x-1)/3).
  Then K^h1(x) tends to zero at every fixed positive integer x.
  Conditional on a divergent joining class D with finite real completion
  labels L(x), the finite measure nu(x)=L(x)^(-2) satisfies
  sum_D nu Kf=sum_D nu f for nonnegative f. For any fixed original
  n in D and x_h=T^h(n), nu(x_h)K^h1(x_h)>=1/L(n)^2,
  and this family is not uniformly integrable. Thus the pointwise
  limit cannot be integrated using finite total completion mass alone.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T03:50:00Z
updated: 2026-10-28T04:07:35Z
---

# theory/models_computation/pair_trace/L6063_inverse_mass_escape

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L6063_inverse_mass_escape/_proof|_proof]]: Proof and exact scope of L6063.

[[theory/models_computation/pair_trace/L6063_inverse_mass_escape/evidence/_index|evidence/]]: Exact replay of the finite certificates for L6063.

***

The [proof](_proof.md) states the hypotheses and qualifications. This is
an author-recorded result at tier 0, without independent or Lean verification.

The proof re-derives the positive inverse-clock and completion identities.
[[theory/models_computation/pair_trace/L6053_source_mass_bias/_index|The signed source-mass calculation]] is a comparison: its root flux and missing opposing discrepancy are not removed by pointwise inverse decay.

[Executable evidence](evidence/main.py) replays the complete source pool through 10000 for the root-seven flux, its analytic tail, and 24 literal inverse layers.
From the repository root, run
`uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6063_inverse_mass_escape/evidence/main.py`.
The finite evidence does not establish a universal source-selection estimate.

## Roadmap

The stated result is proved at author standing. The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/guarded_head_repair/center_bridge_supply/source_entry/arithmetic_selection/_index|arithmetic-selection sketch]] retains the missing
fixed-source growing-width payment, signed release and positive-cycle links.
No all-start JOIN or signed annular estimate follows from this claim alone.
