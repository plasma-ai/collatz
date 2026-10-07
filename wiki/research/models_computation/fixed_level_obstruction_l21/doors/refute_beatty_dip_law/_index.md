---
name: research/models_computation/fixed_level_obstruction_l21/doors/refute_beatty_dip_law
desc: |
  Walled door: the refutation program against the dip law and the
  count table — hunt a first dip at a non-Beatty level or a dip
  created by appending parity 1, across all survivor states to
  k = 40 and by explicit survivor-tree enumeration, while attacking
  the N3 table by full independent re-derivation. Walled by the
  two-line exact-integer dip argument (_proof.md step 2); every probe
  agrees.
tags: []
sources: []
status: walled
created: 2026-07-23T16:45:00Z
updated: 2026-10-07T21:10:00Z
---

# research/models_computation/fixed_level_obstruction_l21/doors/refute_beatty_dip_law

[[research/models_computation/fixed_level_obstruction_l21/doors/_index|..]]

***

**Walled** (by the claim's own [_proof](../../../../../theory/models_computation/L21_fixed_level_obstruction/_proof.md),
step 2: the dip law is a two-line exact-integer argument, so there
is no boundary regime for a search to exploit).

**The attack design.** Refute the dip law (ii) or the exact counts
(i) in three prongs. (i) Hunt a first dip at a non-Beatty level, or
a dip created by appending parity 1 to a survivor — pushed through
every survivor state at every level to k = 40 by DP, and
independently by explicit enumeration of the survivor tree (the
about 13.9 million survivor nodes at levels 0..29 each extended to
level 30, exact (a, rho, residue) state carried at each). (ii)
Attack the count table by full independent re-derivation: any
transition slip anywhere desynchronizes the tables somewhere in 40
levels; the trailing zeros of
N3(40) = 6,402,835,000 are a specific target (they are genuine).
(iii) Attack the boundary case: the equality 2^{j-1} = 3^a at
(a, j) = (0, 1) is the one place a strict-inequality version of the
law fails, so probe j = 1 separately (appending 0 to the empty
survivor gives the even-class dip with a = 0).

**Why it is walled.** Appending 1 to a survivor never dips: at
j = 1, 3 > 2; for j >= 2, survival gives 3^a > 2^{j-1} strictly, so
3^{a+1} > 3 * 2^{j-1} > 2^j. Appending 0 dips only when
2^{j-1} <= 3^a < 2^j, forcing j = bit_length(3^a), with the
equality case pinned to (0, 1) by unique factorization. Every probe
of prong (i) comes back empty, prong (ii) reproduces every count
and both exact truncated fractions, and prong (iii) confirms the
j = 1 case behaves exactly as the law states. The claim's evidence
absorbs the search as permanent deterministic legs
(append-1-never-dips across all states in range; realized dip
levels equal the Beatty set) and keeps mutation probes proving the
legs would catch an off-by-one survival test or a shifted dip law.
Reopening this door requires an error in a two-line exact-integer
argument — none is available.
