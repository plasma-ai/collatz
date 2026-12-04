# Exact finite relation inputs

Ordinary seeds, cut lists and integer relation coefficients for deterministic reconstruction of the declared finite witnesses.

These are exact inputs selected by finite integer relation and return
searches. They are not cached verification output.

- [Balanced relations](balanced_relations.json) contains the map,
  ordinary source, cuts and coefficients of all 90 retained relations.
  Their formal/genuine status and complete first failure are recomputed.
- [Rank-one banks](rank_one_banks.json) contains the seven sources,
  cut lists and shifts whose entire genuine cosets are optimized.
- [Coset banks](coset_banks.json) contains all 28 finite banks for the
  rank and evaluation/kernel index split, including those seven.
- [Singleton banks](singleton_banks.json) contains seven selected
  banks with a singleton first split, for the minors and spacing checks.
- [Comb selections](comb_selections.json) contains twelve selections
  from four convergent integer histories, with their lower cutoffs.
  Different cutoffs can select the same bank. The verifier checks each
  cut's global pd condition and the exact nested contacts directly.

The cofactor-95 witness, raw-content witnesses and symbolic family
parameters are short exact inputs stated in the owning mathematical
pages and repeated explicitly in the entry point.
No private search state is needed to reconstruct them.
