---
name: g2_divergence/div/L169_index_fixed_record_identity/evidence/verify
desc: |
  Second-route check for L169 from the fresh-context adversarial
  round, implemented fresh from the statement alone: 200-bit random
  seeds across all three drivers at depths to j = 14 (p = 3) /
  9 (p = 5); ENGINEERED GIANT LETTERS (seeds constructed with
  v_2(qn + d) = t for t up to 40) stressing the 2^{-gap} inverses
  far beyond natural letter sizes; and abstract letter words with
  no integers behind them, confirming the clause-(c)
  well-definedness reading. Exit 0 = all attacks survived.
tags: []
sources: []
created: 2026-07-24T05:10:00Z
updated: 2026-07-24T04:55:40Z
---

# g2_divergence/div/L169_index_fixed_record_identity/evidence/verify

[[g2_divergence/div/L169_index_fixed_record_identity/evidence/_index|..]]

[[g2_divergence/div/L169_index_fixed_record_identity/evidence/verify/main.py|main.py]]:
Fresh implementation from the statement alone: identity (a),
recursion (b), and washout (c) checked against direct ground truth
on 200-bit random seeds across all three drivers (j <= 14 at p = 3,
j <= 9 at p = 5), plus engineered giant letters (seeds built with
v_2(qn + d) = t for t up to 40) stressing the 2^{-gap} window
inverses far beyond natural letter sizes. Abstract letter words
with no integers behind them must obey the window formula from
index j on, and the excluded atom is checked at deep j on all three
drivers.

***

**Provenance.** `main.py` was written by the fresh-context verifier of the div
rows band during this claim's adversarial verification round,
delivered as a complete self-contained script and committed here
verbatim (the verifier-worktree path shim dropped where present,
the only edit; no flags parsed -- `--quick` is accepted and
ignored).

**What it adds.** no code shared with the primary; the engineered-valuation leg
probes inverse arithmetic the natural orbit data never reaches,
and the abstract-word leg tests the recursion as a formal object.

**Runtime.** ~0.1 s.
