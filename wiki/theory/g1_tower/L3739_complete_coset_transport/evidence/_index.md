---
name: theory/g1_tower/L3739_complete_coset_transport/evidence
desc: Exact root-pair moments, full products, source transfers, mark filters and periodic controls.
tags: []
sources: []
created: 2026-10-28T05:41:08Z
updated: 2026-10-28T05:41:08Z
---

# theory/g1_tower/L3739_complete_coset_transport/evidence

[[theory/g1_tower/L3739_complete_coset_transport/_index|..]]

[[theory/g1_tower/L3739_complete_coset_transport/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g1_tower/L3739_complete_coset_transport/evidence/main.py
```

Default and `--quick` have identical coverage. The deterministic checker
uses standard-library exact arithmetic and the shared `tools` harness,
takes under ten seconds on an ordinary workstation, and writes nothing.
It tests finite obligations; the analytic reductions and infinite scopes
are proved in the owning pages. This is author evidence, not independent
verification. Every failed check is fatal even with Python optimization.

The driver reuses the Q(beta) arithmetic helper in
`wiki/theory/g1_tower/L3737_relative_return_transport/evidence/main.py`,
resolved by its relative corpus path. It checks the three fixed root-pair
cosines, two- and four-root products, 28 full residue transfers, all 1488
mark-selector cases, colored moments through order eight for sources
7 and 39, the projection counterexample, and signed/quinary controls.
It does not repeat the exploratory single-mode search.
