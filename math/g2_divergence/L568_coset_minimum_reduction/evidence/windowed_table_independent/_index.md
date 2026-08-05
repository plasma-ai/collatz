---
name: g2_divergence/L568_coset_minimum_reduction/evidence/windowed_table_independent
desc: Independent reconstruction of the 18 anchored rung/sign windowed-table rows from the frozen pin, by two structurally disjoint legs (forward doubling scan and reverse halving from the far offset) whose CSVs must be byte-identical to each other and to the committed table; carries the convention ledger, the b = 1 indexed and halving-oriented dual readings, three firing mutation controls, and a bounded non-gating consistency rider. Exact integers only; aggregate prints LOT5_AGGREGATE PASS.
tags: []
sources: []
created: 2026-07-30T04:42:27Z
updated: 2026-08-05T02:50:54Z
---

# g2_divergence/L568_coset_minimum_reduction/evidence/windowed_table_independent

[[g2_divergence/L568_coset_minimum_reduction/evidence/_index|..]]

[[g2_divergence/L568_coset_minimum_reduction/evidence/windowed_table_independent/README|README]]: Rerun recipe and conventions for the independent windowed-table harness: the frozen-pin extraction, the exact aggregate invocation and its byte-identity gate, the bounded non-gating consistency rider, the exact-arithmetic and structural-disjointness discipline, the forced (3,2) spine-start convention finding, and the three failing mutation inputs.

[[g2_divergence/L568_coset_minimum_reduction/evidence/windowed_table_independent/alternative_halving.csv|alternative_halving.csv]]: ...

[[g2_divergence/L568_coset_minimum_reduction/evidence/windowed_table_independent/alternative_halving_scan.py|alternative_halving_scan.py]]: ...

[[g2_divergence/L568_coset_minimum_reduction/evidence/windowed_table_independent/consistency_riders.json|consistency_riders.json]]: ...

[[g2_divergence/L568_coset_minimum_reduction/evidence/windowed_table_independent/consistency_riders.py|consistency_riders.py]]: ...

[[g2_divergence/L568_coset_minimum_reduction/evidence/windowed_table_independent/convention_audit.py|convention_audit.py]]: ...

[[g2_divergence/L568_coset_minimum_reduction/evidence/windowed_table_independent/convention_ledger.json|convention_ledger.json]]: ...

[[g2_divergence/L568_coset_minimum_reduction/evidence/windowed_table_independent/indexed_b1_alternative.csv|indexed_b1_alternative.csv]]: ...

[[g2_divergence/L568_coset_minimum_reduction/evidence/windowed_table_independent/leg_a_doubling_scan.py|leg_a_doubling_scan.py]]: ...

[[g2_divergence/L568_coset_minimum_reduction/evidence/windowed_table_independent/leg_b_reverse_halving.py|leg_b_reverse_halving.py]]: ...

[[g2_divergence/L568_coset_minimum_reduction/evidence/windowed_table_independent/main.py|main.py]]: ...

[[g2_divergence/L568_coset_minimum_reduction/evidence/windowed_table_independent/mutation_controls.py|mutation_controls.py]]: ...

[[g2_divergence/L568_coset_minimum_reduction/evidence/windowed_table_independent/mutation_results.json|mutation_results.json]]: ...

[[g2_divergence/L568_coset_minimum_reduction/evidence/windowed_table_independent/runtime.txt|runtime.txt]]: ...

[[g2_divergence/L568_coset_minimum_reduction/evidence/windowed_table_independent/windowed_table.csv|windowed_table.csv]]: ...

***

An independent windowed-table harness: the 18 anchored rung/sign
rows are reconstructed from the frozen pin by two legs that share no
enumeration direction, transition primitive, or stopping rule —
forward doubling from the offset-zero anchor and reverse halving
from the far offset — and the aggregate passes only when both
generated CSVs are byte-identical to the committed table, the frozen
convention pins hold, the dual readings reproduce their artifacts,
and all three mutation controls fire. The table is an exact anchored
b = 0 product, not an exhaustive index-carrying family table; the
README carries the rerun recipe and the recorded convention finding.
