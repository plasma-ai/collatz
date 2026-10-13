---
name: theory/spine_potential/L315_reaching_one_iff_kills/evidence
desc: |
  Evidence lane for L315, whose proof is the kernel declaration
  `Collatz.L315.claim` checked by the Lean gate: no author harness of its
  own; verify/ holds the independent whole-statement fidelity audit
  record that, with the kernel proof and the clean-checkout gate,
  warrants the card's tier 2.
tags: []
sources: []
created: 2026-09-17T20:45:00Z
updated: 2026-10-13T20:38:33Z
---

# theory/spine_potential/L315_reaching_one_iff_kills/evidence

[[theory/spine_potential/L315_reaching_one_iff_kills/_index|..]]

[[theory/spine_potential/L315_reaching_one_iff_kills/evidence/verify/_index|verify/]]: Independent verification records for L315:
statement_fidelity/ holds the whole-statement fidelity audit
of `Collatz.L315.claim` as of 2026-09-17T18:18:48Z -- the reviewer's
report (verdict refutation-failed) and the separate grader's grade
(PASS, tier 2 asserted), by fresh-context sessions identified by role
and model -- with the non-author clean-checkout gate recorded at
filing; clean_gate/ holds the non-author clean gate of 2026-10-13
of the Lean v4.34.1 tree.

***

L315's proof is the kernel declaration `Collatz.L315.claim` in
`lean/Collatz/SpinePotential/L315_ReachingOneIffKills/`, checked by
`lake build` and `lake exe audit --check` from `lean/`; the claim has no
author harness of its own. `verify/` holds the independent verification
record.
