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
updated: 2026-10-07T20:51:07Z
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
mechanism this door asks to port]] certifies N5(k) >= c5 2^k for an
explicit positive rational
c5: a geometric weight on the excess ladder (c = 17/13) bounds the
mass dying at jump levels beyond the base point k0 = 600 by an exact
tail D < f(600), so a positive fraction of all parity words never
dips. The natural port replaces the m = 5 jump census by the m = 3
driving word and asks for the same tail bound.

**Why it fails at m = 3, structurally.** The death series always
converges, since f(k) = N(k)/2^k is non-increasing: the total death mass
beyond k0 is f(k0) - lim f(k). The ledger's convergence input is a
weight bound D on that tail strictly below f(k0). The jump density
is theta' = log_m 2: about 0.43 at m = 5 but about 0.63 at m = 3,
and L493's _proof.md closing remark shows no weight works at m = 3:
for c > 1 the weight cannot contract at jump density above 1/2
(AM-GM), and for 0 < c <= 1 the brick gives lim f(k) = 0, so the
whole of f(k0) dies and D >= f(k0). The failure is therefore not
that the ledger's sums were estimated too loosely: no correct
accounting can certify a positive fraction at m = 3, because the
ported conclusion is false.

**What survives the wall.** The floor of
[[theory/models_computation/L497_m3_survival_growth_floor/_index|L497]]
is the honest m = 3 replacement for the ported statement: survival
mass grows at a certified rate at least 19/10, i.e. the death
pressure removes at most a geometric factor (2/1.9)^k, up to the
constant (19/10)^512 -- the two-sided window [19/10, r3] of the
pair is the tier 1 account of the m = 3 rate. A separate
[[research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/_index|author argument identifies the rate as 2^H(log_3 2), H the binary entropy in bits, with a k^(-3/2) correction]],
at author standing.
