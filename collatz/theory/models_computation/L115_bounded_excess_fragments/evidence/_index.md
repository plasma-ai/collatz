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
updated: 2026-09-18T04:02:53Z
---

# theory/models_computation/L115_bounded_excess_fragments/evidence

[[theory/models_computation/L115_bounded_excess_fragments/_index|..]]

[[theory/models_computation/L115_bounded_excess_fragments/evidence/main.py|main.py]]: ...

[[theory/models_computation/L115_bounded_excess_fragments/evidence/verify/_index|verify/]]: Independent verification records for L115: refutation_review_a9fa24a6a/
holds the fresh-context refutation-charge review at a9fa24a6a (verdict
refuted-as-stated on clause (ii)'s upper implication over num/den > 2;
grade PASS, no tier), which the clause (ii) repair answers;
refutation_review_609646933/ holds the second review, of the repaired
statement (verdict refutation-failed; grade WITHHELD on part (e) alone, no
tier asserted), which the statement-surface repairs answer.

***

Run `python3 main.py --quick` (0.2 s measured) or `python3 main.py`
(full; 3.2 s measured niced under concurrent load). Exit 0 iff every
check passes. The builders live in `util/fragments.py`; everything
is exact integer/Fraction arithmetic, deterministic, no sampling.
