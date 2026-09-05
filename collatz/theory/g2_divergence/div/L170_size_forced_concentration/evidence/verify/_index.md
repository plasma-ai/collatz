---
name: theory/g2_divergence/div/L170_size_forced_concentration/evidence/verify
desc: |
  Second-route check for L170 from the fresh-context adversarial
  round: exact full-distribution TV computed with independent code
  against the claimed floor on random windows of all three drivers
  at the parity-strict minimal depth and beyond; identity and
  support membership checked arithmetically at B up to ~4e17;
  degenerate B = 1 windows; a fresh 3n-1 wedge window at
  sigma = 2/3; the 5x+1 transport with its L169 excluded-atom
  tie-in. Exit 0 = all attacks survived.
tags: []
sources: []
created: 2026-07-24T05:10:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/g2_divergence/div/L170_size_forced_concentration/evidence/verify

[[theory/g2_divergence/div/L170_size_forced_concentration/evidence/_index|..]]

[[theory/g2_divergence/div/L170_size_forced_concentration/evidence/verify/main.py|main.py]]: ...

***

**Provenance.** `main.py` was written by the fresh-context verifier of the div
rows band during this claim's adversarial verification round,
delivered as a complete self-contained script and committed here
verbatim (the verifier-worktree path shim dropped where present,
the only edit; no flags parsed -- `--quick` is accepted and
ignored).

**What it adds.** an independent exact-TV computation (the primary's demo
floor is verified exactly attained), huge-B membership arithmetic without
materializing support sets, and the minimal-depth edge the primary
never isolates.

**Runtime.** ~0.1 s.
