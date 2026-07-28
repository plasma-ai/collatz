---
name: g2_divergence/div/L534_corset_pivot_enemy_form/evidence
desc: |
  Fresh exact checks for L534: the empty-band crossover, non-hover
  cap, logarithmic closing comparison, and capacity-honesty display.
tags: []
sources: []
created: 2026-07-26T00:00:00Z
updated: 2026-07-27T15:17:28Z
---

# g2_divergence/div/L534_corset_pivot_enemy_form/evidence

[[g2_divergence/div/L534_corset_pivot_enemy_form/_index|..]]

[[g2_divergence/div/L534_corset_pivot_enemy_form/evidence/main.py|main.py]]: Exact
arithmetic around the claim's fragile boundaries: the a = 3/4
empty-band crossover by scan and by the cross-multiplied all-j >= 32
certificate, the exact 2/3-rate non-hover cap with its <= j
consequence, dyadic-block p-series certificates for the closing
logarithmic cap at eps = 1 and 2, and the j/18 capacity-envelope
display from L330(b)'s constants at slope a = 1/3.

[[g2_divergence/div/L534_corset_pivot_enemy_form/evidence/verify/_index|verify/]]: Independent second-route attack on the complete L534 enemy-form row.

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
