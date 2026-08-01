---
name: spine_potential/L315_reaching_one_iff_kills/leads/anchor_coordinate_sufficiency/evidence
desc: |
  Exact stdlib checks for the anchor-coordinate sufficiency lead: deposit and
  storage identities, the missing-horn word, realized B1 displays, cycle and
  sign controls, the Section-10 equivalence mechanisms (anchor split and
  floor, cylinder runs, ledger increments, realized pigeonhole ladder,
  cycle-realizer pairing), and a fail-closed planted-mutation audit.
tags: []
sources: []
created: 2026-07-31T00:00:00Z
updated: 2026-07-31T00:00:00Z
---

# spine_potential/L315_reaching_one_iff_kills/leads/anchor_coordinate_sufficiency/evidence

[[spine_potential/L315_reaching_one_iff_kills/leads/anchor_coordinate_sufficiency/_index|..]]

[[spine_potential/L315_reaching_one_iff_kills/leads/anchor_coordinate_sufficiency/evidence/main.py|main.py]]: ...

[[spine_potential/L315_reaching_one_iff_kills/leads/anchor_coordinate_sufficiency/evidence/mutation_audit.py|mutation_audit.py]]: ...

***

Run the deterministic exact battery with

```sh
python main.py /tmp/anchor-coordinate-output
```

or use `--quick` for the smaller census caps. Output defaults beside the
driver and may be redirected positionally. Every comparison deciding a
criticality sign uses integer powers; the displayed truncation \(1.5849\)
occurs only in a control deliberately required to disagree with the exact
decision at \((p,k)=(1054,665)\).

The main driver invokes the planted-mutation audit automatically. It plants
twenty-three defects across all ten top-level checks and requires each
mutated subprocess to fail through an exit-determining assertion. Computation
is finite evidence only.
