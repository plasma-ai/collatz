---
name: g2_divergence/div/L534_corset_pivot_enemy_form/evidence
desc: |
  Fresh exact checks for L534: the empty-band crossover, non-hover
  cap, logarithmic closing comparison, and capacity-honesty display.
tags: []
sources: []
created: 2026-07-26T00:00:00Z
updated: 2026-07-26T07:16:47Z
---

# g2_divergence/div/L534_corset_pivot_enemy_form/evidence

[[g2_divergence/div/L534_corset_pivot_enemy_form/_index|..]]

[[g2_divergence/div/L534_corset_pivot_enemy_form/evidence/main.py|main.py]]: ...

***

`main.py` is deterministic and uses Python standard-library exact integer and
`Fraction` arithmetic through the shared `tools` evidence harness.  Both the
standard quick flag and the default run execute the same inexpensive checks:

```sh
python evidence/main.py --quick
python evidence/main.py
```

Expected runtime is below one second.  Exit 0 means the finite arithmetic
checks pass; the nonnegative-series implication is the analytic proof in
`_proof.md`.
