---
name: theory/g0_cycles/L587_single_seam_shell_all_magnitudes/evidence/verify/repaired_dossier_harness
desc: |
  Independent repaired-dossier verification harness for L587: author-aggregate rerun with byte-preservation of
  all 14 committed outputs, page-coupled audits of the two
  still-contradictory dossier surfaces, a frozen-history scope check,
  and a disjoint 466,572-configuration integer-only reproduction.
  Verdict surface: refuted-as-stated on the dossier; the divisibility
  exclusion survived. Six planted controls must flip.
tags: []
sources: []
created: 2026-08-05T00:00:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/g0_cycles/L587_single_seam_shell_all_magnitudes/evidence/verify/repaired_dossier_harness

[[theory/g0_cycles/L587_single_seam_shell_all_magnitudes/evidence/verify/_index|..]]

[[theory/g0_cycles/L587_single_seam_shell_all_magnitudes/evidence/verify/repaired_dossier_harness/README|README]]: Runbook for the subject-2 harness: run.sh extracts frozen commit
5204a79c itself, reruns the complete author aggregate with all 14
committed outputs byte-preserved, then runs surface_audit.py (two
dossier surfaces remain contradictory), history_scope.py (the
repair touched only the licensed surfaces), and
direct_reproduction.py (a disjoint integer-only route over all
466,572 configurations and 922 wrap rows). Every leg has a
demonstrated failing input. Expected verdict: refuted-as-stated.

[[theory/g0_cycles/L587_single_seam_shell_all_magnitudes/evidence/verify/repaired_dossier_harness/direct_reproduction.py|direct_reproduction.py]]: ...

[[theory/g0_cycles/L587_single_seam_shell_all_magnitudes/evidence/verify/repaired_dossier_harness/history_scope.py|history_scope.py]]: ...

[[theory/g0_cycles/L587_single_seam_shell_all_magnitudes/evidence/verify/repaired_dossier_harness/run.sh|run.sh]]: ...

[[theory/g0_cycles/L587_single_seam_shell_all_magnitudes/evidence/verify/repaired_dossier_harness/surface_audit.py|surface_audit.py]]: ...

***

Independent harness by the batch's independent reviewer, assessing frozen
pin `5204a79cc259b282121763f233f2bc7486dde708`. The mathematical checks
are the verifier's. Relocation changes only bootstrap and invocation
paths: scratch uses the system temporary directory, and an unused
frozen-extraction path for the earlier report is omitted because no
leg consumes it. These maintenance changes do not change a check.
A normal run extracts the frozen pin itself,
reruns the author aggregate, runs the audits (the two
still-contradictory dossier surfaces: keeper "current warrant" vs card
"corroboration", and the exact-through-j=22 sentence with no matching
engine) and the disjoint reproduction, and requires all six planted
controls to print
`CONTROL_FLIP ... observed`; expected terminal line
`RESULT PASS (verdict witnesses reproduced: refuted-as-stated)`, exit 0
(the printed result prefix, the scratch-directory name and the harness's
subject flag are written in the corpus's terms under convention 9; no check
changed). The
verdict this leg warrants is recorded at
[[theory/g0_cycles/L587_single_seam_shell_all_magnitudes/verification_record|the claim's verification record]].

`run.sh` and `history_scope.py` reproduce the dossier as it stood on
2026-07-31: the run hashes the fourteen output files recorded at that date
and compares the census index with those bytes, and the scope check lists
the paths changed since the base of 2026-07-30. Both are declared historical
and are not rerun.
