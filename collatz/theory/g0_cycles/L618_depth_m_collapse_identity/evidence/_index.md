---
name: theory/g0_cycles/L618_depth_m_collapse_identity/evidence
desc: |
  Exact-integer checks for the L618 depth-m collapse identity package.
  main.py certifies the CF digits of log2 3, builds the ladder, and
  checks all four clauses: the
  determinant at all 91 pairs r < j <= 13 with K recovered
  independently by exact rational elimination, the matching-sum form
  by explicit matching enumeration at m <= 6, the gcd law with the
  (11, 4) = 23 instance and depth-3 coprimality, the closed forms and
  the W2S anchor. Deterministic, stdlib only, exit 0 iff all pass.
tags: []
sources: []
created: 2026-07-30T02:15:00Z
updated: 2026-09-17T18:00:24Z
---

# theory/g0_cycles/L618_depth_m_collapse_identity/evidence

[[theory/g0_cycles/L618_depth_m_collapse_identity/_index|..]]

[[theory/g0_cycles/L618_depth_m_collapse_identity/evidence/main.py|main.py]]: ...

[[theory/g0_cycles/L618_depth_m_collapse_identity/evidence/size_law_135/_index|size_law_135/]]: The independent exact 135-pair re-derivation: factor-two rescaled
bracket by integer cross-multiplication on every pair, zero
sandwich/splitting/valuation exceptions, the (14,11) wall and T-form
j = 11 slack fixtures, CF ladder certified through index 17.

[[theory/g0_cycles/L618_depth_m_collapse_identity/evidence/verify/_index|verify/]]: Independent verification instruments for L618: main.py contains the
adversarial harness, frozen-pin author rerun, planted controls, and
statement-surface attack. report.md records the joint four-claim
assessment against its frozen revision. These instruments assess that
revision; corner_rescope/ holds the separate independent assessment
of the repaired subject, and size_law_addendum_audit/ the independent
audit harness of the size-law addendum.

***

Run: `python3 main.py` (from this directory; ~10 s; writes
`output/report.json` and `output/python_version.txt`). Exit 0 and the
printed `ALL 16 CHECKS PASSED` line are the pass condition.

`assets/frozen_subject_2026-07-30/` retains the claim folder as it stood on
2026-07-30T03:05:19Z, at its paths of that day under `math/`, and
`assets/parent_ledger_2026-07-30/math/lemmas.md.txt` the ledger as it stood
on 2026-07-30T06:42:13Z, both taken from the history on 2026-10-03 while it
held those bytes (the pages with a `.txt` suffix, so that they are not read
as live wiki pages); `verify/main.py`'s surface attack and author-rerun leg
read them from these copies.
