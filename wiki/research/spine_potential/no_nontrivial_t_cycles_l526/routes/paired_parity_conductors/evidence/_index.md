---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/paired_parity_conductors/evidence
title: Exact checks for paired parity conductors
desc: |
  Reconstructs the named rational and signed controls, complete paired
  carry identities, reciprocal denominator cost, the 320-row finite
  conductor comparison and the literal two-period word at (20,21).
tags: []
sources: []
created: 2026-10-21T21:26:17Z
updated: 2026-12-04T04:00:12Z
---

# Exact checks for paired parity conductors

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/paired_parity_conductors/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/paired_parity_conductors/evidence/main.py|main.py]]: ...

***

The entry point main.py uses exact Python integers and fractions and
the repository Checker. Run it from the repository root with:

    uv run --no-sync python \
      wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/paired_parity_conductors/evidence/main.py

The default is the full check; there is no reduced mode. Expected
runtime is a few seconds. It exits nonzero for a failed obligation,
including under optimized Python.

The retained inputs in assets/controls.json name the two complete
small rational words, their expected conductors and carries, the
positive modular representatives, and the two-period parameters.
The checker rebuilds every rational itinerary and all-cut content,
the product and cleared closure, the original common-conductor gcd,
the signed and nonperiodic integer-lift controls, and the complete
reciprocal denominator. It separately rebuilds the literal long
word and compares its complementary carry with the geometric formula.

The 320 strict comparisons at the least positive height for
3 <= K <= 322 cover every positive cell with K >= 2, K < A < 2K
and A < 512, by the monotonicity proof on the owning page. The
endpoint and analytic base comparisons are checked exactly. This is
a complete finite remainder, not a cycle census.

The all-parameter paired identities, analytic tail, affine-coordinate
uniqueness and two-period bounds are proved in the prose. Finite
checks confer no independent tier, no integer-transfer theorem and
no unrestricted-cycle exclusion. The analytic tail retains the
owning page's L328/Rhin qualification.

`assets/README.md` describes the files in `assets/`.
