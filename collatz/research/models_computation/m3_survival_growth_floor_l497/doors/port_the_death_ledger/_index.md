---
name: research/models_computation/m3_survival_growth_floor_l497/doors/port_the_death_ledger
desc: |
  Walled door: port the m = 5 positive-fraction survival mechanism
  (the death ledger of L493, rate exactly 2) to m = 3. The wall is
  a theorem: L498 gives N3(k)/2^k <= (966/1000)^k, so the m = 3
  never-dip fraction tends to 0 and no positive-fraction statement
  is available -- the ledger's convergence input fails at m = 3 for
  a structural reason, not a bookkeeping one.
tags: []
sources: []
status: walled
created: 2026-07-23T17:05:00Z
updated: 2026-09-05T00:54:50Z
---

# research/models_computation/m3_survival_growth_floor_l497/doors/port_the_death_ledger

[[research/models_computation/m3_survival_growth_floor_l497/doors/_index|..]]

***

**Walled.** The brick is a theorem:
[[theory/models_computation/L498_m3_survival_upper_bound/_index|L498]]
certifies N3(k) <= r3^k with r3 < 1932/1000 < 2, hence
N3(k)/2^k <= (966/1000)^k -> 0. Any port of the m = 5
positive-fraction mechanism to m = 3 would conclude
liminf_k N3(k)/2^k > 0, contradicting the brick. This door stays
walled unless L498 falls.

**What the ported mechanism would be.** At m = 5 the death ledger
of
[[theory/models_computation/L493_m5_survival_lower_bound/_index|L493, the
mechanism this door asks to port]] certifies N5(k) >= c 2^k for an
explicit positive rational
c: the fraction of extension mass dying at each jump level is
summable, so a positive fraction of all parity words never dips.
The natural port replaces the m = 5 jump-level bookkeeping by the
m = 3 driving word and asks for the same summability.

**Why it fails at m = 3, structurally.** The ledger's convergence
input is that the fraction of extension mass dying at jump levels
is summable. The jump density is theta' = log_m 2: about 0.43 at
m = 5 but about 0.63 at m = 3, and the denser jumps hold the
surviving mass close enough to the death barrier that the per-level
death fraction stays bounded away from summability (heuristic
reading; the brick is the proof). The failure is therefore not that
the ledger's sums were estimated too loosely: no correct accounting
can converge at m = 3, because the ported conclusion is false.

**What survives the wall.** The floor of this claim is the honest
m = 3 replacement for the ported statement: survival mass grows at
a certified rate at least 19/10, i.e. the death pressure removes at
most a geometric factor (2/1.9)^k -- the two-sided window of the
pair is the complete published account of the m = 3 rate.
