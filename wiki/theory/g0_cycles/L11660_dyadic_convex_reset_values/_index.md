---
name: theory/g0_cycles/L11660_dyadic_convex_reset_values
desc: "Positive dyadic convex combinations represent exactly the interior integers in one odd congruence class."
tags: []
sources: []
id: L11660
statement: |
  Let X_0,...,X_(K-1) be nonconstant integers, and let G be the odd part of gcd_i(X_i-X_0). An integer y strictly between their minimum and maximum has a representation y=sum_i a_i X_i with every a_i a strictly positive dyadic rational and sum_i a_i=1 if and only if y is congruent to X_0 modulo G.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T13:58:56Z
---

# theory/g0_cycles/L11660_dyadic_convex_reset_values

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L11660_dyadic_convex_reset_values/_proof|_proof]]: Exact argument and scope of L11660.

***

**Statement.** Let X_0,...,X_(K-1) be nonconstant integers, and let G be the odd part of gcd_i(X_i-X_0). An integer y strictly between their minimum and maximum has a representation y=sum_i a_i X_i with every a_i a strictly positive dyadic rational and sum_i a_i=1 if and only if y is congruent to X_0 modulo G.

**Standing.** Author-recorded proof, tier 0. The
[[theory/g0_cycles/L11660_dyadic_convex_reset_values/_proof|exact argument]] retains its hypotheses. No independent
verification or Lean warrant is claimed.

**Evidence.** Run `uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/resonance_block_descent/evidence/main.py`.
The [[research/g0_cycles/nonaffine_words/resonance_block_descent/evidence/_index|replay contract]] states which exact inputs are replayed and which
claims have general written arguments.

## Roadmap

The [[research/g0_cycles/nonaffine_words/resonance_block_descent/_index|whole-source sketch]] keeps ordinary admission, target
selection, closure, nontriviality and the original primitive rank separate.
This statement supplies no uniform ordinary source coverage.
