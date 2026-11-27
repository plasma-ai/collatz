---
name: theory/models_computation/L11195_quadratic_congruence_lattice_price
title: "An index bound for quadratic-congruence lattices"
desc: "Polarization gives an index lower bound and a precise limit on the common-denominator volume certificate."
tags: []
sources: []
id: L11195
statement: |
  Let T be a nonsingular symmetric N by N matrix over Z_2 and
  e=v2(det T). If a full-rank sublattice L of Z^N satisfies
  v^T T v in 2^K Z_2 for every v in L, K>=1, then
  log_2[Z^N:L]>=(N(K-1)-e)/2. For any positive definite real
  matrix G and odd common denominator 3^D, the optimistic score
  K-[2log_2[Z^N:L]+log_2(det G)]/N-Dlog_2(3)
  is at most 1+[e-log_2(det G)]/N-Dlog_2(3).
  This bounds that volume-based sufficient estimate, not the actual
  first minimum or a nonlinear set of roots; it includes no individual
  odd-content refund.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# An index bound for quadratic-congruence lattices

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11195_quadratic_congruence_lattice_price/_proof|_proof]]: Polarization gives an index lower bound and a precise limit on the common-denominator volume certificate.

***

**Standing.** Author-recorded, tier 0. The statement is elementary
linear algebra and does not require classifying quadratic forms.

The [[research/models_computation/source_arithmetic_tools/mahler/quadratic_lifts|positive-pencil application]]
checks the strict inequality 2^(N+e)<det(G)*3^(ND) in eighteen
specified instances. This makes the displayed optimistic score
negative there for every full-rank congruence lattice and every K.
It does not supply an all-dimension obstruction or a lower bound
for the actual shortest vector.

**How to verify.** Read the proof. For the finite application run

```sh
uv run --no-sync python wiki/research/models_computation/source_arithmetic_tools/mahler/evidence/main.py --part quadratic_lifts
```

## Roadmap

Changing only the linear isotropic sublattice does not repair the
same volume certificate at those instances. Nonlinear selection,
source-specific exceptional directions and individual odd refunds
remain outside this conclusion.
