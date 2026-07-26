---
name: wall/wallb/d4_d5/L205_terras_instrument/evidence
desc: |
  Machine evidence for L205: per-class certificates rebuilt at
  K <= 12 with no threshold raise, twin word-set identity, exact
  budget tables to K = 64 with all pinned values, the bar exhibit
  at members ~2^186, forcing constants and the telescoped endpoint
  inequality, both supermartingale caps in integer form, the exact
  descent DP, and the q = 3 control grid.
tags: []
sources: []
created: 2026-07-24T03:05:04Z
updated: 2026-07-24T03:05:04Z
---

# wall/wallb/d4_d5/L205_terras_instrument/evidence

[[wall/wallb/d4_d5/L205_terras_instrument/_index|..]]

[[wall/wallb/d4_d5/L205_terras_instrument/evidence/main.py|main.py]]: Exact
integer/Fraction legs: certificates rebuilt K <= 12 (no n0 raise), twin
identity, budget pins to K = 64, bar exhibit at ~2^186, forcing
bracket + telescoping, supermartingale caps, the descent DP, and the q = 3
control; exit 0 iff all checks pass.

***

`main.py` (exact integer/Fraction arithmetic, deterministic, exit 0 =
green; `--quick` ~0.1 s, full ~0.2 s) checks, in order: the vendored
word calculus verified in-file (bijection, window identity, and
sign(c_w) = c for all six (q, c) at sampled K <= 12); the certificate
family rebuilt from scratch at K = 1..12, every class decided by the
squared big-integer inequality at its binding member with
n0 = 2^(2K+6) never raised, exceptional counts matching the binomial
budget formula, the window-constant bound |c_w| <= q^o 2^(K-o)
enforced on every class, and every admitted class descending below
its start;
the twin word-set identity with twin validity (limit decision plus
finite check); the budget pins (eps_3(12) = 397/2048, eps_3(64) =
302210786238405829/2^64, the ceiling wobble, eps_5(12), eps_5(48),
eps_9(12), and the delta sign witness at every tabulated K); the bar
exhibit -- anchor family in the heavy class 1^K at members ~2^186
with the (C1)-refutation signs, general-q anchors at q in {5, 9},
jump words admitted with exact decrease, and the K = 1 note; the
forcing legs -- the p*_3(8) display bracket certified against
rational enclosures of log2 3 obtained by integer power comparison
at convergent scales (p* monotone decreasing in log2 3), and the
telescoped endpoint inequality replayed in squared form on an
explicit 40-block orbit segment; and the K1 leg -- both walk
minorants as exhaustive implication windows, both supermartingale
certificates as cleared-denominator big-integer inequalities with
their certified caps, the exact descent DP with pinned values under
the cap, and the q = 3 control grid. Budget and DP tables land in
`output/` and the per-class certificates in `output/certs/`
(regenerated artifacts, zero evidentiary weight; they reproduce the
prior corpus's committed certificate records exactly). Full mode
widens the bijection sample, the certificate range to K = 12, the
twin identity to K = 10, the exhibit grid, and the DP horizon to
k = 24.
