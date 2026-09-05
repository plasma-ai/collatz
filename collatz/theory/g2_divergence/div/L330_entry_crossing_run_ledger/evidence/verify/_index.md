---
name: theory/g2_divergence/div/L330_entry_crossing_run_ledger/evidence/verify
desc: |
  Second-route check for L330 from the fresh-context adversarial
  round: the ledger recounted at orbit level by a different method
  (run detection instead of the primary's crossing loop) on 60
  random seeds up to 2^44 -- bracket, crossing identity, excursion
  identity, never-skip, the U_j cap, up-entry v/band properties,
  and drop parity -- plus an exhaustive band-boundary probe to
  j <= 22 (no odd x0 below the band floor ever crosses up).
  Exit 0 = all attacks survived.
tags: []
sources: []
created: 2026-07-24T05:10:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/g2_divergence/div/L330_entry_crossing_run_ledger/evidence/verify

[[theory/g2_divergence/div/L330_entry_crossing_run_ledger/evidence/_index|..]]

[[theory/g2_divergence/div/L330_entry_crossing_run_ledger/evidence/verify/main.py|main.py]]: ...

***

**Provenance.** `main.py` was written by the fresh-context verifier of the div
rows band during this claim's adversarial verification round,
delivered as a complete self-contained script and committed here
verbatim (the verifier-worktree path shim dropped where present,
the only edit; no flags parsed -- `--quick` is accepted and
ignored).

**What it adds.** an independent recount mechanism (run detection vs crossing
loop) on random deep seeds far beyond the four reference orbits,
and the boundary probe certifying the closed left endpoint is a
superset claim.

**Runtime.** ~1 s.
