---
name: research/spine_potential/germ_channel_lockin_l112/doors/window_budget_cap
desc: |
  Walled door: extend the episode-budget cap 2^{e(K)} <= 4^p n_0
  from orbit prefixes to arbitrary mid-orbit windows anchored at
  n_0. False by exact counterexample -- the tail window of 27's
  own orbit violates it. The window-start form and the prefix
  form are the sound statements; the claim carries them.
tags: []
sources: []
status: walled
created: 2026-07-23T12:55:00Z
updated: 2026-10-07T20:56:40Z
---

# research/spine_potential/germ_channel_lockin_l112/doors/window_budget_cap

[[research/spine_potential/germ_channel_lockin_l112/doors/_index|..]]

***

Walled by exact counterexample; the brick is a computation, checked
in the claim's evidence.

**The approach.** Strengthen clause (iv)'s cap from K-block PREFIXES to
arbitrary K-block windows of the orbit of n_0, keeping the anchor n_0:
"any K-block window with p odd steps and e(K) halvings satisfies
2^{e(K)} <= 4^p n_0". The charge inequality of (iv) is window-safe, so
the strengthened cap would make the whole episode budget window-local
and spare the level-W machinery its prefix bookkeeping.

**The wall.** The strengthened form is FALSE. On the orbit of 27, the
tail window from 3077 down to 1 has p = 9 odd steps and e(K) = 26
halvings, and 2^26 = 67108864 > 4^9 * 27 = 7077888. The failure is
structural, not marginal: a mid-orbit window starts at a value x_s far
above n_0, and the product identity of
[[theory/spine_potential/L92_renormalized_value_identity/_index|L92]] anchors
the window's halvings to x_s, not to n_0. The sound window statement --
2^{e(K)} <= 4^p x_s with the window start in place of n_0 -- follows by
the same one-line derivation and is carried in the claim's statement
(clause (iv)); the n_0-anchored cap holds exactly on prefixes, where
x_s = n_0.

**What survives the wall.** Both sound forms, checked in the claim's
evidence: the prefix cap over every prefix of every tested orbit (a
violation search expecting zero hits), the window-start form over every
window starting at a sampled block of each tested orbit (every third
block; every seventh in quick mode), and the counterexample itself
re-verified as an exhibit (the evidence FAILS if the exhibit stops
violating the unsound form -- the wall is load-bearing, not decorative).
