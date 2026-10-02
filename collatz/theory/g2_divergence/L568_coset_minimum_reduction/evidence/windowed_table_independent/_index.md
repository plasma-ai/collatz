---
name: theory/g2_divergence/L568_coset_minimum_reduction/evidence/windowed_table_independent
desc: Frozen historical reconstruction of the 18 anchored rung/sign windowed-table rows by two structurally disjoint legs (forward doubling, reverse halving), CSVs byte-identical to each other and to the committed table; convention ledger, dual readings, mutation controls, consistency rider. Exact integers only; the six sublegs run green (byte-identical digests across disjoint routes) while the aggregate diverges at its frozen convention pin -- the maintained pin is the convention leg beside it.
tags: []
sources: []
created: 2026-07-30T04:42:27Z
updated: 2026-09-05T00:54:50Z
---

# theory/g2_divergence/L568_coset_minimum_reduction/evidence/windowed_table_independent

[[theory/g2_divergence/L568_coset_minimum_reduction/evidence/_index|..]]

[[theory/g2_divergence/L568_coset_minimum_reduction/evidence/windowed_table_independent/README|README]]: Rerun recipe and conventions for the independent windowed-table harness: the frozen-pin extraction, the exact aggregate invocation and its byte-identity gate, the bounded non-gating consistency rider, the exact-arithmetic and structural-disjointness discipline, the forced (3,2) spine-start convention finding, and the three failing mutation inputs.

[[theory/g2_divergence/L568_coset_minimum_reduction/evidence/windowed_table_independent/alternative_halving.csv|alternative_halving.csv]]: ...

[[theory/g2_divergence/L568_coset_minimum_reduction/evidence/windowed_table_independent/alternative_halving_scan.py|alternative_halving_scan.py]]: ...

[[theory/g2_divergence/L568_coset_minimum_reduction/evidence/windowed_table_independent/consistency_riders.json|consistency_riders.json]]: ...

[[theory/g2_divergence/L568_coset_minimum_reduction/evidence/windowed_table_independent/consistency_riders.py|consistency_riders.py]]: ...

[[theory/g2_divergence/L568_coset_minimum_reduction/evidence/windowed_table_independent/convention_audit.py|convention_audit.py]]: ...

[[theory/g2_divergence/L568_coset_minimum_reduction/evidence/windowed_table_independent/convention_ledger.json|convention_ledger.json]]: ...

[[theory/g2_divergence/L568_coset_minimum_reduction/evidence/windowed_table_independent/indexed_b1_alternative.csv|indexed_b1_alternative.csv]]: ...

[[theory/g2_divergence/L568_coset_minimum_reduction/evidence/windowed_table_independent/leg_a_doubling_scan.py|leg_a_doubling_scan.py]]: ...

[[theory/g2_divergence/L568_coset_minimum_reduction/evidence/windowed_table_independent/leg_b_reverse_halving.py|leg_b_reverse_halving.py]]: ...

[[theory/g2_divergence/L568_coset_minimum_reduction/evidence/windowed_table_independent/main.py|main.py]]: ...

[[theory/g2_divergence/L568_coset_minimum_reduction/evidence/windowed_table_independent/mutation_controls.py|mutation_controls.py]]: ...

[[theory/g2_divergence/L568_coset_minimum_reduction/evidence/windowed_table_independent/mutation_results.json|mutation_results.json]]: ...

[[theory/g2_divergence/L568_coset_minimum_reduction/evidence/windowed_table_independent/runtime.txt|runtime.txt]]: ...

[[theory/g2_divergence/L568_coset_minimum_reduction/evidence/windowed_table_independent/windowed_table.csv|windowed_table.csv]]: ...

***

An independent windowed-table harness: the 18 anchored rung/sign
rows are reconstructed from the frozen pin by two legs that share no
enumeration direction, transition primitive, or stopping rule —
forward doubling from the offset-zero anchor and reverse halving
from the far offset — and the aggregate passes only when both
generated CSVs are byte-identical to the committed table, the frozen
convention pins hold, the dual readings reproduce their artifacts,
and all three mutation controls fire. The leg is preserved as the
frozen historical leg: its six sublegs run green with byte-identical
window-table digests across the disjoint routes, while the aggregate
exits 1 at its frozen convention pin — `convention_audit.py` requires
a card literal the repaired card deleted — and the maintained
semantic pin lives beside it at
[[theory/g2_divergence/L568_coset_minimum_reduction/evidence/windowed_table_convention/_index|evidence/windowed_table_convention/]].
The table is an exact anchored
b = 0 product, not an exhaustive index-carrying family table; the
README carries the rerun recipe and the recorded convention finding.
The evidence runner lists this leg as a supervised run and never starts
it: the invocation needs the pinned extraction first, which the runner
cannot supply, and the aggregate exits 1 against the repaired card.
