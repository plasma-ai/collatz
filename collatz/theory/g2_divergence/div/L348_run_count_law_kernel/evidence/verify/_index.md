---
name: theory/g2_divergence/div/L348_run_count_law_kernel/evidence/verify
desc: |
  Second-route check for L348 from the fresh-context adversarial
  round: full brute force of every clause (dichotomy, zones,
  pinning, balance, convexity with hole detection, DIRECT
  left-special counting, complexity, law, linear cap) on six random
  non-dyadic windows with P in (2000, 60000), the adversarial
  P = 3^10, degenerate windows P = 4..9 covering all cut mod-3
  classes, and near-threshold windows bracketing the linear-cap
  activation. Exit 0 = all attacks survived.
tags: []
sources: []
created: 2026-07-24T05:10:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/g2_divergence/div/L348_run_count_law_kernel/evidence/verify

[[theory/g2_divergence/div/L348_run_count_law_kernel/evidence/_index|..]]

[[theory/g2_divergence/div/L348_run_count_law_kernel/evidence/verify/main.py|main.py]]: ...

***

**Provenance.** `main.py` was written by the fresh-context verifier of the div
rows band during this claim's adversarial verification round,
delivered as a complete self-contained script and committed here
verbatim (the verifier-worktree path shim dropped where present,
the only edit; no flags parsed -- `--quick` is accepted and
ignored).

**What it adds.** the general-window claim exercised far beyond the primary's
P <= 2000 range, precisely on the non-dyadic windows that
distinguish this claim from its dyadic predecessors, including the
3-power-adversarial window and the threshold boundary.

**Runtime.** ~2 s.
