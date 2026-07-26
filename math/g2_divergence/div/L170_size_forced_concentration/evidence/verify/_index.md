---
name: g2_divergence/div/L170_size_forced_concentration/evidence/verify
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
updated: 2026-07-24T04:55:40Z
---

# g2_divergence/div/L170_size_forced_concentration/evidence/verify

[[g2_divergence/div/L170_size_forced_concentration/evidence/_index|..]]

[[g2_divergence/div/L170_size_forced_concentration/evidence/verify/main.py|main.py]]:
computes the EXACT full-distribution total-variation distance from
Haar-on-coset with its own Fraction code on random windows of all
three drivers (3x+1, 3n-1, 5x+1), checking the claimed floor
1 - (B+1)/p^{j-1} never exceeds it plus the pointwise identity and
support membership. Boundary legs isolate the parity-strict minimal
depth, B = 1 windows, and a vacuously-floored window; a fresh 3n-1
wedge window is run end-to-end with own rational threshold
arithmetic, and a fresh 5x+1 transport confirms confinement mass
exactly 1 with the depth-2 support inside the four accessible
non-excluded atoms (the L169 tie-in).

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
