---
name: theory/g2_divergence/cyc/L236_corner_both_signs_duty/evidence/verify
desc: |
  Second-route check for L236 from the fresh-context adversarial
  round (own log series, own CF, own enumeration): corner constants
  and eps43/Lambda brackets reproduced, the toy battery re-counted
  (exactly 191), an adversarial all-upper scan of 1635 structured
  candidates below q_43 plus the BA floor, and the off-corner
  negative controls the primary lacks (all-upper m = 2 witnesses at
  a generic cell and the doubled corner). Exit 0 = attacks survived.
tags: []
sources: []
created: 2026-07-24T04:30:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/g2_divergence/cyc/L236_corner_both_signs_duty/evidence/verify

[[theory/g2_divergence/cyc/L236_corner_both_signs_duty/evidence/_index|..]]

[[theory/g2_divergence/cyc/L236_corner_both_signs_duty/evidence/verify/main.py|main.py]]: ...

***

**Provenance.** `main.py` was written by the fresh-context verifier of the cyc
corner band during L236's adversarial verification round, delivered
as a complete self-contained script and committed here verbatim
(no flags parsed -- `--quick` is accepted and ignored). Mercator
series, not the primary's atanh route.

**What it adds.** the negative controls: explicit all-upper m = 2 witnesses
at the generic cell (10, 16) and at the doubled corner (2 q_43, 2 p_43),
demonstrating the duty genuinely fails off-corner -- the exact sum
= q_43 is load-bearing, not decorative. Plus the adversarial corner
scan (no structured candidate within eps43).

**Runtime.** ~0.1 s; no quick/full split.
