---
name: theory/g0_cycles/L11665_local_run_carry_obstruction
desc: "Unit-carry coefficient matching in plus-one maximal-run coordinates cannot close when A<2K."
tags: []
sources: []
id: L11665
statement: |
  For a positive integer accelerated 3x+d cycle with positive odd d and counts (K,A), write each maximal run in plus-one coordinates X_i=2^h_i Z_i-d with Z_i odd and h_i=v2(X_i+d), and let its terminal exponent be k_i+1>=2. If A<2K, its macro rows cannot all be realized as positive word maps at the same forcing d by coefficient matching with lengths h_i. The obstruction persists under closed rescalings Y_i=3^beta_i Z_i with integral beta_i, when matched target lengths are h_i+beta_(i+1)-beta_i>0.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T17:34:28Z
---

# theory/g0_cycles/L11665_local_run_carry_obstruction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L11665_local_run_carry_obstruction/_proof|_proof]]: Exact argument and limitations of L11665.

***

**Statement.** For a positive integer accelerated 3x+d cycle with positive odd d and counts (K,A), write each maximal run in plus-one coordinates X_i=2^h_i Z_i-d with Z_i odd and h_i=v2(X_i+d), and let its terminal exponent be k_i+1>=2. If A<2K, its macro rows cannot all be realized as positive word maps at the same forcing d by coefficient matching with lengths h_i. The obstruction persists under closed rescalings Y_i=3^beta_i Z_i with integral beta_i, when matched target lengths are h_i+beta_(i+1)-beta_i>0.

**Standing.** Author-recorded proof, tier 0. No independent review or Lean warrant is claimed.

The [[theory/g0_cycles/L11665_local_run_carry_obstruction/_proof|argument]] gives the exact hypotheses and scope.

**Evidence.** Run `uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/signed_carry_transducer/evidence/main.py`. The [[research/g0_cycles/nonaffine_words/signed_carry_transducer/evidence/_index|replay contract]] distinguishes finite witness checks from the written general argument.

## Roadmap

The stated result is proved at tier 0. The [[research/g0_cycles/nonaffine_words/signed_carry_transducer/_index|ordinary-source sketch]] retains its separate coverage gap.
