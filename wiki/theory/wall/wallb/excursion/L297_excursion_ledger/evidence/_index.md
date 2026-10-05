---
name: theory/wall/wallb/excursion/L297_excursion_ledger/evidence
desc: |
  Machine evidence for L297: the census both signs (1,186 + 1,033
  excursions, L <= 12, E <= 26), EX0 decomposition-vs-direct
  regression, corruption controls BOTH directions (the undercut
  binds; the shallow corruption is ride-dominated), exact surplus
  and B_cert tables, twelve empty windows with the
  inflated-threshold control, the diagonal premise legs with a
  planted-duplicate control, the l = 12 upper-bound margin flag,
  and the data-only -1 mirror probe. Exact; ~0.1 s; exit 0.
tags: []
sources: []
created: 2026-07-24T00:21:26Z
updated: 2026-09-05T00:54:50Z
---

# theory/wall/wallb/excursion/L297_excursion_ledger/evidence

[[theory/wall/wallb/excursion/L297_excursion_ledger/_index|..]]

[[theory/wall/wallb/excursion/L297_excursion_ledger/evidence/main.py|main.py]]: ...

***

The suite rebuilds the committed census and every certified
window in exact arithmetic, with negative controls in both
directions on the decomposition (the undercut corruption binds;
the shallow corruption is dominated by the ride -- that
domination IS all-ones optimality, the lesson this suite keeps
loud). Branch (ii) of the window dichotomy is dead code at
these bytes (all windows empty); its planted-violator control
lives on the window-extension row, where branch (ii) first
executes live. Runtime ~0.1 s in both --quick and full mode
(identical); exit 0 = green.
