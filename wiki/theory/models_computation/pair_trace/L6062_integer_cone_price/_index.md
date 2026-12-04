---
name: theory/models_computation/pair_trace/L6062_integer_cone_price
desc: "The exact dominant integer constant at degree twenty for 27 is two or eight."
tags: []
sources: []
id: L6062
statement: |
  For the actual shortcut Collatz orbit of n=27, let c_j=2^(a_j-j).
  At d=20 impose C_m q=0, with (C_m)_(ell,i)=c_(20+ell-i),
  1<=ell<=m,0<=i<=20. Among integer vectors satisfying
  q_0>sum_(i=1)^20 |q_i|(2/3)^i, the minimum q_0 is exactly
  2 for m=10 and exactly 8 for m=11. In both cases the image of
  q_0 on the entire integer cancellation kernel is Z. The integer
  error images are respectively 2^39 Z and 2^41 Z. Explicit attaining
  forms have numerical contents 2 and 8, and their primitive errors
  U+81V are both 2^38. These are finite full-cone results and do not
  supply a growing-width estimate.
status: proved
tier: 0
depends_on: [L6058]
created: 2026-10-28T03:50:00Z
updated: 2026-10-28T04:07:35Z
---

# theory/models_computation/pair_trace/L6062_integer_cone_price

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L6062_integer_cone_price/_proof|_proof]]: Proof and exact scope of L6062.

[[theory/models_computation/pair_trace/L6062_integer_cone_price/evidence/_index|evidence/]]: Exact replay of the finite certificates for L6062.

***

The [proof](_proof.md) states the hypotheses and qualifications. This is
an author-recorded result at tier 0, without independent or Lean verification.

**Dependency roles.** [[theory/models_computation/pair_trace/L6058_original_source_positive_forms/_index|L6058 supplies the original carry error and the implication from coefficient dominance to positive nonzero evaluations]].
This result separates integral cone cost from algebraic image freedom.

[Executable evidence](evidence/main.py) replays the exact whole-cone primal/dual bounds, saturated integer images, attaining forms, row-extension metric, actual family and cycle controls.
From the repository root, run
`uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6062_integer_cone_price/evidence/main.py`.
The finite evidence does not establish a universal source-selection estimate.

## Roadmap

The stated result is proved at author standing. The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/guarded_head_repair/center_bridge_supply/source_entry/arithmetic_selection/_index|arithmetic-selection sketch]] retains the missing
fixed-source growing-width payment, signed release and positive-cycle links.
No all-start JOIN or signed annular estimate follows from this claim alone.
