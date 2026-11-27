---
name: theory/g1_tower/L12563_selected_regeneration_certificates/evidence
desc: |
  Optimization-free exact replay of entire lattices, dual pairings, positive weights, selected quadratic images and affine regeneration.
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T18:50:29Z
---

# theory/g1_tower/L12563_selected_regeneration_certificates/evidence

[[theory/g1_tower/L12563_selected_regeneration_certificates/_index|..]]

[[theory/g1_tower/L12563_selected_regeneration_certificates/evidence/main.py|main.py]]: ...

***

From the repository root, run:

~~~sh
uv run --no-sync python wiki/theory/g1_tower/L12563_selected_regeneration_certificates/evidence/main.py
~~~

The same command with python -O performs every check. The driver uses the
shared Checker and installed python-flint integer/rational backend, one
thread. It rebuilds saturated normal kernels with unimodular Hermite
transforms; it does not rerun LLL, a linear optimizer, or a floating search.
Decisive comparisons are exact integers or rationals. Allow a few minutes;
hardware and rational arithmetic costs vary.

The finite domain is specified in the [claim proof](../_proof.md).
The four geometry JSON files retain complete literal prefixes, integral
bases, first-layer and unit duals, exact norm-square bounds and primal forms.
The single_identity and translated_identity assets retain eight complete
three-cut construction grids, including every failed native degree/contact
test. The identities helper recomputes every common factor and residual.
The positive_weights asset retains three complete polynomial representations;
cone_systems retains nine coefficient systems and their exact certificates.
The discriminants asset has ten source/order cases, transport has eight
surplus-contact cases, and regeneration has five complete affine outputs.
The sources asset retains the fixed unit source's full block record,
used identically at both normal orders. All assets are local JSON files.

The arithmetic helper performs exact polynomial arithmetic, source
reconstruction and saturated integer elimination. The cones helper
reconstructs three-block identities and full rational constraint systems.
The fields helper checks finite-field image types and positive integer
roots. Every helper and input is local to this evidence folder. The main
program pins finite domains and recomputes sources, full content, contact,
ordinary source integers, formal jets, costs and rational dual pairings.
The proof supplies the general lemmas. The program does not certify a
cofinal family, optimal constructed prices, or the actual-H1 supplier.
Approximate logarithms in assets are display metadata, never check premises.
