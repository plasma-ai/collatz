---
name: research/g0_cycles/shared_integer_values/cyclic_algebra/evidence/util
desc: Exact arithmetic and finite enumerators used by the cyclic-algebra evidence entry point.
---

# research/g0_cycles/shared_integer_values/cyclic_algebra/evidence/util

***

`common.py` supplies capped words, exact cyclic values and rotations.
The norm helpers construct concrete polynomial representatives and exact
divisions. The grouped-value helpers use the same rational or integer rows.
The signed-graph helpers enumerate every reachable successor and reject
cutoffs before claiming a complete finite exclusion. The owning evidence
entry point specifies the asserted domains and checks all required results.
