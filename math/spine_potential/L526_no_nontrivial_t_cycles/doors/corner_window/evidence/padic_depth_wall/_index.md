---
name: spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/evidence/padic_depth_wall
desc: |
  The padic_depth_wall page's engines (stdlib, exact; each takes an
  output directory, prints one line per check, terminal line
  status=pass): main.py — 19 checks: the corner side conditions from
  (A, K, 92), the Delta > 2^(A-74) certificate by Mercator enclosure
  cross-checked against libmpdec and L619's banked corner floor t_0
  (23 digits), Theorem 1 at 49 cells/734 translation rows, Theorem 2
  at 650 (cell, depth) pairs with the injectivity gap closed, Theorem
  3 over 1600 (x, N) rows with bijectivity mod 2^n (n <= 12), Theorem
  4's certificates (both binomial bounds n <= 29, the exact worst-block
  inequality), Theorem 5 over 37,002 congruence rows with the real
  cycles and branching counts, Theorem 6's greedy witness at every
  depth m <= 11, the cone read's structure-blindness control, and the
  twin split with its side condition. resolve_check.py — the
  independent fourth implementation, 12 checks: series-free/ln-free
  certificates (square-and-compare log bits + directed-rounding
  integer-sqrt chain reproducing the certificate, t_0, and T < X*),
  top-position-recursion enumeration, Theorems 1-6 on fresh data
  (exact saturation at the A = 6m boundary; content-blindness at a
  different cell and modulus), Theorem 4's safe constants pinned both
  directions, and Theorem 7 (growth lemma exhaustive at M <= 11,
  DP-image covering at all cells a <= 24 plus targeted cells to
  M = 37 including composite 25 and 35, the cube construction at
  s = M-1, the (8,5) at M = 13 non-covering control).
  sieve_calibration.py — the 15 reachable analogue cells with A <= 24
  (Section 5a): true cycles by orbit simulation, 2-adic survivor
  counts at every depth, full-depth 3-adic survivors (report.json's
  tail_only field), reachable-set sizes, and the head/tail synergy
  test.
tags: []
sources: []
created: 2026-07-31T14:29:00Z
updated: 2026-07-31T14:30:59Z
---

# spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/evidence/padic_depth_wall

[[spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/evidence/_index|..]]

[[spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/evidence/padic_depth_wall/main.py|main.py]]: ...

[[spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/evidence/padic_depth_wall/resolve_check.py|resolve_check.py]]: ...

[[spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/evidence/padic_depth_wall/sieve_calibration.py|sieve_calibration.py]]: ...

***
