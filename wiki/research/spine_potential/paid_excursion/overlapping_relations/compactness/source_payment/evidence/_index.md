---
name: research/spine_potential/paid_excursion/overlapping_relations/compactness/source_payment/evidence
title: "Exact full-source payment evidence"
desc: "Deterministic replay of all source minors, simultaneous borders, native sign controls and real-tail witnesses."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T13:24:50Z
---

# Exact full-source payment evidence

[[research/spine_potential/paid_excursion/overlapping_relations/compactness/source_payment/_index|..]]

[[research/spine_potential/paid_excursion/overlapping_relations/compactness/source_payment/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python -O wiki/research/spine_potential/paid_excursion/overlapping_relations/compactness/source_payment/evidence/main.py
```

Full and quick modes have identical finite coverage. The run uses
integer, Fraction and python-flint arithmetic, together with the retained
energy and literal-orbit helpers in the adjacent compactness evidence
owner. It takes a few minutes on one core. No network or temporary
working-directory inputs are needed. No new asset is written by the run.

Each named JSON asset is an exact witness of the corresponding deterministic
construction. The entry point rebuilds all data, checks its equations and
inequalities, then compares every exact field with the asset. Floating
fields are display-only; none carries a theorem check. All failures
remain failures under python -O. The modules cover:

- `biadic`: 100 seeded integer-vector identity tests on originals
  27,31,63728127,-5,-17, plus seven same-scalar forward/backward
  certificates. All integer coefficients, actual sources, quotients,
  prefix liveness and terminal states are retained.
- `tail_and_border`: the eleven exact finite-optimum cases in
  [[research/spine_potential/paid_excursion/overlapping_relations/compactness/source_payment/finite_controls|the finite controls]],
  all sixteen literal four-step shifted carries, 256 steps of the
  bounded real shadow, and six full Schur updates including native five.
  It checks source normalization, old/new cleared vectors, both source
  reserves, one-column leverage, complete width release and last endpoints.
- `source_mass`: all minors at (m,h,K) equal to (31,5,6), (31,5,7),
  (31,6,7), (27,5,8), (63728127,5,8), (63728127,6,10), (1,1,3),
  (-5,3,4), (-17,3,5), (2^55-1,2,4), and native-five (7,5,8).
  Integer Bareiss determinants, contents, full determinantal gcds,
  primitive source values and all rational weights are retained.
  The full Gram quotient is compared with a separately constructed
  orthogonal source reserve. Zero-source and rank-deficient cases are
  reported explicitly; no singular inverse is used.
- `source_profile`: complete finite native lifts t=0,1,2 at
  m+t16^(h+K) for (31,5,6), (31,5,7), (31,6,7), (63728127,5,8),
  (41727,2,2), (41727,2,3). It checks every state translation and the
  exact quadratic reserve, plus the factors 20000 and 10^10 in the
  native widening comparison. Lifts are controls, not source resets.
- `root_height`: all nonzero-source cofactor subsets of the six positive
  source-mass cases, the negative (-17,3,5) control and both m41727
  banks. It retains binary precision, reduced root, denominator size
  and the exact positive-source denominator toll where applicable.
- `root_sign_search`: deterministic enumeration of coefficient-live
  length-16 words. It reconstructs the m41727 witness, including all
  seventeen states, and completes the weaker r<m test on all 2114 words.
  That weaker finite observation is not promoted to a general claim.
- `negative_root_control`: the exact moment-polynomial coefficients,
  all rows, source values, negative roots and energy lower bounds for
  h=1 through 12. This is a nonliteral real control.

The entry point additionally checks that the formal shadow's admission
failure and the native counterexample have their exact distinct scopes,
that full widening repairs the native vertex sign, and that every
cofactor subset is retained in that repair. No finite calculation proves
analytic compactness, the infinite shadow theorem, or the unproved
native upper supplier; their standing is stated on the claim pages.

The `widening_tests` group reconstructs the fully live normalized-price
counterexample m27,h4,K10 with all 462 source subsets, the narrow-width
controls, and both complete coherent transitions across the periodic
certificate defect for m=(2^s-211)/179, s=183 and1073. The direct full-minor
calculation and the small-dimensional kernel calculation agree on all
overlapping small banks. The large endpoint banks retain every relative
cofactor content and actual full-image quotient by the dual-minor identity;
only their proved common determinantal factor cancels. The middle large bank
is solved in its complete three-dimensional kernel without a separate R,Q
enumeration. Every optimizer is checked against all rows, its actual source,
its 16^h quotient and its exact weighted norm.

The same group checks the persistent positive-root ordinary source
(2531+979*2^252)/1053, its actual stopping time 253, excluded widths below
three, positive constant reserve and the complete three-row recurrence
through the widest live bank. Its positive rational perturbation has a
separate complete native and two-endpoint trace. All 35 source subsets of
the ordinary h3,K6 bank agree with the projection. The finite double-width
proposal is tested on all 5624 applicable banks for positive sources below
65536 and h<=8, three admissible all-odd post-defect banks and the native-five
7-orbit through its first double-width energy failure at h27,K54. These
inputs are deterministic recipes in the helpers; no temporary file or cached
JSON result is read. The positive-three upper bound remains open.

The three discrepancy groups additionally reconstruct the complete row-loss
identity and source-zero correction decomposition on22 specified banks and
six rational or native controls. They verify the monic Hankel discrepancy
formula where defined, its singular cases, the finite energy/reserve-unit
counterexample and the exact failure of the determinant-floor price.
The fixed rational center, its admitted rational perturbation and the ordinary
integer lift have identical252-step carry data but different source prices.

The two large defect triples retain the complete old/new quotients and every
middle-kernel source contraction. The checks compare the optimal correction
in the entire shift-difference subspace with the full width release and with
the complementary source-plane direction, using exact inequalities.

The source-plane group rebuilds eight primitive relations and their actual
sources, the scalar price identity and the whole-word admission failures of
their fitted zeros. It checks the proposed unit price on all131 wholly live
banks with odd m<4096,h<=6, using the NEW endpoint12(h+1). The seven live
word cylinders among the eight relation tests also pass the exact nearest-lift
reduction, covering every positive integer lift of each word. These finite
families do not establish L12987 for arbitrary words or any infinite original.
All new inputs are explicit formulas in the retained helpers; no scratch
file, cached output or generated large asset is required.
