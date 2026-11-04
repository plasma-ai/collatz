---
name: theory/g1_tower/L760_shifted_wrong_sign_control/evidence
desc: |
  Evidence lane for L760, which holds only its verification records:
  verify/ holds the independent whole-statement fidelity audit record that,
  with the kernel proof `Collatz.L760.claim` and the non-author clean gate,
  warrants the card's tier 2.
tags: []
sources: []
created: 2026-11-04T23:07:08Z
updated: 2026-11-04T23:12:29Z
---

# theory/g1_tower/L760_shifted_wrong_sign_control/evidence

[[theory/g1_tower/L760_shifted_wrong_sign_control/_index|..]]

[[theory/g1_tower/L760_shifted_wrong_sign_control/evidence/verify/_index|verify/]]: Independent verification records for L760: statement_fidelity/ holds the
whole-statement fidelity audit of `Collatz.L760.claim` as of
2026-11-04T22:23:03Z -- the reviewer's report (verdict refutation-failed)
and the separate grader's grade (PASS, tier 2 asserted), by fresh-context
reviewers identified by role and model, with their assignments.

***

L760's kernel proof is the declaration `Collatz.L760.claim` in
`lean/Collatz/G1Tower/L760_ShiftedWrongSignControl/`, checked by `lake build`
and `lake exe audit --check` from `lean/`. Its executable evidence for the
large-depth sign and size input lives with the research route the card's How
to verify links. This folder holds only the verification records under
`verify/`.
