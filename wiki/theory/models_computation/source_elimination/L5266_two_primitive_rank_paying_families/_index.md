---
name: theory/models_computation/source_elimination/L5266_two_primitive_rank_paying_families
desc: "Two explicit progressions have primitive incoming mergers before any forward rank decrease, including a family outside the earlier packet form."
tags: []
sources: []
id: L5266
statement: >-
  For every integer j>=0, family A has n=1317690363+103079215104j, p=950880807+74384733888j and literal forward words OOEOOEOOEOEOOEOOEOOEOOEOOEOEOOOOEE and OOOEO, meeting at clocks 34 and 5 at 2406917045+2*3^23j, with rho(pi(p))<8rho(pi(n))/9 and Q^11(pi(n))=Q(pi(p)). Family B has n=48127+25165824j, p=n-2 and words OOOOOOOOOOEOOEEEOEEEO and OEEOOOOOOOEOOOEOEOOEE, meeting at clocks 21 and 21 at 109766+57395628j, with rho(pi(p))<2rho(pi(n))/3 and Q^4(pi(n))=Q^5(pi(p)). Each meeting is the first intersection of the displayed prefixes for every j, and no original state through its meeting has smaller rank than the original. The signed cochain norm bounds are respectively 12 and 9. In family B, v2(n+5)=2, so it is outside n=2^(3l+1)C-5 for l>=1 and odd C. No coverage beyond these progressions is asserted.
status: proved
tier: 0
depends_on: [L5150, L5250, L5264]
created: 2026-10-27T00:40:00Z
updated: 2026-10-27T00:52:52Z
---

# theory/models_computation/source_elimination/L5266_two_primitive_rank_paying_families

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L5266_two_primitive_rank_paying_families/_proof|_proof]]: Two explicit progressions have primitive incoming mergers before any forward rank decrease, including a family outside the earlier packet form.

***

The [proof](_proof.md) is author-recorded, tier 0. Its scope is the
displayed statement; it supplies no universal source selector.

**Dependency roles.** [[theory/models_computation/sparse_transport/L5150_positive_core_reduction/_index|L5150 supplies pi, Q and the canonical rank]]. [[theory/models_computation/source_elimination/L5250_finite_source_stages/_index|L5250 converts the two quotient clocks and rank contraction into a summable signed correction]]. [[theory/models_computation/source_elimination/L5264_rank_aware_inverse_normalization/_index|L5264 supplies the carry identity and literal guard implication]].

## Roadmap

The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/inverse_word_selection|source-selection argument]]
states the remaining implication and the exact limits of these operations.

## Evidence

From the repository root run:

    uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/inverse_words/main.py

The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/inverse_words/_index|evidence description]]
separates finite checks from the written reductions for all parameters.
