---
name: theory/g1_tower/L3714_positive_real_graph_corrections/evidence
desc: Exact rational replay of original and depth graph corrections with complete products, retained normalization and signed and quinary periodic controls.
tags: []
sources: []
created: 2026-10-27T11:03:35Z
updated: 2026-10-27T11:03:35Z
---

# theory/g1_tower/L3714_positive_real_graph_corrections/evidence

[[theory/g1_tower/L3714_positive_real_graph_corrections/_index|..]]

[[theory/g1_tower/L3714_positive_real_graph_corrections/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3714_positive_real_graph_corrections/evidence/main.py
```

Use one thread and a 4 GiB memory ceiling; allow a few minutes. The optional
`--quick` selects degrees at most 32 and announces its reduced coverage.
The entry point uses Python integers and rational fractions and writes nothing.
The exact inputs in `assets/finite_cases.json` specify each ordinary source,
cut, marking, seed, degree and expected rational energy. They are finite
witnesses recomputed by the driver, not saved success output.

The checks retain every multiplier and product coefficient, independently
regroup the full multiplication, verify normalization and the final time,
and evaluate the positive coefficient certificate for the complete rational
trial. Original graphs, full depth runs with following returns, mixed returns,
and both periodic controls are included. The N=2 case checks an exact
geometric remainder; the improving polynomial trial checks its interior-zero
defect. These are author checks of finite constructions, not a cofinal bound
or independent verification of the theorem.
