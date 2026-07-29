---
name: models_computation/L115_bounded_excess_fragments/evidence
desc: |
  Machine evidence for L115: the ceiling-E truncation rebuilt from
  claim-local code and cross-checked by brute-force word enumeration
  and raw-orbit recounts in all four rigs, the ledger and gate
  laws with the binding threshold, the window certificates
  re-derived with threshold extremality (certified set {2,4,5,6},
  crossing E0 = 12), the anti-coverage integer crossing at
  J1 = 18409, the k = 40 death ledger, both witnesses with
  2-adic realizations, and mutation probes. Quick ~0.2 s, full ~3 s.
tags: []
sources: []
created: 2026-07-23T19:54:59Z
updated: 2026-07-28T10:09:56Z
---

# models_computation/L115_bounded_excess_fragments/evidence

[[models_computation/L115_bounded_excess_fragments/_index|..]]

[[models_computation/L115_bounded_excess_fragments/evidence/main.py|main.py]]:
Exact verifier (exit 0 = green, ~0.2 s --quick, ~3 s full): the S/Shed/Esc
truncation tables cross-checked entry by entry against brute-force word
enumeration, the gate laws with the exact binding threshold
E >= k - nu_m(k), the anti-coverage integer chain with the crossing at
J1 = 18409 and the certified-set arithmetic, the balanced-ray and
all-ones witnesses with unique 2-adic realizations in all four rigs, and
three mutation probes that must diverge. Full mode adds semantic
raw-orbit recounts (with b-blindness), the window certificates re-derived
with threshold extremality (certified set {2,4,5,6}, crossing E0 = 12),
and the k = 40 ladder with the exact death ledger. Fractions only.

***

Run `python3 main.py --quick` (0.2 s measured) or `python3 main.py`
(full; 3.2 s measured niced under concurrent load). Exit 0 iff every
check passes. The builders live in `util/fragments.py`; everything
is exact integer/Fraction arithmetic, deterministic, no sampling.
