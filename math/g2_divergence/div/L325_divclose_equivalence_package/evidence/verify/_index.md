---
name: g2_divergence/div/L325_divclose_equivalence_package/evidence/verify
desc: |
  Second-route check for L325 from the fresh-context adversarial
  round: a certified log-bracket verification of the five-way
  equivalence constants 3 ln P_p <= sum 1/x_j <= (18/5) ln P_p via
  two-sided rational enclosures of e^q (Taylor + geometric tail) on
  11 distinct real orbits x multiple prefixes and 6 adversarial
  synthetic lists incl. the boundary x = 1, with a negative control
  at constant 3.4 refuted. Exit 0 = all attacks survived.
tags: []
sources: []
created: 2026-07-24T04:30:00Z
updated: 2026-07-24T04:28:55Z
---

# g2_divergence/div/L325_divclose_equivalence_package/evidence/verify

[[g2_divergence/div/L325_divclose_equivalence_package/evidence/_index|..]]

[[g2_divergence/div/L325_divclose_equivalence_package/evidence/verify/main.py|main.py]]: ...

***

**Provenance.** `main.py` was written by the fresh-context verifier of the div
rows band during L325's adversarial verification round, delivered
as a complete self-contained script and committed here verbatim
(the verifier-worktree path shim dropped, the only edit; no flags
parsed -- `--quick` is accepted and ignored). It re-implements the
orbit walk and the exp enclosures from scratch.

**What it adds.** neither the filed evidence nor any old driver tests the
(c)(1)<=>(2) constants on the log scale (they check the pointwise
polynomial lemma only); this leg certifies the log bracket
directly. The negative control -- constant 3.4, below the true
per-term supremum 1/ln(4/3) = 3.4761..., correctly refuted on the
all-1s list -- proves the certification path has teeth. Real-orbit
figures per the verifier's erratum of record: 11 distinct orbits
(the 12-entry seed list duplicates one seed).

**Runtime.** ~1 s; no quick/full split.
