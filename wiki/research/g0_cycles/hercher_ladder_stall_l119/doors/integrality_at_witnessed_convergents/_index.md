---
name: research/g0_cycles/hercher_ladder_stall_l119/doors/integrality_at_witnessed_convergents
desc: |
  Door (open): the surviving amplifier route past the stall. For
  each m, exclude the witness pairs (K, K+L) = (q_n, p_n) at the
  odd-index convergents of delta inside (entry(m), ceiling(m)) by
  integrality/counting input -- the exact cycle equation x Delta = S
  with Delta = 2^{K+L} - 3^K, cell emptiness at terminal integrality,
  or count bounds at the specific pair -- never by margin size. Sign
  duty: the input must consume Delta > 0; a sign-blind input
  transports to the 3n-1 twin and excludes realized cycles.
tags: []
sources: []
status: open
created: 2026-07-23T17:40:00Z
updated: 2026-10-07T22:28:52Z
---

# research/g0_cycles/hercher_ladder_stall_l119/doors/integrality_at_witnessed_convergents

[[research/g0_cycles/hercher_ladder_stall_l119/doors/_index|..]]

***

**Status: open.**

**The ask.** With the ladder stalled (parent claim), floor growth shown to be
brute force (parent part E), and every uniform margin bound walled
([[research/g0_cycles/hercher_ladder_stall_l119/doors/margin_route_uniformity/_index|margin_route_uniformity]]),
exactly one input shape survives along the published route: for each m, exclude
the witness pairs themselves. Concretely -- for every odd-index convergent
p_n/q_n of delta = log_2 3 with entry(m) < q_n <= ceiling(m): no m-cycle has (K,
K+L) = (q_n, p_n). The exclusion must come from input that distinguishes
cycle-realizable pairs from convergent pairs at the INTEGRALITY or counting
level -- the exact cycle equation x Delta = S of L2, with Delta = 2^{K+L} - 3^K
dividing the cycle's power sum S, cell emptiness at terminal exact integrality,
or count bounds at the specific pair (p_n, q_n) -- not at the |Lambda| level,
which the walled door kills.

**Sign duty (standing constraint).** Any candidate input must state
where it consumes Delta > 0, i.e. 2^{K+L} > 3^K: positivity of the
cycle elements forces the admissible ratio window onto the upper
side of delta (in the chain/matrix form of the cycle equation, the
inverse matrix is entrywise positive and the right side positive,
so the determinant sign is forced). A sign-blind input transports
to the 3n-1 twin, whose mirror window sits on the LOWER side of
delta and whose mirror pairs at even-index convergents CONTAIN
realized cycles (the twin's 1-cycle and 5-7-10 cycle close exactly
at the even-index convergents 1/1 and 3/2, and its 17-cycle at the
lower-side semiconvergent 11/7; the same window machinery run on the
twin finds them: the m = 1 ladder stalls exactly on the 5-cycle's cell
and m = 2 stalls with 11/7 inside the stall window) -- it would
"exclude" actual cycles and is therefore false. Emptiness may enter
only through terminal exact integrality, never through analytic
margin alone. The degeneracy side door is closed: every solution of
the cycle equation is nondegenerate (no proper subsum of its
signed power terms vanishes -- L184, the cycle-subsum
nondegeneracy), and that nondegeneracy is itself supplied by the
equation's single-positive-term sign structure, so the sign duty
reappears at the degeneracy level rather than being evaded there.

**Scale of the ask.** Witness sets grow ~linearly in m (10 at m = 92 to ~93 at
m = 500) with q_n up to ceiling scale (already ~4.1e102 at m = 500). A
uniform-in-m input must handle all of them; a per-m input at small m is already
valuable (the m = 92 witness set has 10 members and no certified non-witness
below the ceiling), and the kernel-formalization door
([[research/g0_cycles/hercher_ladder_stall_l119/doors/conditional_ladder_formalization/_index|conditional_ladder_formalization]])
is the natural vehicle for minting any such exclusion durably.
