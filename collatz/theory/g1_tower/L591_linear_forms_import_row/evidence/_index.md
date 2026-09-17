---
name: theory/g1_tower/L591_linear_forms_import_row/evidence
desc: |
  Runnable exact-arithmetic checks for the linear-forms import row:
  specialization constants, certified near-convergent brackets,
  degeneracies, and planted false bounds.
tags: []
sources: []
created: 2026-07-29T19:00:00Z
updated: 2026-09-09T05:20:38Z
---

# theory/g1_tower/L591_linear_forms_import_row/evidence

[[theory/g1_tower/L591_linear_forms_import_row/_index|..]]

[[theory/g1_tower/L591_linear_forms_import_row/evidence/main.py|main.py]]: ...

***

`main.py` uses only Python's standard library and exact integers or
`fractions.Fraction`.  It does not numerically test the imported
theorems.  From this directory:

```sh
python3 main.py
```

The source PDFs are held on their library cards and are not read by the
driver.

The output destination may be changed with `--output`; by default it is
disposable `output/results.json` beside the driver (zero evidentiary
weight; regenerated on every run).
