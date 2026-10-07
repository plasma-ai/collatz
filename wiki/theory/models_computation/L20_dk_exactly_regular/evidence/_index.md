---
name: theory/models_computation/L20_dk_exactly_regular/evidence
desc: |
  Machine evidence for L20: the prefix affine identity and Terras
  bijection, the descent threshold identity, DFA-vs-oracle
  agreement (exhaustive, a deterministic adversarial per-class
  sweep at threshold-straddling members, and every class at deep
  high-part members m in {3, 5, 17, 1000} for k = 16 and 18),
  exact minimal complete-DFA counts at all nine even k <= 18, the
  M_c in {0, 1} census, and two mutation-falsifiability probes.
  Exact integer arithmetic; quick ~0.2 s, full ~13 s.
tags: []
sources: []
created: 2026-07-23T16:28:46Z
updated: 2026-10-07T22:08:35Z
---

# theory/models_computation/L20_dk_exactly_regular/evidence

[[theory/models_computation/L20_dk_exactly_regular/_index|..]]

[[theory/models_computation/L20_dk_exactly_regular/evidence/main.py|main.py]]: ...

[[theory/models_computation/L20_dk_exactly_regular/evidence/verify/_index|verify/]]: Verification lane for L20: refutation_review_2/, the graded fresh-context
refutation-charge review of the statement as frozen on 2026-10-07 (verdict
refutation-failed; grade PASS), which the claim's tier 1 cites;
refutation_review/, the graded review of 2026-09-18, which warrants no tier
for the repaired statement; and the second-route harness of an earlier
round whose report and grade are not retained (a DFA rebuild, the odd-k
minimal table, the M_c census; run.py, exit 0 = all legs green).

***

Entry point: `main.py` (see the claim page for what each leg
checks and measured runtimes); `util/dk_dfa.py` holds the DFA
construction.
