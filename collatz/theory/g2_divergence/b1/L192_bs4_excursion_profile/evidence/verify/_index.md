---
name: theory/g2_divergence/b1/L192_bs4_excursion_profile/evidence/verify
desc: |
  Second-route check for L192 from the fresh-context adversarial
  round: independent recomputation of all 27 demand-table cells by
  a different method (log_6 enclosures via binary search on integer
  powers; p^(5/6) via scaled integer 6th roots), including the 18
  D-demand display cells the primary never certifies, plus the
  cadence displays, the log_6 display constants, and the on-page
  relative-slack claim decided true at 1.691e-4. Exit 0 = all
  attacks survived.
tags: []
sources: []
created: 2026-07-24T02:19:14Z
updated: 2026-09-05T00:54:50Z
---

# theory/g2_divergence/b1/L192_bs4_excursion_profile/evidence/verify

[[theory/g2_divergence/b1/L192_bs4_excursion_profile/evidence/_index|..]]

[[theory/g2_divergence/b1/L192_bs4_excursion_profile/evidence/verify/main.py|main.py]]: ...

***

**Provenance.** `main.py` was written by the fresh-context verifier
of the synmint-zeta band during L192's adversarial verification
round, delivered as a complete self-contained script and committed
here verbatim.

**What it closes.** The primary evidence certifies the demand
inequality's enclosure cells; the instrument's DISPLAY columns (the
18 D-demand cells, the cadence and log_6 constants) were uncertified
until this route, which recomputes every one by a structurally
different method and decides the on-page slack claim exactly.

**Runtime.** ~1 s; no quick/full split (the `--quick` flag is
accepted and ignored).
