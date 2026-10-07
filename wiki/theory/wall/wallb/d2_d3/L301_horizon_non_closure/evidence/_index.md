---
name: theory/wall/wallb/d2_d3/L301_horizon_non_closure/evidence
desc: |
  Machine evidence for L301: the L3 enclosure, LTE closed forms,
  the four family grids at the horizon (members beyond 2^190 in
  full mode), the LTE ladder reads, the conditional cone with an
  exhibited point and the B1-domination demonstration, the
  depth-budget bijection instances, and the exhaustive
  deep-ender censuses at bitlen 16/18/20. Quick ~0.2 s, full
  ~1 s, exact integer arithmetic only.
tags: []
sources: []
created: 2026-07-24T02:20:05Z
updated: 2026-10-07T22:44:06Z
---

# theory/wall/wallb/d2_d3/L301_horizon_non_closure/evidence

[[theory/wall/wallb/d2_d3/L301_horizon_non_closure/_index|..]]

[[theory/wall/wallb/d2_d3/L301_horizon_non_closure/evidence/main.py|main.py]]: ...

[[theory/wall/wallb/d2_d3/L301_horizon_non_closure/evidence/verify/_index|verify/]]: Candidate independent verification code: horizon-family/depth-budget reproduction and statement-wording regression. Deterministic,
exact arithmetic, exit 0 = all named checks pass. The source report was
graded void on a reporting-ceremony omission, so this code carries no tier
or refutation warrant unless a contract-complete pass later adopts it.
Distinct keeper legs from the second verification pass are now adopted
below; adoption is custody only and asserts neither tier nor refutation.

***

One self-contained leg. `main.py` re-derives the door-2 exact core
(map, valuations, window increment profile over U_PRIMARY, family
constructors) as a fresh trimmed vendored slice and checks every
load-bearing numeric of the statement: the L3 enclosure by integer
power comparison, the LTE closed forms, the four family grids with
per-member closed-form assertions (members beyond 2^190 in full mode),
the ladder reads 2 + s, the conditional cone (the exhibited point
(0, 1, 0, -1, -1), which has B1 = 0 and so lies on the cone's face
B1 = 0, not in its interior, plus the B1-domination demonstration behind
the conditional wording; `main.py` labels the point "interior"), the
depth-budget bijection at (k, d) in {(6,4), (10,6)} plus (12,4) in
full mode, and the exhaustive endpoint-depth censuses (bitlen 16
quick; 16/18/20 full — the census counts are re-derived, not copied:
the histogram is recomputed from scratch and compared against the
recorded values). Runtimes: `--quick` ~0.2 s, full ~1 s. Exit 0 =
green in both modes.
