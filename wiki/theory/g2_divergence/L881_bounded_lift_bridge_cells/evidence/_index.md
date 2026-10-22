---
name: theory/g2_divergence/L881_bounded_lift_bridge_cells/evidence
desc: |
  Literal-orbit checks of integer lifts and bridge elimination,
  valuation and degeneracy controls, and exact boundary witnesses.
  These checks do not compute the qualitative S-unit cutoff.
tags: []
sources: []
created: 2026-10-20T21:30:00Z
updated: 2026-10-20T21:42:44Z
---

# theory/g2_divergence/L881_bounded_lift_bridge_cells/evidence

[[theory/g2_divergence/L881_bounded_lift_bridge_cells/_index|..]]

[[theory/g2_divergence/L881_bounded_lift_bridge_cells/evidence/main.py|main.py]]: ...

***

Run `main.py` from the repository root with `uv run --no-sync python`.
The default and `--quick` runs have identical coverage. The driver
compares literal shortcut segments from seeds 1 through 128 with the
word formulas, using parent lengths 1 through 5, one or two copies,
and bridge lengths 0 through 3. A separate arithmetic grid uses all
four parent coordinates in 3 through 5, bridge lengths and weights in
0 through 2, one or two copies, and nonzero lifts of absolute value
at most four. This grid need not describe parity words. Canonical
mechanical neighbors of lengths at most twelve are also checked for
the closed Wronskian formula and the exact first-lift valuation on
actual unseparated concatenations, with one through three copies.

The seed 19 checks the signed defect `71` across an even separator.
The seed 17 checks a legitimate zero defect with small coordinates.
The `1,2` cycle realizes the exceptional vanishing pair for arbitrarily
large words; the driver checks its formula for parameters 1 through 16.
An exact rational family checks that deleting lift integrality would
invalidate the arithmetic theorem.

All checks use explicit, optimization-safe comparisons and write no
files. ESS finiteness and its universal application are proved in the
written argument, not by searching this grid. No finite cutoff for
the theorem or divergent orbit is claimed.
