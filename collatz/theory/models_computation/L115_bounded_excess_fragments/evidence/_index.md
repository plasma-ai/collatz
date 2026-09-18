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
updated: 2026-09-18T07:48:21Z
---

# theory/models_computation/L115_bounded_excess_fragments/evidence

[[theory/models_computation/L115_bounded_excess_fragments/_index|..]]

[[theory/models_computation/L115_bounded_excess_fragments/evidence/main.py|main.py]]: ...

[[theory/models_computation/L115_bounded_excess_fragments/evidence/verify/_index|verify/]]: Independent verification records for L115: refutation_review_a9fa24a6a/
(verdict refuted-as-stated on clause (ii); grade PASS, no tier), answered
by the clause (ii) repair;
refutation_review_609646933/ (the repaired statement; verdict
refutation-failed; grade WITHHELD on part (e) alone, no tier), answered
by the statement-surface repairs; refutation_review_c031baa02/ (the
statement as it now stands; verdict refutation-failed; grade PASS, tier 1
in force), which the claim's tier 1 cites.

***

Run `python3 main.py --quick` (0.2 s measured) or `python3 main.py`
(full; 3.2 s measured niced under concurrent load). Exit 0 iff every
check passes. The builders live in `util/fragments.py`; everything
is exact integer/Fraction arithmetic, deterministic, no sampling.
