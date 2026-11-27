---
name: theory/g1_tower/L3611_maximal_subtraction_suffix/evidence
desc: Exact finite subtraction tests covering maximal surviving suffixes, erased last bits, and the distinct behavior of an unnecessarily high common cut.
tags: []
sources: []
created: 2026-10-27T03:07:55Z
updated: 2026-10-27T03:07:55Z
---

# theory/g1_tower/L3611_maximal_subtraction_suffix/evidence

[[theory/g1_tower/L3611_maximal_subtraction_suffix/_index|..]]

[[theory/g1_tower/L3611_maximal_subtraction_suffix/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3611_maximal_subtraction_suffix/evidence/main.py
```

The deterministic integer check covers 1<=z<=2047 and
1<=b<=min(z,79), inspecting every original maximal one-run. It takes
about a second. It verifies the finite stated domain and a counterexample
to extending the conclusion to an arbitrary higher common cut.
The universal statement rests on the written proof. The checker
retains its guards under Python optimization.
