---
name: theory/g1_tower/L591_linear_forms_import_row/evidence
desc: |
  Runnable exact-arithmetic checks for the linear-forms import row:
  source digests, specialization constants, certified near-convergent
  brackets, degeneracies, and planted false bounds.
tags: []
sources: []
created: 2026-07-29T19:00:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/g1_tower/L591_linear_forms_import_row/evidence

[[theory/g1_tower/L591_linear_forms_import_row/_index|..]]

[[theory/g1_tower/L591_linear_forms_import_row/evidence/main.py|main.py]]: ...

[[theory/g1_tower/L591_linear_forms_import_row/evidence/results.json|results.json]]: ...

***

`main.py` uses only Python's standard library and exact integers or
`fractions.Fraction`.  It does not numerically test the imported
theorems.  From this directory:

```sh
python3 main.py
```

The committed manifest `assets/SHA256SUMS` is always checked against the
page's pins; `--frozen <dir>` additionally verifies the frozen source
PDFs byte-for-byte (they ride the mint packet until shelf placement).

The output destination may be changed with `--output`; by default it is
`results.json` beside the driver.
