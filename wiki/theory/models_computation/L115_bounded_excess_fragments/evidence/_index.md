---
name: theory/models_computation/L115_bounded_excess_fragments/evidence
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
updated: 2026-12-09T06:13:26Z
---

# theory/models_computation/L115_bounded_excess_fragments/evidence

[[theory/models_computation/L115_bounded_excess_fragments/_index|..]]

[[theory/models_computation/L115_bounded_excess_fragments/evidence/main.py|main.py]]: ...

[[theory/models_computation/L115_bounded_excess_fragments/evidence/verify/_index|verify/]]: Verification records for L115: refutation_review/ (refuted-as-stated
on clause (ii); PASS, no tier); refutation_review_2/ (refutation-failed;
WITHHELD, no tier); refutation_review_3/ (the statement before
2026-10-07; refutation-failed; PASS, tier 1 for that text, not for the
E = 32 vacuity sentence); refutation_review_4/ (the statement frozen
2026-10-07; graded refuted-as-stated on that sentence; first grade VOID,
second PASS, no tier), answered by the 2026-10-07 repair.

***

From the repository root, run `uv run --no-sync python wiki/theory/models_computation/L115_bounded_excess_fragments/evidence/main.py --quick` (0.2 s measured) or `uv run --no-sync python wiki/theory/models_computation/L115_bounded_excess_fragments/evidence/main.py` (full; 3.2 s measured niced under concurrent load). Exit 0 iff every
check passes. The builders live in `util/fragments.py`; everything
is exact integer/Fraction arithmetic, deterministic, no sampling.
