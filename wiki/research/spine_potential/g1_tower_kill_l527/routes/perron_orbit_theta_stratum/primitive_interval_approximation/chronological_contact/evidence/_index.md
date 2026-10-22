---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/chronological_contact/evidence
title: Exact chronological-contact checks
desc: |
  Exact ordered contact, primitive and zero equations, integer
  reconstruction, literal precision, correlated global height,
  denominator loss and a signed equality control.
tags: []
sources: []
created: 2026-10-20T00:00:00Z
updated: 2026-10-20T20:21:57Z
---

# Exact chronological-contact checks

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/chronological_contact/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/chronological_contact/evidence/main.py|main.py]]: ...

***

The author entry point `main.py` reconstructs all its finite
inputs explicitly. Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/chronological_contact/evidence/main.py
```

Default and `--quick` have identical coverage and normally finish
within a few seconds. Arithmetic uses exact Python integers and
Fraction, without parallel computation. The direct mathematical
code is `main.py`; runtime imports also include `tools.Checker`
and `tools.evidence_parser` with their ordinary package
initialization, and the Python standard library. The repository
environment is specified by `pyproject.toml` and `uv.lock`.
No private input, discovery record, external source or other
evidence program is consumed. Every failed check exits nonzero,
including under `python -O`.

The inputs include two mixed parity windows, an all-one window,
identically zero contact equations, five rational endpoints with
both parities, a nonuniform rectangular box, and the period
`1^6 0` with literal signed seed -665/601. The checker verifies:

- Primitive row content, maximum entries and exact zero equations.
- Integral reconstruction, contact order and coefficient height.
- Literal inverse iteration, the fixed odd-denominator relation,
  guaranteed precision and exact unequal error/tail valuations.
- The global transport identity and its weighted height bound.
- Its exact composition with the variable-run coordinates,
  retaining their interval precision gain.
- Valuation and size losses after evaluated gcd cancellation.
- A rectangular image-count collision and its reconstructed row.
- Mutations that break contact or the literal carry, and an
  order change preserving the total odd count.
- A nonzero evaluated row whose literal form is exactly zero,
  with equal error and tail valuations; and a recovered height
  drop for which the global bound is strictly cheaper.

Rational elimination constructs finite witnesses only. It is not
an algorithm asserted to meet the asymptotic weight bound. The
rectangular example checks the actual image and row; the general
count is proved on the owning page. No finite check establishes
the universal profile inequality, infinite DIV*/TENDING membership,
evaluated escape or L527. The infinite controls are proved in
the linked mathematical account rather than inferred from a
truncated word.
