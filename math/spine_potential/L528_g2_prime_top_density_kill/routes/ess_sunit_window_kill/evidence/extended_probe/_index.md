---
name: spine_potential/L528_g2_prime_top_density_kill/routes/ess_sunit_window_kill/evidence/extended_probe
desc: |
  The signed indexed extension of the baseline probe: b=0 and
  1<=b<=32 exhausted through K<=200000, plus the full joint (b,t)
  window by complete rung to a declared 120,000,000-signed-point
  boundary (through K=4961). 188,817,666 points over the three
  sweeps; 8,113 raw representatives below 2^64 retained as 315
  least-chain heads, per-sign. Exit 0; ~10 min.
tags: []
sources: []
created: 2026-07-31T05:30:00Z
updated: 2026-07-31T06:22:17Z
---

# spine_potential/L528_g2_prime_top_density_kill/routes/ess_sunit_window_kill/evidence/extended_probe

[[spine_potential/L528_g2_prime_top_density_kill/routes/ess_sunit_window_kill/evidence/_index|..]]

[[spine_potential/L528_g2_prime_top_density_kill/routes/ess_sunit_window_kill/evidence/extended_probe/main.py|main.py]]: Three exact-integer sweeps with least-chain-head dedup (the
whole-window doubling-segment merged-orbit rule), per-sign census,
and the known five-term identity as a read-back gate. Exits 0.

[[spine_potential/L528_g2_prime_top_density_kill/routes/ess_sunit_window_kill/evidence/extended_probe/mutation_audit.py|mutation_audit.py]]: Fixture tamper detector: ten pre-registered seams corrupted
separately must each force nonzero exit.

[[spine_potential/L528_g2_prime_top_density_kill/routes/ess_sunit_window_kill/evidence/extended_probe/output/_index|output/]]: ...

***

Census facts and their honest scope: the only repeated values occur at
K ≤ 12 (eighteen values, all forced by tiny conductors); every
conductor through K = 41 has at most 59 bits, so 314 of the 315 heads
sit below the 2^64 threshold by construction, and only the single
K = 53 head (equidistribution expectation 2.5) is informative. The
≥128-bit recurrence alert therefore fired on an empty set: this census
is finite bookkeeping with essentially no detection power past rung 8
— the powered kill test beside this probe is the leg with power. The
rung pair with D′ = 1 is skipped (declared in the leg's docstring), so
the degeneracy lemma's s = 0 branch is untested here; it is exercised
on witnesses by the degeneracy leg's grid. The three sweeps' boundaries
are stated resource boundaries, never targets: the joint sweep stops
when the next whole rung would exceed the declared point budget.
