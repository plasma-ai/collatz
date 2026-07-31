---
name: spine_potential/L528_g2_prime_top_density_kill/routes/ess_sunit_window_kill/evidence
desc: |
  The route's multi-probe evidence: the preserved baseline b=0 leg, the
  signed indexed extension, the exact ten-branch degeneracy leg, the
  conductor-growth certificate with its independent crosscheck, the
  scale-relative powered kill test, and the anchor-barrier probe — each
  runnable separately and through one aggregator.
tags: []
sources: []
created: 2026-07-30T19:16:11Z
updated: 2026-07-31T06:22:17Z
---

# spine_potential/L528_g2_prime_top_density_kill/routes/ess_sunit_window_kill/evidence

[[spine_potential/L528_g2_prime_top_density_kill/routes/ess_sunit_window_kill/_index|..]]

[[spine_potential/L528_g2_prime_top_density_kill/routes/ess_sunit_window_kill/evidence/anchor_barrier/_index|anchor_barrier/]]: The anchor-barrier probe behind the route's scope bar: exact
enumeration of <2,3> mod D at every enumerable rung (K<=17) shows
the unbounded-anchor minimum representative is 1,1,1,1,13 while
bits(D) grows 3->23; a BSGS discrete log exhibits the hit
13·D' ≡ 2^1741951129 mod D at K=29 (41-bit conductor); the exact
index table shows <2> has index at most 112 in (Z/D)* at every
spine rung with K<=53. Exit 0; ~3 min.

[[spine_potential/L528_g2_prime_top_density_kill/routes/ess_sunit_window_kill/evidence/baseline_b0/_index|baseline_b0/]]: The original 43-rung exact b=0 probe, preserved byte-for-byte: per
consecutive rung pair on the spine to K <= 200,000, sweeps the
bit-length + 16 offset window of the doubling walk (both signs) and
prints the minimum's bit length against the conductor's. Skips the
one rung pair with D' = 1 (declared). Exit 0; ~2 min.

[[spine_potential/L528_g2_prime_top_density_kill/routes/ess_sunit_window_kill/evidence/conductor_monotonicity/_index|conductor_monotonicity/]]: The strict conductor-growth certificate: exact rational atanh
intervals certify 649 spine rungs (14 direct-integer transitions,
all K<=359; 634 by the L328 bit criterion, thirty of them
cross-checked exactly on the overlap), criterion constants
re-derived from the L328 citation pin at run time, tail inequalities
checked exactly; plus an independent alternative-series crosscheck
reproducing all 648 transition records byte-canonically. Exit 0; <5 s.

[[spine_potential/L528_g2_prime_top_density_kill/routes/ess_sunit_window_kill/evidence/degenerate_tree/_index|degenerate_tree/]]: The exact machine leg of the degenerate-tree lemma: all ten
2-subsets generated and their certificate table validated on every
degenerate event found; rank six by exact elimination; A(4,6)
instantiated; the conductor bound (3) verified in exact tenth
powers at all 45 spine rungs to K<=200000; the prefix event grid
exhausted at the repaired S=B(1+2^c). Exit 0; ~1 s.

[[spine_potential/L528_g2_prime_top_density_kill/routes/ess_sunit_window_kill/evidence/extended_probe/_index|extended_probe/]]: The signed indexed extension of the baseline probe: b=0 and
1<=b<=32 exhausted through K<=200000, plus the full joint (b,t)
window by complete rung to a declared 120,000,000-signed-point
boundary (through K=4961). 188,817,666 points over the three
sweeps; 8,113 raw representatives below 2^64 retained as 315
least-chain heads, per-sign. Exit 0; ~10 min.

[[spine_potential/L528_g2_prime_top_density_kill/routes/ess_sunit_window_kill/evidence/main.py|main.py]]: The multi-probe aggregator: runs every probe leg below and fails
if any fails. Exit 0; about fifteen minutes, dominated by the
extended probe's 188.8-million-point sweep.

[[spine_potential/L528_g2_prime_top_density_kill/routes/ess_sunit_window_kill/evidence/powered_kill_test/_index|powered_kill_test/]]: The scale-relative kill test with detection power: over all 88
(rung × sign) cells of the b=0 sweep to K<=200000 — including the
D'=1 pair the other probes skip — the excess of each windowed
minimum's deficit over the equidistribution prediction is tested
against a Bonferroni alarm level of log2(88)+10 = 16.45 bits.
Worst observed excess 5.89 bits: NO ALARM. Exit 0; ~20 s.

***

The multi-probe shape per the corpus evidence contract: per-probe
subdirectories, each a deterministic leg exiting 0 iff green, with the
top-level aggregator's only job to run every probe and fail if any
fails. Mutation audits live beside the legs they bite and are run by
whoever grades the claim, never as a global gate.
