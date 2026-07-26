---
name: g2_divergence/div/L170_size_forced_concentration/evidence
desc: |
  Machine evidence for L170: the orbit-of-27 demo certificate
  reproduced fresh (confinement mass 1 at j = 12, exact TV floor),
  window concentration on a fresh 5x+1 window, the wedge threshold
  arithmetic end-to-end in exact integers, and integer-power
  brackets for the displayed constants theta* = 1 - log_5 4 and
  sigma = log2 5 - 2. Exact arithmetic; exit 0 = green.
tags: []
sources: []
created: 2026-07-24T01:37:38Z
updated: 2026-07-24T04:56:17Z
---

# g2_divergence/div/L170_size_forced_concentration/evidence

[[g2_divergence/div/L170_size_forced_concentration/_index|..]]

[[g2_divergence/div/L170_size_forced_concentration/evidence/main.py|main.py]]:
Exact-arithmetic verifier (exit 0 = green, ~0.6 s full): pointwise
concentration (a) with both TV lower bounds on the 41-step orbit of 27, window
concentration (b) on a fresh 5x+1 window, the wedge corollary (c) end-to-end on
the 5x+1 orbit of 9, and 6-decimal certification of the displayed constants
theta* and sigma by integer power comparison.

[[g2_divergence/div/L170_size_forced_concentration/evidence/verify/_index|verify/]]:
Second-route check for L170 from the fresh-context adversarial round: exact
full-distribution TV computed with independent code against the claimed floor on
random windows of all three drivers at the parity-strict minimal depth and
beyond; identity and support membership checked arithmetically at B up to ~4e17;
degenerate B = 1 windows; a fresh 3n-1 wedge window at sigma = 2/3; the 5x+1
transport with its L169 excluded-atom tie-in. Exit 0 = all attacks survived.

***

Run `python3 main.py --quick` (or full) from this folder; both
modes cover every check.
