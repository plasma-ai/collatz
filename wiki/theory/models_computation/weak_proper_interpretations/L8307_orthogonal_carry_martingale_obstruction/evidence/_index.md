---
name: theory/models_computation/weak_proper_interpretations/L8307_orthogonal_carry_martingale_obstruction/evidence
desc: "Exact signed-cycle, carry-martingale and peripheral residue checks for the orthogonal exclusion."
tags: []
sources: []
created: 2026-10-28T04:00:00Z
updated: 2026-10-28T04:03:29Z
---

# theory/models_computation/weak_proper_interpretations/L8307_orthogonal_carry_martingale_obstruction/evidence

[[theory/models_computation/weak_proper_interpretations/L8307_orthogonal_carry_martingale_obstruction/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L8307_orthogonal_carry_martingale_obstruction/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/weak_proper_interpretations/L8307_orthogonal_carry_martingale_obstruction/evidence/main.py
```

The deterministic driver uses integer and rational arithmetic. It checks
the multiplication-by-three cycle through residue one modulo 2^j for
3<=j<=16, the exact carry expansion and martingale variance identity on
every word through length ten, and five centered permutation examples at
moduli 5,7,11,13,17. Each example has a peripheral carry section, positive
reward variance and a retained actual integer violating the necessary
odd-tail inequality. Bounded cycles of both control maps are checked.

The run takes seconds and uses the shared tools package. It writes no
outputs, uses no solver, and retains checks under optimized Python. These
are finite interface checks. The general covariance support lemma,
all-order cycle argument and use of L8306 are in the written proof.
