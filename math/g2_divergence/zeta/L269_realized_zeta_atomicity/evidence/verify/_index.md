---
name: g2_divergence/zeta/L269_realized_zeta_atomicity/evidence/verify
desc: |
  Second-route check for L269 from the fresh-context adversarial
  round: fresh-c atomicity bookkeeping at five moduli the primary
  never touches (rotation/power stability, Lemma-3 ray counts, and
  Mobius recovery at every window cell, including a fresh
  multiplicity-2 shape), plus a fourth determinant route
  algebraically independent of all three filed ones --
  exact-fraction Gaussian elimination at a rational grid exceeding
  the degree bounds, a polynomial identity by interpolation. Exit 0
  = survives.
tags: []
sources: []
created: 2026-07-24T03:18:43Z
updated: 2026-07-24T03:18:43Z
---

# g2_divergence/zeta/L269_realized_zeta_atomicity/evidence/verify

[[g2_divergence/zeta/L269_realized_zeta_atomicity/evidence/_index|..]]

[[g2_divergence/zeta/L269_realized_zeta_atomicity/evidence/verify/main.py|main.py]]:
Two angles the filed evidence never runs: fresh-c atomicity at
c in {-7, +7, +15, -15, +9} with its own enumerator and
necklace/primitivity code (Lemma-3 ray counts, Mobius recovery, and
power/rotation stability at every window cell, including a
multiplicity-2 shape), and det(I - B_c) recomputed by
exact-fraction Gaussian elimination at a rational grid sized past
the degree bound -- a fourth route algebraically independent of all
three filed ones, run on the fresh atom sets and the pinned
twin/control sets.

***

**Provenance.** `main.py` was written by the fresh-context verifier
of the zeta line during L269's adversarial verification round,
delivered as a complete self-contained script and committed here
verbatim. It is fully independent of the primary
[[g2_divergence/zeta/L269_realized_zeta_atomicity/evidence/_index|evidence]]
harness: its enumerator and necklace code are its own, and its
determinant leg shares no algebra with the three filed routes.

**What it closes.** Two angles the primary never runs. Fresh-c
atomicity: rotation/power stability on hit sets, Lemma-3 ray
counts, and Mobius recovery at EVERY window cell for c in
{-7, +7, +15, -15, +9}, including one fresh multiplicity-2 shape
(the +5 square's analog in an untested region). Fourth determinant
route: det(I - B) by exact-fraction Gaussian elimination evaluated
at a rational grid exceeding the degree bounds -- a polynomial
identity by interpolation, algebraically independent of the three
filed routes -- run on fresh atom sets AND the pinned twin/control
sets including the 7-letter c = -1 atom.

**Running it.** `python3 main.py` (~3 s; flags ignored -- quick and
full are identical; exit 0 = green).
