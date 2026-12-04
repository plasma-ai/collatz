---
name: theory/models_computation/ordered_phase_cover/L11022_stopping_subset_language
desc: "A safe stopping-subset language handles arbitrary height, while universal integer avoidance is equivalent to full Collatz."
tags: []
sources: []
id: L11022
statement: |
  The map from subsets T of {1,...,M-1} to the odd residue
  -sum_i 3^(-i-1)2^d_i modulo 2^M, where 0=d_0<...<d_k lists {0} union T,
  is bijective. Its sublanguage |T|>=ceil(15(M-1)/28) has the exact
  binomial-tail cardinality and entropy bound stated in the proof.
  Every phase of a nonterminal ordinary cycle of minimum h>=3 and
  maximum X belongs at all M>=16(ceil(log_2(X/h))+1) with 2^M>X.
  A positive odd integer belongs for all sufficiently large M exactly
  when its orbit never reaches 1. Thus universal eventual avoidance
  is equivalent to full Collatz, not merely to cycle exclusion.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T10:52:00Z
updated: 2026-10-29T11:06:37Z
---

# theory/models_computation/ordered_phase_cover/L11022_stopping_subset_language

[[theory/models_computation/ordered_phase_cover/_index|..]]

[[theory/models_computation/ordered_phase_cover/L11022_stopping_subset_language/_proof|_proof]]: Stopping-subset bijection, safe all-height count and the exact scope of universal avoidance.

***

The map from subsets T of {1,...,M-1} to the odd residue
-sum_i 3^(-i-1)2^d_i modulo 2^M, where 0=d_0<...<d_k lists {0} union T,
is bijective. Its sublanguage |T|>=ceil(15(M-1)/28) has the exact
binomial-tail cardinality and entropy bound stated in the proof.
Every phase of a nonterminal ordinary cycle of minimum h>=3 and
maximum X belongs at all M>=16(ceil(log_2(X/h))+1) with 2^M>X.
A positive odd integer belongs for all sufficiently large M exactly
when its orbit never reaches 1. Thus universal eventual avoidance
is equivalent to full Collatz, not merely to cycle exclusion.

**Standing:** Proved, tier 0 (author-recorded). No independent examination or kernel proof is claimed.

**Dependency roles.** The proof derives the residue identity directly from the original unit equations; no external premise is used.

The [proof](_proof.md) separates language construction from the unknown real-window estimate. The full Collatz implication is not adopted as a replacement cycle target.

The [[research/models_computation/ordered_phase_cover/evidence/_index|shared evidence]] checks the stated
finite domains and controls. From the repository root, run:

```sh
uv run --no-sync python wiki/research/models_computation/ordered_phase_cover/evidence/native_windows.py
```

Its `--quick` mode omits the largest cells. Finite tests do not establish
uniform exclusion or promote verification standing.

## Roadmap

The [[research/models_computation/ordered_phase_cover/sketch|complete cycle-exclusion sketch]] retains the
uniform native-count, arbitrary-height, noncoprime, nonidentity-order and
strict ordinary-descent obligations. No whole-cycle or divergence result
is asserted here.
