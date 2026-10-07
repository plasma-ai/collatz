---
name: research/g0_cycles/hercher_ladder_stall_l119/doors/margin_route_uniformity
desc: |
  Door (walled): no uniform-in-m margin lower bound can close the
  per-m window at any fixed verified floor. Refuted by exhibited
  witnesses -- at every computed m (92..160 dense, 200/300/400/500),
  the odd-index convergents p_n/q_n of delta in (entry, 0.8999*ceiling)
  give cycle-shaped pairs whose margin Lambda_n = p_n ln 2 -
  q_n ln 3 already lies below the cycle-equation upper bound
  U(q_n, m). By exhibited pairs, not constants: no two-log
  refinement changes it.
tags: []
sources: []
status: walled
created: 2026-07-23T17:40:00Z
updated: 2026-10-07T22:28:52Z
---

# research/g0_cycles/hercher_ladder_stall_l119/doors/margin_route_uniformity

[[research/g0_cycles/hercher_ladder_stall_l119/doors/_index|..]]

***

**Status: walled** (prose judgment on computation: the
refutation is by exhibited witness pairs, exhaustively at every
computed m; no theorem row carries it because it is a
counterexample family, not a positive claim). The computation is
not retained in the tree; a high-precision recomputation
(2026-10-07; 400-digit decimal arithmetic, not interval-certified;
entry K > 7.5311e11, ceiling 1.4784 m delta^m, c_m at
X_0 = 2^71 - 1) reproduces the witness counts below and found the
dense range's only non-witnesses at m = 120, 129 and 159; the
m = 159 one, q_69 ~ 1.344e34, sits at 0.89996 of the ceiling, so the
witnessed band was restated (2026-10-07) from below 0.90 to below
0.8999 of the ceiling.

**The route.** At the verified floor 2^71 - 1 the ladder's stall
leaves the K-window (entry(m), ceiling(m)) open for every m >= 92,
and any fixed floor leaves every large m open (m = 92 itself clears
at X_0 = 2^74 - 1, L119's floor pricing).
The margin route asks for a uniform-in-m lower bound on the margin
Lambda = (K+L) ln 2 - K ln 3 -- some f with f(K) <= Lambda for all
cycle-shaped (K, L) and all m -- strong enough to contradict the
cycle-equation upper bound U(K, m) = m c_m 2^{-r_m K},
r_m = (delta - 1)/(delta^m - 1) (the SdW Lemma-7 side; note r_m
collapses like delta^{-m}) somewhere in the window, closing it
without climbing the ladder.

**The wall.** For an odd-index convergent p_n/q_n of delta the pair
(K, L) = (q_n, p_n - q_n) is cycle-shaped -- the ratio (K+L)/K =
p_n/q_n lies in the window on the upper side of delta and the
margin is positive -- with margin EXACTLY
Lambda_n = p_n ln 2 - q_n ln 3. Any admissible f therefore satisfies
f(q_n) <= Lambda_n. The computation exhibits, for every
computed m (92..160 dense and 200/300/400/500), that every odd
convergent with q_n in (entry(m), 0.8999 ceiling(m)) has
Lambda_n < U(q_n, m): witness counts 10 / 10 / 18 / 33 / 52 / 75 /
93 at m = 92 / 100 / 140 / 200 / 300 / 400 / 500, deepest witness
q_n ~ 4.1e102; at m = 92 no non-witness below the ceiling
exists at all, and where one exists it sits at 0.89996-0.964 of the
ceiling. Hence f(q_n) <= Lambda_n < U(q_n, m): no uniform f can
contradict the cycle-equation bound at any witnessed convergent, so
none closes the window of any computed m -- and the deficit
log_2(U(q_n, m)/Lambda_n) GROWS with m (the window widens ~log_2 delta
bits per unit m while Lambda_n is m-free). The refutation is by
exhibited pairs, not by constants: no refinement of the two-log
constant (Rhin's 13.3, LMN, Matveev, or any future f) changes it.

**What survives.** The only K-range a margin bound could still act on (the
top ~10 percent of the window, from 0.89996 of the ceiling at m = 159, where
the continued-fraction gap itself exceeds the cycle-equation bound) is reachable
only by the ladder climb, whose stall the parent claim prices in verification
floor (clearing threshold (2^73 - 1, 2^74 - 1]). The surviving inputs are floor
growth (shown to be brute force in the parent's part E) and non-margin input at
the witnessed convergents --
[[research/g0_cycles/hercher_ladder_stall_l119/doors/integrality_at_witnessed_convergents/_index|the
open integrality door]]. The m-aware margin shape (an f growing with m) is a
different ask -- that is
[[research/g0_cycles/sdw_ceiling_anatomy_l116/doors/m_aware_margin_bound/_index|L116's N2
door]], judged there to be beyond current linear-forms technology; this door walls
the m-UNIFORM version outright.
