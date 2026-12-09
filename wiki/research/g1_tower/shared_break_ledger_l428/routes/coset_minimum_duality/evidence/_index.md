---
name: research/g1_tower/shared_break_ledger_l428/routes/coset_minimum_duality/evidence
desc: |
  The First-probe driver: exact canonical bad-set profiles at
  M = 3^6..3^16 and at the period-1705 S-unit rung, the head checks
  (torsion realizer 4 at j = period-1; pole 1 at offset 370), the exact
  3^n-face counting law, the polynomial break, and the honest UNDEFINED
  on the incidence subtest (four contract slots missing on the route).
tags: []
sources: []
created: 2026-07-30T06:40:00Z
updated: 2026-12-09T06:58:27Z
---

# research/g1_tower/shared_break_ledger_l428/routes/coset_minimum_duality/evidence

[[research/g1_tower/shared_break_ledger_l428/routes/coset_minimum_duality/_index|..]]

[[research/g1_tower/shared_break_ledger_l428/routes/coset_minimum_duality/evidence/probe.py|probe.py]]: ...

***

`probe.py` (enrolled as `# evidence: entry`) uses only Python's standard
library and exact integer arithmetic. From the repository root:

```sh
uv run --no-sync python wiki/research/g1_tower/shared_break_ledger_l428/routes/coset_minimum_duality/evidence/probe.py
```

It computes, exactly: the twelve height profiles (`min = 4`,
`argmin = [period − 1]` at every `3^n`, `n = 6..16`; `min = 1`,
`argmin = [370]` at the S-unit rung `7153 = |2^19 − 3^12|`, period 1705),
the closed-form `3^n`-face law
`|Bad_{3^n}(H)| = floor((2^H+5)/9) + floor((2^H+4)/9)` against the walked
profiles, the polynomial break at `c_0 = 10^6, p = 10` (first failure
`H = 87`, hosted in range since `2^87 < 3^55`), and the S-unit face's
index-4 density; the incidence subtest prints `UNDEFINED` because the
route's First-probe contract omits the four slots the predicate needs
(named in the probe verdict on the route page).  Exit 0 = green.

Outputs (the height-byte profiles and the results JSON) land in `output/`
beside the driver — zero evidentiary weight, regenerated on every run.
