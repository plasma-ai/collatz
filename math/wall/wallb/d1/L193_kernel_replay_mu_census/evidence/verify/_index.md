---
name: wall/wallb/d1/L193_kernel_replay_mu_census/evidence/verify
desc: |
  Independent second route for L193's census: forward scan over
  odd v_0 < 2^E (completeness bound rho <= 3^r 2^(E-r), hence
  v_0 < 2^E), both signs, compared cell-for-cell against the
  backward divisibility cascade recomputed in-file — same realized
  class set, same minima, same witness words and values; census
  counts and headline cells re-checked on the scan table.
tags: []
sources: []
created: 2026-07-24T02:22:16Z
updated: 2026-07-24T02:22:16Z
---

# wall/wallb/d1/L193_kernel_replay_mu_census/evidence/verify

[[wall/wallb/d1/L193_kernel_replay_mu_census/evidence/_index|..]]

[[wall/wallb/d1/L193_kernel_replay_mu_census/evidence/verify/main.py|main.py]]: Re-derives
the census table by the opposite route: a forward scan over every
odd v_0 < 2^E_max, both signs, complete in range by the in-file
bound rho <= 3^r 2^(E-r), compared cell-for-cell against a
recomputation of the backward word-space cascade -- same realized
class set, same minimum rho, same witness word and v_0 on every
class. Census counts and headline cells are re-checked on the scan
table.

***

The scan is the opposite derivation direction from main.py's
word-space cascade: it never enumerates words, only forced forward
chains from every odd start below the bound, so agreement
cell-for-cell is a genuine two-route confirmation of the table (the
in-folder restatement of the original script-vs-script comparison).
The completeness bound is checked as its own certificate. Runtimes:
--quick (E <= 14) < 1 s; full (E <= 20) < 1 s. Exit 0 = green.
