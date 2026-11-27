---
name: theory/models_computation/source_elimination/L5267_fixed_precision_pruning_failure
desc: "Smaller canonical inverse values in a fixed ternary residue cannot dominate every continuation, even in one positive incoming tree."
tags: []
sources: []
id: L5267
statement: >-
  For every M>=1 there are a positive odd meeting z and two canonical odd inverse heads x<y with v3(y-x)=M, both reaching z, such that their common legal next inverse macro I_2 reverses canonical rank order and a further legal inverse O tail from y reaches a canonical head p<x while the same tail is illegal from x. One explicit construction is P=2*3^M, s=2P+M+2, z the positive odd representative of (3^(s+2)-1)*2^(-(P+3)) modulo 3^(s+3), x=I_2(z), y=I_(P+2)(z). Then v3(I_2(x)+1)=M-1 and v3(I_2(y)+1)=s. This refutes pointwise same-continuation dominance from fixed residue precision and numerical order; it makes no comparison of minima over all alternative continuations and no claim about prepayment originals.
status: proved
tier: 0
depends_on: [L5150, L5264]
created: 2026-10-27T00:40:00Z
updated: 2026-10-27T00:52:52Z
---

# theory/models_computation/source_elimination/L5267_fixed_precision_pruning_failure

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L5267_fixed_precision_pruning_failure/_proof|_proof]]: Smaller canonical inverse values in a fixed ternary residue cannot dominate every continuation, even in one positive incoming tree.

***

The [proof](_proof.md) is author-recorded, tier 0. Its scope is the
displayed statement; it supplies no universal source selector.

**Dependency roles.** [[theory/models_computation/sparse_transport/L5150_positive_core_reduction/_index|L5150 supplies canonical rank]]. [[theory/models_computation/source_elimination/L5264_rank_aware_inverse_normalization/_index|L5264 supplies the inverse macros and the costed canonical tail]].

## Roadmap

The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/inverse_word_selection|source-selection argument]]
states the remaining implication and the exact limits of these operations.

## Evidence

From the repository root run:

    uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/inverse_words/main.py

The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/inverse_words/_index|evidence description]]
separates finite checks from the written reductions for all parameters.
