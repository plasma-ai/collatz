---
name: g2_divergence/div/L330_entry_crossing_run_ledger/evidence/verify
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
updated: 2026-07-24T04:55:40Z
---

# g2_divergence/div/L330_entry_crossing_run_ledger/evidence/verify

[[g2_divergence/div/L330_entry_crossing_run_ledger/evidence/_index|..]]

[[g2_divergence/div/L330_entry_crossing_run_ledger/evidence/verify/main.py|main.py]]:
recounts the ledger at orbit level by run detection — an independent
method versus the primary's crossing loop — on 60 random odd seeds up
to 2^44, checking the exact-Fraction run-mass bracket, the crossing
identity at every j, never-skip, the U_j identity and cap, up-entry
v/band properties, and drop parity; a second leg probes the band
boundary for j = 2..40 (exhaustively for j <= 22), certifying no odd
x0 below the closed left endpoint ever crosses up. Exit 0 iff no
witness is found.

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
