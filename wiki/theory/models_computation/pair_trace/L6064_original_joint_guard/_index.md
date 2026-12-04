---
name: theory/models_computation/pair_trace/L6064_original_joint_guard
desc: "Endpoint ternary guards pull back with only the excess original conductor."
tags: []
sources: []
id: L6064
statement: |
  For an actual shortcut Collatz word with 2^t y=3^O n+C,
  the condition y=a mod 3^P requires compatibility modulo
  3^min(P,O). If P<=O it imposes no further ternary condition
  on n; if P>O its remaining condition is
  n=(2^t a-C)/3^O mod 3^(P-O).
  Together with u prescribed actual future binary symbols, the
  compatible source cylinder has modulus 2^(t+u)3^max(P-O,0).
  The full conductor of each incoming head is still required.
  Uniqueness of the actual integer in an auxiliary finite shadow
  window does not imply clock gain: the actual-27 time-58 window
  [46,47], with binary class 2 mod 4, is a counterexample.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T03:50:00Z
updated: 2026-10-28T04:07:35Z
---

# theory/models_computation/pair_trace/L6064_original_joint_guard

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L6064_original_joint_guard/_proof|_proof]]: Proof and exact scope of L6064.

[[theory/models_computation/pair_trace/L6064_original_joint_guard/evidence/_index|evidence/]]: Exact replay of the finite certificates for L6064.

***

The [proof](_proof.md) states the hypotheses and qualifications. This is
an author-recorded result at tier 0, without independent or Lean verification.

The source pullback is proved directly from the affine word equation.
[[theory/models_computation/pair_trace/L6045_integer_conditioning_bound/_index|The actual-source conditional-survival bound]] is used only for comparison with the still-missing lower incidence estimate.

[Executable evidence](evidence/main.py) replays 1911 complete ternary pullback comparisons, the two complete positive-source pools, full guards, auxiliary windows and both cycle controls.
From the repository root, run
`uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6064_original_joint_guard/evidence/main.py`.
The finite evidence does not establish a universal source-selection estimate.

## Roadmap

The stated result is proved at author standing. The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/guarded_head_repair/center_bridge_supply/source_entry/arithmetic_selection/_index|arithmetic-selection sketch]] retains the missing
fixed-source growing-width payment, signed release and positive-cycle links.
No all-start JOIN or signed annular estimate follows from this claim alone.
