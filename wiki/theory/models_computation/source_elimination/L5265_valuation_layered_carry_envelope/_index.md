---
name: theory/models_computation/source_elimination/L5265_valuation_layered_carry_envelope
desc: "A finite maximum-carry recurrence decides canonical-rank payment at fixed incoming clock and odd count."
tags: []
sources: []
id: L5265
statement: >-
  Let S_(r,k) be the carries of length-r, k-odd parity words beginning with O, and M_(r,k,nu)(c)=max{A in S_(r,k): A=c mod 3^(k+nu)}, with absence denoted by minus infinity. Then M obeys the append-E/append-O recurrence in the proof. For a positive integer meeting z, a rank threshold R>2, and fixed r>=k>=1, there is a legal odd incoming head of rank <R with these clock and odd counts if and only if for some integer nu>=0 with 2^(nu+1)<R the entry A_nu=M_(r,k,nu)(2^r z+3^k mod 3^(k+nu)) exists and 2^nu(2^r z-A_nu+3^k)<R*3^(k+nu). This is exact at fixed r,k, with precision growing as k+nu; no bound or successful-row selection along an orbit is asserted.
status: proved
tier: 0
depends_on: [L5150, L5264]
created: 2026-10-27T00:40:00Z
updated: 2026-10-27T00:52:52Z
---

# theory/models_computation/source_elimination/L5265_valuation_layered_carry_envelope

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L5265_valuation_layered_carry_envelope/_proof|_proof]]: A finite maximum-carry recurrence decides canonical-rank payment at fixed incoming clock and odd count.

***

The [proof](_proof.md) is author-recorded, tier 0. Its scope is the
displayed statement; it supplies no universal source selector.

**Dependency roles.** [[theory/models_computation/sparse_transport/L5150_positive_core_reduction/_index|L5150 supplies the proper rank on positive fibers]]. [[theory/models_computation/source_elimination/L5264_rank_aware_inverse_normalization/_index|L5264 supplies the carry formula, guard implication and endpoint valuation bound]].

## Roadmap

The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/inverse_word_selection|source-selection argument]]
states the remaining implication and the exact limits of these operations.

## Evidence

From the repository root run:

    uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/inverse_words/main.py

The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/inverse_words/_index|evidence description]]
separates finite checks from the written reductions for all parameters.
