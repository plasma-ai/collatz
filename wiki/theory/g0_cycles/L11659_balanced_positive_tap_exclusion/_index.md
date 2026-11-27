---
name: theory/g0_cycles/L11659_balanced_positive_tap_exclusion
desc: "Balanced primitive words forbid positive constant-tap zero-carry prefix transport."
tags: []
sources: []
id: L11659
statement: |
  Let w=(e_j) be the word of a positive primitive odd integer cycle satisfying 3X_j+d=2^e_j X_(j+1), with K>1 and positive odd forcing d. Suppose for every length l the cyclic length-l exponent sums differ by at most one. Extend its prefixes S. There are no distinct offsets 0<=t_1<...<t_n<K, n>=2, positive constants gamma_i and integers H_j for all j such that sum_i gamma_i*2^S_(j-t_i)=2^H_j. Thus balanced words admit no nontrivial positive constant-tap zero-carry prefix transport.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T13:58:56Z
---

# theory/g0_cycles/L11659_balanced_positive_tap_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L11659_balanced_positive_tap_exclusion/_proof|_proof]]: Exact argument and scope of L11659.

***

**Statement.** Let w=(e_j) be the word of a positive primitive odd integer cycle satisfying 3X_j+d=2^e_j X_(j+1), with K>1 and positive odd forcing d. Suppose for every length l the cyclic length-l exponent sums differ by at most one. Extend its prefixes S. There are no distinct offsets 0<=t_1<...<t_n<K, n>=2, positive constants gamma_i and integers H_j for all j such that sum_i gamma_i*2^S_(j-t_i)=2^H_j. Thus balanced words admit no nontrivial positive constant-tap zero-carry prefix transport.

**Standing.** Author-recorded proof, tier 0. The
[[theory/g0_cycles/L11659_balanced_positive_tap_exclusion/_proof|exact argument]] retains its hypotheses. No independent
verification or Lean warrant is claimed.

**Evidence.** Run `uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/resonance_block_descent/evidence/main.py`.
The [[research/g0_cycles/nonaffine_words/resonance_block_descent/evidence/_index|replay contract]] states which exact inputs are replayed and which
claims have general written arguments.

## Roadmap

The [[research/g0_cycles/nonaffine_words/resonance_block_descent/_index|whole-source sketch]] keeps ordinary admission, target
selection, closure, nontriviality and the original primitive rank separate.
This statement supplies no uniform ordinary source coverage.
