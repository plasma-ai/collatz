---
name: g2_divergence/zeta/L269_realized_zeta_atomicity/evidence
desc: |
  Machine evidence for L269: rotation/power stability probes with
  corruption checks, fresh reduced-depth census bookkeeping (ray
  counts, log-zeta coefficients, corrected Mobius display plus the
  spurious-factor mutation check), and the determinant packaging by
  two independent exact routes with trace and exp-log legs, on
  fresh atoms and on the pinned full-depth atom sets.
tags: []
sources: []
created: 2026-07-23T23:12:15Z
updated: 2026-07-24T03:39:31Z
---

# g2_divergence/zeta/L269_realized_zeta_atomicity/evidence

[[g2_divergence/zeta/L269_realized_zeta_atomicity/_index|..]]

[[g2_divergence/zeta/L269_realized_zeta_atomicity/evidence/main.py|main.py]]:
Exact deterministic checks of L269: stability lemmas, census bookkeeping cell by
cell, mutation probes, and the determinant identity by cycle-product and Newton
routes; `--quick` ~0.15 s, full ~0.5 s.

[[g2_divergence/zeta/L269_realized_zeta_atomicity/evidence/verify/_index|verify/]]:
Second-route check for L269 from the fresh-context adversarial round: fresh-c
atomicity bookkeeping at five moduli the primary never touches (rotation/power
stability, Lemma-3 ray counts, and Mobius recovery at every window cell,
including a fresh multiplicity-2 shape), plus a fourth determinant route
algebraically independent of all three filed ones -- exact-fraction Gaussian
elimination at a rational grid exceeding the degree bounds, a polynomial
identity by interpolation. Exit 0 = survives.

***

`main.py` (exact integer/rational arithmetic, deterministic, exit 0
= green; `--quick` ~0.15 s, full ~0.5 s) checks the stability
lemmas with corruption probes, re-derives the census at reduced
depth and verifies the ray-count, log-zeta, and corrected-Mobius
identities at every cell (with the spurious-factor mutation check
failing exactly as the proof predicts), and verifies the
determinant packaging -- cycle route, Newton route, trace leg,
exp-log leg -- on the fresh atoms and, on the non-quick path, on
the pinned atom sets at the certified depths 26/26/8.
