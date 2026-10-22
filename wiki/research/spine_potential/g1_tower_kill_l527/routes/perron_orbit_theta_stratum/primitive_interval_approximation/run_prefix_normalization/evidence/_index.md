---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/run_prefix_normalization/evidence
title: Exact run-prefix and refinement checks
desc: |
  Literal inverse iteration, integral contact, valuation, height,
  denominator cancellation and odd-step refinement are checked on
  explicit ordered windows, with an actual zero-form control.
tags: []
sources: []
created: 2026-10-20T00:00:00Z
updated: 2026-10-20T18:24:31Z
---

# Exact run-prefix and refinement checks

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/run_prefix_normalization/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/run_prefix_normalization/evidence/main.py|main.py]]: ...

***

The author entry point `main.py` reconstructs all its finite
inputs explicitly. Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/run_prefix_normalization/evidence/main.py
```

Default and `--quick` have identical coverage and normally take
less than a second. The arithmetic is exact Python integers and
Fraction, plus one python-flint thread. The runtime closure is
this file, `tools.Checker`, `tools.evidence_parser`, python-flint
and the standard library. No private input, discovery record,
external source or other evidence entry point is consumed.
Every failed clause exits nonzero, including under `python -O`.

The finite inputs comprise an arbitrary binary-order constant-depth
window, two strictly increasing-depth windows, a variable-depth
period, a signed rational equality, and a refinement of six
different depths into 51 individual odd steps. The checker verifies:

- Exact normalized integer contact and integral reconstruction.
- Equality with direct inverse-block iteration for three odd
  continuations, the guaranteed valuation, and the exact valuation
  whenever remainder and tail valuations differ.
- The simultaneous affine-orbit height bound and the evaluated gcd
  price on both sides.
- Entrywise equality with the old constant-depth primitive matrix,
  and exact equality of the old and new homogeneous integer forms.
- Preservation of the literal inverse carry and endpoint multiplier
  under refinement, and the refined matrix's stated dyadic entries.
- A mutation that breaks contact, and two orders with equal total
  depths and gaps but distinct literal carries.
- Finite exact instances of the anchor inequalities used in the
  two infinite DIV*/TENDING scope constructions.

The deterministic rational elimination merely constructs the
finite varying-depth witnesses. Its output is not asserted to
be a shortest vector or a witness for the asymptotic height price.
The zero-form control proves that nonvanishing is not implicit
in contact. The universal contact/height interface, the counting
bound, balanced-window asymptotics and infinite word membership
are separate proofs on the owning pages. Finite passing cases
do not establish uniform selection or L527.
