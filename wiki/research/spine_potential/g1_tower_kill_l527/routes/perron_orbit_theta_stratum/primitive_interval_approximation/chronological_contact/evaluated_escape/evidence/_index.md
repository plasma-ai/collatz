---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/chronological_contact/evaluated_escape/evidence
desc: |
  Exact cancellation, signed-fiber and repeated-jet controls,
  with a finite logarithmic-depth parsing witness and a paid
  constant-choice positive control. Infinite claims have proofs.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T02:58:03Z
---

# research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/chronological_contact/evaluated_escape/evidence

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/chronological_contact/evaluated_escape/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/chronological_contact/evaluated_escape/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/chronological_contact/evaluated_escape/evidence/main.py
```

Default and `--quick` run the same bounded controls, normally within
a few seconds. The runtime closure is this `main.py`,
`wiki/theory/g1_tower/L850_limiting_growth_evaluated_rows/evidence/main.py`,
`tools.Checker`, `tools.evidence_parser` and the Python standard library.
There are no private or external inputs, discovery dependencies or
parallel jobs. Mathematical comparisons use exact integers and
Fraction arithmetic. Failures exit nonzero, including under `python -O`.

The 46 checks cover:

- The all-one m=64 row and its exact price increase after division
  by 3(z-2), with integral chronological reconstruction on both sides.
- Two retained base rows on the actual first 18 letters of seed 27.
  If their names are (A,B),(C,D), the new rows are
  `3[p(A,B)+(z-2)(C,D)]` and
  `3[(p+z-2)(A,B)+(z-2)(C,D)]`, for p=5,7,11.
  Their common value, full contact, third-order determinant root and
  corrected lower-jet certificate are checked. At p=7, replacing
  the lower-jet gcd by the value gcd falsely gives divisor 7.
- A pair on the same seed-27 prefix evaluating to the wrong candidate
  29. The unnormalized jet certificate is 1 and the normalized one
  is 2048. A separate actual rational cycle of seed -19/11 gives
  certificate 11, which divides its true denominator. Extended
  literal tails and odd coefficient denominators are checked directly.
- On the same -19/11 cycle, integer-weight saturation of an index-eleven
  span increases the normalized certificate from 1 to 11 while preserving
  the weighted-price and coefficient-height bounds. Dividing one polynomial
  row by 3 preserves integral coefficients and contact but fails integer
  chronological membership. The exact rows are shared with the cycle control.
- The rank of overlapping block-equality constraints for lengths
  and shifts 1 through 24, a direct finite enumeration, and the
  exact convergent union-bound estimate used in the existence proof.
- A deterministic 1100-bit choice prefix and its logarithmic-depth
  parity word. The choice uniqueness checks use scales 4 through 10;
  parity parsing uses scales 5 through 8, with complete windows.
  This finite prefix is not asserted to extend to the infinite witness.
- A constant-choice logarithmic plateau with an affordable positive
  two-column row, and three fully priced root-padding controls.
- The 256-point cyclic box with 25 contact fibers, including one
  with 36 distinct evaluated images. Every fiber is an antichain.

The infinite avoidance sequence, DIV*/TENDING membership and failure
of a cofinal two-column supplier are proved on the owning page, not
deduced from the finite prefix. The periodic and finite-orbit controls
test algebraic shortcuts; they are not counterexamples to L527.
