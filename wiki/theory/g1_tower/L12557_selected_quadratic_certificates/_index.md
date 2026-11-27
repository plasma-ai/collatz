---
name: theory/g1_tower/L12557_selected_quadratic_certificates
title: Complete finite selected-quadratic certificates
desc: |
  Entire integral head ideals, binary layers, priced primal and dual vectors, boundary inverses and sign/determinant repairs on explicit complete inputs.
tags: []
sources: []
id: L12557
statement: |
  For the six precisely specified sources in the proof and m=33,43,
  the entire normal quadratic head ideals are (4,8) for the unit source,
  (12,12) for the primitive source, (64,256) for half-clock,
  (8,16) for unit resets, (16,32) for x0=27 and (1,1) for bounded
  nonliteral source three. The exact full-image binary valuations are
  respectively (70,92), (68,88), (83,109), (73,95), (81,107), (64,84).
  The retained integral primal forms belong to the stated nonzero
  ternary or first binary character classes, satisfy every native degree
  and contact condition, and the retained rational duals have the
  specified pairings on the entire integral lattice. The exact norm
  squares certify 1/(q^2 p)<=delta^2<=s for each retained primal norm
  square p and dual norm square s, q=3 or 2. The four retained boundary
  inverses have their full period image, completed selected forms and
  full contents; fifteen positive-ray lifts and fifteen monomial
  determinant triples satisfy their stated finite obligations. The
  native, signed and quinary controls have identically zero entire
  normal source image at m=8. This is finite evidence, not a cofinal
  selected-price theorem or a minimum-price claim for the constructed forms.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T15:00:44Z
---

# Complete finite selected-quadratic certificates

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12557_selected_quadratic_certificates/_proof|_proof]]: Exact sources, saturated integer kernels, selected cosets, boundary periods and finite control domains for the retained witnesses.

[[theory/g1_tower/L12557_selected_quadratic_certificates/evidence/_index|evidence/]]: A reduction-free, optimization-free replay of full integral selected classes and boundary/sign/determinant certificates.

***

The [proof](_proof.md) states the complete conventions and limitations.
This result supplies the corresponding held link in
[[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/_index|the selected-quadratic L527 sketch]].

**Standing.** Author-recorded proof, tier 0. No independent examination or
formal verification is claimed. L527 and its cofinal selected-price
supplier remain open.

**How to verify.** Read the exact statement and [proof](_proof.md).
Run the full exact checker from the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L12557_selected_quadratic_certificates/evidence/main.py
```

The same command with `python -O` retains every check. The
[evidence contract](evidence/_index.md) gives coverage and input provenance.

## Roadmap

All stated finite obligations have exact executable certificates. Cofinal selection on one actual H1 source remains open; the finite forms and duals are not claimed optimal.
