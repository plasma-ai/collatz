---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/real_escape/evidence
title: Exact controls for relative real escape
desc: |
  Recheck four retained rows, finite one-jump kernel bases, actual
  plateau counterexamples, and priced factor cancellation.
tags: []
sources: []
created: 2026-10-20T00:00:00Z
updated: 2026-10-20T15:01:13Z
---

# Exact controls for relative real escape

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/real_escape/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/real_escape/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/real_escape/evidence/main.py
```

The default and `--quick` both check the complete declared set.
Dependencies are Python's standard library and the repository's
`tools.Checker` and `evidence_parser`. Expected runtime is under
thirty seconds. A failed obligation returns nonzero, including
under `python -O`. No cached result or search output is consumed.

The four retained rows come from
`primitive_interval_approximation/evidence/assets/witnesses.json`;
they are resolved relative to the entry point. Their original
word and discovery provenance remains on the parent evidence page.
The two positive 512-run rows must pass the relative criterion,
and the two short wrong-sign controls must fail it. All contacts
and signs are recomputed exactly.

The checker independently builds the one-jump coefficient sequence
and normalized matrices at M=12,24,48, checks the displayed kernel
basis, and verifies completeness by rational rank. At actual depths
15 and 20, it checks formal contact and the all-row upper bound
against 2^(-M/8) by raising to the eighth power. The height-one
row passes the relative criterion before and after monomial
cancellation.

At depth eight it constructs rows with one and two common factors
3^8 z-2^10, verifies their evaluated zeros and unchanged contact,
and checks exact division and the coefficient and weighted-norm
bounds. Changing a constant coefficient is an explicit corruption
control for contact, kernel membership and divisibility.

These are finite checks of the interfaces and counterfamily
instances. The universal kernel classification and failure of
the absolute supplier follow from the displayed mathematical
proofs on the owning page. Neither a uniform relative selector,
an infinite realizer exclusion, nor an independent tier is claimed.
