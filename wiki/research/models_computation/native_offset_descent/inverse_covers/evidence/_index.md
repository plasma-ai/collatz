---
name: research/models_computation/native_offset_descent/inverse_covers/evidence
title: "Evidence for closed inverse covers"
desc: "Exact native word identities, fixed-state peeling certificates, complete height witnesses, mechanical minima, finite integer peaks and additive controls."
tags: []
sources: []
created: 2026-10-28T10:30:00Z
updated: 2026-10-28T10:45:22Z
---

# Evidence for closed inverse covers

[[research/models_computation/native_offset_descent/inverse_covers/_index|..]]

[[research/models_computation/native_offset_descent/inverse_covers/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python wiki/research/models_computation/native_offset_descent/inverse_covers/evidence/main.py

The driver uses exact Python integers and `Fraction`, together with
`tools.Checker` and `evidence_parser`. All mathematical inputs are
explicit words, parameter lists or formulas in `main.py`; no private
paths, search cache, numerical approximation or cached success are read.
Expected runtime is under a minute. The same checks remain active under
`python -O`; every failed obligation gives a nonzero exit.

| Mathematical owner | Checked scope | Limitation |
|---|---|---|
| [[theory/models_computation/L9691_mechanical_whole_height_minimax/_index|L9691 minimax]] | All 63241 positive words with $1\leq n\leq9$, $n\leq E\leq2n$, $D>0$; minimum-prefix rotation, exact equality case and repetition multipliers 2,3,7. | The unbounded theorem has a separate proof. |
| [[theory/models_computation/L9692_balanced_finite_integer_peaks/_index|L9692 finite ordinary peaks]] | The explicit nine-label path and constructed radii 4,8,16,32,64, exact native cylinders, strict central maxima. | These are finite paths, not ordinary cycles. |
| [[research/models_computation/native_offset_descent/inverse_covers/limits|Shadow congruences]] | Three rational templates at lap counts 1,2,4,8; matching two-sided template windows with mixed modulus. | No upper bound on the ordinary entering label is tested or claimed. |
| [[theory/models_computation/L9693_parametric_native_inverse_descent/_index|L9693 general rules]] | The four exact affine identities, inverse coefficients and conductor formula, and the all-endpoint height identity for three P,Q,k choices at every $2\leq r\leq12$, plus an ineligible multiplier control. | Finite substitutions supplement the algebraic all-parameter proof; no exhaustive selector is inferred. |
| [[theory/models_computation/L9694_fixed_state_mixed_run_descent/_index|L9694 fixed states]] | Eight word identities; six charged production identities; unique peeling at $2\leq j\leq64$ and j=100; finite failure certificates j=5 through 10 and residual recurrences at j=11,12,20,64,100. | The all-j classification uses the forced recurrence, not finite extrapolation. |
| Mixed cyclic witnesses | Both words from L9694, native closure, same total type, coprime conductor and every production in both cycles. | Rational witnesses of strict image-language enlargement only. |
| Further return repair | Every $A^uB^v$ in $1\leq u\leq8$, $1\leq v\leq5$ that increases the short-block fixed point; exact decoding and all affine envelope pieces for both states. | No new multiple-B edge in this finite rectangle; no unbounded exclusion. |
| Arithmetic and map controls | The factorization and orders for 62377; incompatible independent state slopes; the complete resonant ordinary $3x+q$ source and nonordinary inverse; both signed and both positive coefficient-five cycles; both matched-width height fixtures; terminal repetitions. | No coefficient-one ordinary countercycle or universal inverse integrality is supplied. |

This is author evidence for the stated proofs and limitations, not
independent or formal verification. The
[[research/models_computation/native_offset_descent/inverse_covers/_index|universal ordinary-source selector]]
remains open.
