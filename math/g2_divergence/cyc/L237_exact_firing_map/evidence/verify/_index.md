---
name: g2_divergence/cyc/L237_exact_firing_map/evidence/verify
desc: |
  Second-route check for L237 from the fresh-context adversarial
  round (own log series, own CF, own mechanism): the entire 50-row
  firing table (n_req + X_fire) recomputed independently with an
  own-both-sides battery per row, an untested-region extension to
  m = 141..160 confirming the structure is no tabulation artifact,
  the plateau increment law verified exactly, n_req(91) = 36
  certified both sides, and X_fire(92) bracketed in (2^69, 2^70).
  Exit 0 = all attacks survived.
tags: []
sources: []
created: 2026-07-24T04:55:00Z
updated: 2026-07-25T00:56:51Z
---

# g2_divergence/cyc/L237_exact_firing_map/evidence/verify

[[g2_divergence/cyc/L237_exact_firing_map/evidence/_index|..]]

[[g2_divergence/cyc/L237_exact_firing_map/evidence/verify/main.py|main.py]]: Recomputes
the entire 50-row firing table from its own Mercator log series,
own continued-fraction engine, and own direct mechanism (disjoint
from the primary's atanh route), with a both-sides DirectFire
battery at every row. It extends to the untested m = 141..160,
verifies the plateau increment law in its exact integer form, pins
the fire sets at X_0 and X*, and brackets X_fire(92) in
(2^69, 2^70).

***

**Provenance.** `main.py` was written by the fresh-context verifier
of the cyc corner band during L237's adversarial verification round,
delivered as a complete self-contained script and committed here
verbatim except for the docstring's proof-page filename, updated to
the corpus's `_proof.md` name (no flags parsed -- `--quick` is
accepted and ignored).
Mercator log series and an own CF engine, disjoint from the primary
evidence's route.

**What it adds.** The full 50-row table recomputed by an independent
mechanism; twenty rows beyond the table (m = 141..160) the primary
never sweeps, confirming strict increase, both-sides agreement, and
n_req >= 2 throughout; and the plateau increment law (increments in
{floor(s/ln 2), ceil(s/ln 2)} along every n_req plateau) checked
exactly.

**Runtime.** ~4 s.
