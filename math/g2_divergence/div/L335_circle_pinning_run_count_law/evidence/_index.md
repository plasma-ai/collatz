---
name: g2_divergence/div/L335_circle_pinning_run_count_law/evidence
desc: |
  Machine evidence for L335: exact-rational circle-lemma sweeps, a
  fresh cut-chain/arc census with the recorded sharpness census
  quoted, the subadditive law against exhaustive block dwell
  censuses and the four reference orbits, the law-comparison grid
  (seven small exceptions exact), and exact certificates for every
  suppression and hover-kill display. Exit 0 = green.
tags: []
sources: []
created: 2026-07-24T00:17:02Z
updated: 2026-07-24T04:55:40Z
---

# g2_divergence/div/L335_circle_pinning_run_count_law/evidence

[[g2_divergence/div/L335_circle_pinning_run_count_law/_index|..]]

[[g2_divergence/div/L335_circle_pinning_run_count_law/evidence/main.py|main.py]]:
Exact-Fraction verifier (exit 0 = green, ~0.3 s): the circle lemma's branch
geometry and seam identities to j = 48, a fresh cut-chain/arc census with
sharpness p_j(m) = m + 1 on the scanned subrange, the run-count law against
exhaustive dwell censuses to j = 12, the law-comparison grid to j = 60,
reference-orbit legs, the suppression-tail recurrence with its displays, and
the hover-kill certificates to j = 2000.

[[g2_divergence/div/L335_circle_pinning_run_count_law/evidence/verify/_index|verify/]]:
Second-route check for L335 from the fresh-context adversarial round: an
independent itinerary census by arc-endpoint + midpoint sampling in exact
rationals (no reuse of the primary's arc logic) at j = 2..12, the law
brute-forced on blocks outside the primary's scan (j = 13, 14) with hover
linearization, the orbit form on a fresh 18-digit seed, and boundary probes
(gamma dwell 1 at every even j <= 18, in-block letter dichotomy, integer step
equality). Exit 0 = all attacks survived.

***

Run `python3 main.py --quick` (or full) from this folder; both modes
cover every check.
