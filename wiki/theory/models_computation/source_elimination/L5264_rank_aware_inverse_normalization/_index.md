---
name: theory/models_computation/source_elimination/L5264_rank_aware_inverse_normalization
desc: "Inverse-run and whole-block replacements retain integrality and decrease canonical rank, with explicit limits at large remaining odd depth."
tags: []
sources: []
id: L5264
statement: >-
  Let I_a(z)=(2^a z-1)/3 for a>=1 and let rho(p)=(2/3)^nu(p+1) for a positive odd p with nu=v3(p+1). In a legal finite inverse-macro word ending at p, at a position with k odd inverses remaining, replacing a by 1+(a-1 mod 2*3^(k+nu-1)) gives a positive odd terminal p'<=p with v3(p'+1)>=nu and rho(p')<=rho(p), strictly if the exponent changes. Using period 2*3^(k+nu) preserves the exact terminal valuation. Successive replacements may recompute nu. Every odd p has a canonical ancestor rho(p)-1 after exactly nu further inverse O letters. More generally replacing the carry A of an r-letter, k-odd inverse block by B>A, before a fixed suffix of length l with s odd inverses, preserves integrality and lowers terminal rank if 3^(k+s+nu) divides B-A and the complete word still ends in inverse O. Such a nonzero safe replacement requires 3^(s+nu)<2^(r-k). These operations assert no bound on total odd depth or existence of a paying word.
status: proved
tier: 0
depends_on: [L5150, L5261]
created: 2026-10-27T00:40:00Z
updated: 2026-10-27T00:52:52Z
---

# theory/models_computation/source_elimination/L5264_rank_aware_inverse_normalization

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L5264_rank_aware_inverse_normalization/_proof|_proof]]: Inverse-run and whole-block replacements retain integrality and decrease canonical rank, with explicit limits at large remaining odd depth.

***

The [proof](_proof.md) is author-recorded, tier 0. Its scope is the
displayed statement; it supplies no universal source selector.

**Dependency roles.** [[theory/models_computation/sparse_transport/L5150_positive_core_reduction/_index|L5150 supplies the canonical positive fibers and their rank]]. [[theory/models_computation/source_elimination/L5261_clock_charge_cut_obstructions/_index|L5261 supplies final integrality implying every literal inverse guard]].

## Roadmap

The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/inverse_word_selection|source-selection argument]]
states the remaining implication and the exact limits of these operations.

## Evidence

From the repository root run:

    uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/inverse_words/main.py

The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/inverse_words/_index|evidence description]]
separates finite checks from the written reductions for all parameters.
