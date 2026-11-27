---
name: research/g0_cycles/cyclic_lag_minors/affine_row_norms
desc: "Preserving one actual affine row supplies nonzero norm certificates and complete native constraints; a uniform paid height remains open."
tags: []
sources: []
created: 2026-10-29T13:16:33Z
updated: 2026-10-29T14:51:49Z
---

# research/g0_cycles/cyclic_lag_minors/affine_row_norms

[[research/g0_cycles/cyclic_lag_minors/_index|..]]

[[research/g0_cycles/cyclic_lag_minors/affine_row_norms/component_selection|component_selection]]: Source-denominator bounds, a lost-row counterexample, component forcing and complete Gaussian class decisions.

[[research/g0_cycles/cyclic_lag_minors/affine_row_norms/construction|construction]]: Closing-cofactor scope, full norm counterexamples, paid local lattices and the exact preserved-row ceiling.

[[research/g0_cycles/cyclic_lag_minors/affine_row_norms/evidence/_index|evidence/]]: Exact cofactor counterexamples, native local lattices and a charged preserved-row certificate with all ordinary clearings.

***

The target is [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|the
exclusion of nontrivial positive ordinary shortcut cycles]]. The closing
cofactor retains all labels and the closing row. Preserving one of its actual
affine rows while subtracting an integer polynomial gives a nonvanishing
certificate at coprime totals. Its complete native coefficient lattice is
explicit. A component-relative row also supplies nonvanishing and local
feasibility at noncoprime totals. The missing input is a uniformly strict,
fully paid height bound from the same ordinary positive source.

## Complete sketch

1. Start with one hypothetical nontrivial primitive ordinary positive unit
   source, with positive exponents a_j, totals A,K, D=2^A-3^K, and D*x_0=S(3).
   All labels, affine rows and both cyclic seams belong to this source.
   Primitive does not imply gcd(A,K)=1.
2. [[theory/g0_cycles/L12281_closed_cofactor_scope/_index|L12281 supplies the
   closing cofactor and its exact integrality interface]]. Its formal rank-K
   algebra must be retained at noncoprime totals. The full weighted circulant
   is one norm; selected minors do not all collapse to it. Norm divisibility
   does not identify the closing point, even at coprime totals.
3. At coprime totals select a nonclosing actual affine row and constrain the
   integer subtraction to preserve its nonzero forcing.
   [[theory/g0_cycles/L12282_preserved_affine_row_norm/_index|L12282 supplies
   nonvanishing, the complete admissible native lattice and an exact
   two-adic ceiling]]. Every allowed precision has a solution. No bounded
   coefficient grid is substituted for that class.
4. Pay every coefficient, place and source denominator. Parseval and AM-GM
   bound all conjugates; the full coefficient embedding, including the
   multiplier in the preserved row, enters lattice selection. Literal
   (T,P) to (qT,qP) multiplies the norm by q^K and changes forcing to q.
5. **[GAP, hardest]** Prove that the same hypothetical ordinary source
   supplies a phase, an admissible coefficient vector and a paid height
   strictly below its native divisor. The finite certificate on 1805/1319
   verifies the construction; the coprime norm-only word defeats the two
   tested nearest-plane policies but has an exact certificate at its1/233
   denominator floor. L12283 gives the general norm-denominator bound.
   A source-conditioned bound, rather than a larger word census, is missing.
6. **[GAP]** Supply a sufficient phase/component cover at all totals.
   L12284 gives a component-relative forcing, nonvanishing and complete
   native feasibility. A primitive zero-full-norm four-state source has a
   Gaussian component whose complete preserved-row class has minimum1/25;
   its ordinary clearing has minimum25. This repairs that example, while
   source-wide useful component selection and paid height remain open.
   [[research/g0_cycles/cyclic_lag_minors/positive_quadratic_selection/_index|The
   positive-quadratic construction]] is a complementary branch without this
   coprime restriction; its own content-and-height supplier remains open.
7. A nonzero integer norm has native magnitude at least one. A strict paid
   certificate for the same ordinary source would contradict that floor.
   This implication is proved; the source-wide supplier is not. A valid-word
   descent would instead have to preserve all rows, both seams, the ordinary
   class and positive Green signs. The remainders here are not new cycles.

The ordinary-source conditional supplier is equivalent to source absence by
the norm floor and vacuity. This does not give a reverse implication to a
prescribed algorithm over all rational words, or a strictly weaker keystone.
All new results have author standing, tier 0.

## Tested construction and remaining work

[[research/g0_cycles/cyclic_lag_minors/affine_row_norms/construction|The exact
construction]] retains the scope counterexamples, scalar and phase failures,
complete local lattice, row repair, coefficient charges and finite height
certificate. It corrects an all-minor collapse, an unqualified prime-ideal
assertion, and a zero-coefficient-cost assertion; those are not barriers to
all selected-minor constructions.

[[research/g0_cycles/cyclic_lag_minors/affine_row_norms/component_selection|The
component construction]] proves the full prescribed-row failure on (1,4),
its actual phase repair, and the complete Gaussian class on (1,2,3,2).
[[theory/g0_cycles/L12283_cofactor_norm_denominator/_index|The denominator
bound]] retains every degree charge, while
[[theory/g0_cycles/L12284_component_forcing_lattice/_index|the component
forcing theorem]] supplies nonvanishing and native feasibility by an explicit
row-image test. Dropping the row in an ideal-class reformulation is false.
The ambient fixed-ball volume bound does not decide actual source classes.

The live next construction couples this row-image test to the component's
actual embedding geometry, using full ordered positive closure to select the
phase, component and coefficients. Its first tests are the complete Gaussian
minimum, the degree-eight denominator-floor certificate, the native controls
and literal clearings. Uniform source-conditioned height remains open.

[[research/g0_cycles/cyclic_lag_minors/affine_row_norms/evidence/_index|The
portable evidence]] gives exact inputs and the finite domains. No imported
external theorem or published convergence computation is needed for these
identities. Earlier branches retain their own source qualifications.
