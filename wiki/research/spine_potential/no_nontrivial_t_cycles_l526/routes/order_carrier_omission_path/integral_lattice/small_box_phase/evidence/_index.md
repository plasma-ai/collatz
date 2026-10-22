---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/integral_lattice/small_box_phase/evidence
title: "Exact small-box and phase controls"
desc: |
  Exact tail comparisons and bounded lifting checks, the complete
  small-word coefficient-lattice box, and reconstruction of the
  large-gcd rational word and every coordinate of its phase separator.
  The checker uses original conductors and optimized-Python-safe checks.
tags: []
sources: []
created: 2026-10-20T22:17:00Z
updated: 2026-10-20T22:19:47Z
---

# Exact small-box and phase controls

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/integral_lattice/small_box_phase/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/integral_lattice/small_box_phase/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/integral_lattice/small_box_phase/evidence/main.py
```

The default is the full deterministic check, using standard-library
integers and fractions and the shared `Checker`. Runtime is about ten
seconds; a nonzero exit reports failure. The retained inputs are
`assets/controls.json`; no cached output, external source or optimizer
is an input.

The checked scope is:

- Both exact integer comparisons at 2048 used by the all-period
  height proof; its monotonicity step is a written proof.
- All 788 odd-pair local residual cases with integer box bounds
  1 through 12 and the stated exponent cutoff. The retained
  nonzero-residual control checks why that cutoff is necessary.
- All 305 positive-cell compositions with lengths 2 through 5
  and exponent sum between \(K+1\) and \(2K\), including all
  61047 coefficient vectors in \(\{-1,0,1\}^K\). Exact Gaussian
  inversion checks the row-lattice membership and cyclic quotient
  against the independently computed modular prefix map. Every
  proper two-arc split is also checked.
- The literal L725 word with decoration parameters 64 and 65:
  all letters, the independent geometric numerator, original gcd,
  common denominator, every rational state and the least rotation.
  The checker reconstructs the full adjoint residue vector and
  every separator coefficient from the defining algorithm, then
  verifies both modular pairings and the strict phase inequality.
  The retained size statistics catch a changed witness, but no
  statistic replaces reconstruction.
- An original unit edge that cannot separate, and the repeated
  trivial word of length 2048, which satisfies the large-conductor
  comparison and is explicitly outside the primitive target.

These are author checks of the arguments and witnesses on the
[box page](../_index.md) and
[linear boundary page](../linear_phase_boundary.md). They are not
independent verification, source-proof verification, a cycle census,
or evidence for a uniform phase extractor. The successful separator
uses a rational word's already nontrivial denominator and excludes
no new member of the integral complement.
