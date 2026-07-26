---
name: wall/wallb/d1/L193_kernel_replay_mu_census/evidence
desc: |
  Machine evidence for L193: LTE exactness and the attainment
  family at r <= 6, the minima and the 89478485 peak, second
  bar-chains at the next AP exponent, the q = 9 and q = 17
  instances (completion congruence re-derived), and the full
  backward-cascade census r <= 4, E <= 20, both signs, with forward
  re-verification, margin identity and C2'a on every chain. Exact
  integers in every verdict path; forward-scan second route
  compared cell-for-cell.
tags: []
sources: []
created: 2026-07-24T02:22:16Z
updated: 2026-07-24T02:23:22Z
---

# wall/wallb/d1/L193_kernel_replay_mu_census/evidence

[[wall/wallb/d1/L193_kernel_replay_mu_census/_index|..]]

[[wall/wallb/d1/L193_kernel_replay_mu_census/evidence/main.py|main.py]]:
Exact-integer verifier (exit 0 = green, < 1 s --quick, < 5 s full): LTE
exactness nu_3(2^(3^(r-1)) + 1) = r and the attainment family
forward-replayed at r <= 6, the known minima 1, 3, 151, 26512143 with
the 89478485 peak beyond both historical fences, second bar-chains at
the next AP exponent, the q = 9 and q = 17 instances with the completion
congruence re-derived, and the full backward-cascade census (r <= 4,
E <= 20, both signs) with forward re-verification, the margin identity,
and the C2'a residue invariant on every chain, pinning the census
counts, headline cells, and the bar-empty (2,10)+ corner with its
W1-tight decomposition.

[[wall/wallb/d1/L193_kernel_replay_mu_census/evidence/verify/_index|verify/]]:
Independent second route for L193's census: forward scan over odd v_0 < 2^E
(completeness bound rho <= 3^r 2^(E-r), hence v_0 < 2^E), both signs, compared
cell-for-cell against the backward divisibility cascade recomputed in-file —
same realized class set, same minima, same witness words and values; census
counts and headline cells re-checked on the scan table.

***

One self-contained suite (main.py, 34 executed checks) covering
every load-bearing numeric of the statement, plus the independent
forward-scan recompute under verify/. Runtimes: main.py
--quick (census at E <= 14) < 1 s, full (E <= 20) < 1 s;
verify/main.py --quick < 1 s, full < 1 s. Exit 0 = green in
all four runs. The census legs assert the margin identity and the
C2'a residue invariant on every enumerated chain, aggregate the
counts (43 / 43 / 27 full; 25 / 25 / 21 quick), and pin the
headline cells and the bar-empty (2,10)+ corner with its W1-tight
numerator decomposition.
