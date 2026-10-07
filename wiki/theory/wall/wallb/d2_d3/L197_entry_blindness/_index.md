---
name: theory/wall/wallb/d2_d3/L197_entry_blindness
desc: |
  L197 (door-2 bar-FAIL, s2/s2a): the self-referential schedules die
  of entry-blindness. s2 (k(x) = c nu2(x+1)) is degenerate — every
  even x gets window 0 and Delta R = 0 > -delta. The repair s2a
  (k(x) = a + c nu2(x+1)) fails at all nine mechanized (a, c) cells:
  every jump family enters at potential 0, so the window is FIXED = a
  exactly where growth had to pay, and the fixed-window kill fires at
  every scale. Proved; map: T, q = 3.
tags: []
sources: []
id: L197
statement: |
  q = 3 throughout; T is the 2-branch shortcut map T(n) = (3n+1)/2
  for odd n, n/2 for even n (the shared tools package fixes the map
  definitions). SETTING as on L195 (door 2 of the wallb build): MARF
  potential R(x) = alpha log2 x + sum_{u in U} beta_u nu2(u(x)) +
  gamma_{x mod 2^m} over template (m, U) with
  U = U_PRIMARY = {x, x+1, x-1, x+3, 3x+1}, m in {0, 2, 4},
  B1 := beta_{x+1}, B0 := beta_x; a growing-window certificate for a
  schedule k(.) is (R, delta > 0, n0) with
  R(T^{k(x)}(x)) - R(x) <= -delta for every x >= n0; L3 := log2 3
  carried symbolically, L3 > 1 by the enclosure 84/53 < L3 < 485/306.
  CLAIM, part 1 (s2 as named, k(x) = c nu2(x+1)): DEGENERATE — every
  even x has nu2(x+1) = 0, so k(x) = 0 and Delta R = 0 > -delta; no
  certificate exists for any c (exhibited on even members to 2^181).
  CLAIM, part 2 (the repair s2a, k(x) = a + c nu2(x+1)): no
  growing-window certificate exists at any of the nine mechanized
  cells (a, c) in {2, 3, 6} x {1/2, 1, 2} (c = 1/2 floored).
  Mechanism ENTRY-BLINDNESS: the schedule reads the START's
  potential only, and every jump family enters at potential 0, so
  the self-referential window is FIXED = a exactly where growth had
  to pay — the fixed-window jump kill fires verbatim at window a at
  every scale (the jump direction is L167's). The legs, each
  response symbolically derived and machine-asserted (word, full
  U_PRIMARY D vector, exact endpoint data; the jump legs reach
  2^180/2^190, the anchor leg 2^206, the chain2 legs 2^104-2^166 —
  the kill's arithmetic is exact at every committed member
  regardless of size): leg B (jump-x1, entry nu2 = 0, window fixed
  = a, D_{x+1} = t - (a-j)) forces B1 <= 0; leg C (descent, window
  fixed = a, cp = 0 exactly, Delta R = -a(alpha + B0)) forces
  alpha + B0 > 0; leg D (jump-x, j >= 1, window fixed = a,
  D_x = t - a + 1) forces B0 <= 0, hence with C: alpha > 0; leg A
  (c < 1: the anchor stays in-climb, window a + ct <= t - 4, slope
  per window step alpha(L3-1) - B1 <= 0, with B1 <= 0: alpha <= 0)
  — contradiction; leg A' (c >= 1: no window stays inside a climb
  the schedule can measure, a + cs > s; the chain2 family — start
  at depth exactly s, ride the full climb, one pinned halving, then
  r = a + cs - s - 1 steps into a pinned second climb of depth
  r + 2, realizable at every s because the schedule reads depth,
  not size — has exact row c alpha(L3-1) - B1 <= 0, with B1 <= 0:
  alpha <= 0) — contradiction. NOT claimed: a = 1 is not mechanized
  (at window 1 the jump-x direction couples to e_{3x+1}; the same
  five-family compound pattern that closes L167's K = 1 case closes
  it — prose note only); nothing about adaptive/lookahead schedules
  beyond routing them to L167's adaptive-window wall (Proposition
  2, bounded adaptive windows) [map: T, q = 3]
status: proved
tier: 0
depends_on: [L195]
created: 2026-07-24T03:05:00Z
updated: 2026-10-07T22:43:23Z
---

# theory/wall/wallb/d2_d3/L197_entry_blindness

[[theory/wall/wallb/d2_d3/_index|..]]

[[theory/wall/wallb/d2_d3/L197_entry_blindness/_proof|_proof]]: Proof of L197: the s2 degeneracy, the entry-blindness mechanism,
the five legs of the s2a kill at each mechanized (a, c), the two
contradictions (c < 1 via the in-climb anchor, c >= 1 via the
chain2 overshoot family), the a = 1 note, and the which-wall
reading.

[[theory/wall/wallb/d2_d3/L197_entry_blindness/evidence/_index|evidence/]]: Machine evidence for L197: vendored evaluator slice mechanizing the
s2 degeneracy on even members to 2^181 and the s2a entry-blindness
kill at all nine (a, c) cells — legs B/C/D at fixed window a, leg A
in-climb anchors to 2^206, leg A' chain2 overshoot families —
responses asserted against derived closed forms. Exact arithmetic;
quick = full, < 5 s.

***

**Significance.** The s2 schedule was door 2's "grow the window where
the orbit is about to climb" candidate against the fixed-window
no-decrease kill L167: read the start's potential nu2(x+1) and open a
window proportional to it. This row is the bar verdict for both the
named schedule and its honest repair, and the post-mortem names the
mechanism: the schedule is blind at exactly the entries where a
certificate has to pay. A potential-reading schedule opens a LARGE
window only on starts that are already deep in a climb; every one of
the kill's jump families ENTERS the climb, at potential 0, so on
those families the "growing" window is the constant a — and a fixed
window is precisely the regime the kill owns. The window grew, but
never where growth had to pay.

**Conventions.** Window data and reads as on
[[theory/wall/wallb/d2_d3/L195_instrument_crosscheck/_index|L195]] (the
instrument computing every machine leg here). k0 denotes the
scheduled window k(x_0) of the family member; families are indexed by
t (jump and descent legs) or by the start depth s (chain2), and
"response" means the exact increment vector (o, D, h0, h1) of the
scheduled window, derived symbolically and asserted by machine on the
committed grids. Rate c = 1/2 is floored: k(x) = a +
floor(nu2(x+1)/2).

**Scope.** The mechanized claim is the nine-cell grid
(a, c) in {2, 3, 6} x {1/2, 1, 2} exactly. a = 1 is excluded: at
window 1 the jump-x leg realizes the coupled direction
e_x - e_{3x+1} rather than +e_x, the situation of L167's K = 1
remark, and the same five-family compound pattern closes it — that
closure is recorded as prose, not as a committed certificate (the
door below). Nothing is claimed about schedules that read the
window's own data (path potential ahead); those are adaptive/
lookahead shapes, walled for fixed atoms at L167 (its prose-level
Proposition 2, adaptive window length, for windows k(x) <= K_max),
and any such registration must confront that proposition first —
that routing is this page's product, not a new theorem.

**Area frame.** [[theory/wall/_index|The wall chapter's post-mortem discipline:
the bar verdict arrives with its mechanism named — the self-referential
schedule is blind at exactly the entries where a certificate must pay —
so the natural repair genre is routed to the standing adaptive-window
wall instead of being re-registered as new]].

**Standing.** Proved as stated (see [_proof.md](_proof.md)); the
evidence mechanizes all nine (a, c) cells — legs B/C/D at fixed
window a per cell, leg A on the c = 1/2 cells, leg A' (chain2) on
the c in {1, 2} cells, entry potentials asserted where the mechanism
lives (39 checks, quick = full, < 5 s). Two corrections are
folded into the statement rather than repeated: the
coverage sentence (an earlier form used the 3 x 3 product notation
over an artifact that committed only four cells, (a, c) in
{(2, 1/2), (3, 1), (2, 2), (6, 1)}; the fresh-context adversarial
verification independently verified the kill at all nine cells, and
the evidence here commits the full grid, strictly wider than the
four-cell history), and the grid-size sentence (an earlier "members
beyond 2^180" was false for the chain2 grids, whose committed
members are smaller — the statement carries the measured
per-leg sizes; the kill's arithmetic is exact at every member
regardless of size). The verification of record is the same
batch fresh-context verification report as L195/L196, which
re-derived the five legs by hand and re-verified the chain2 family
member-by-member. Tier 0 as filed: authored here. On 2026-10-07 the
statement's routing gloss was corrected from "L167's alias wall" to
L167's adaptive-window wall (Proposition 2): L167's card and proof
carry no alias theorem (L167's proof section "Proposition 2
(adaptive window length)").

## Roadmap

- [x] Proved: s2 degenerate (window 0, Delta R = 0 on every even x);
  the repair s2a killed at all nine mechanized (a, c) cells by
  entry-blindness — every jump family enters at potential 0, so the
  window is fixed = a exactly where growth had to pay.
- [x] Evidence green: 39 checks across the full nine-cell grid, entry
  potentials asserted where the mechanism lives; quick = full, < 5 s.
- [x] Adaptive/lookahead repairs routed to L167's adaptive-window wall
  (Proposition 2)
  ([[research/wall/wallb/d2_d3/entry_blindness_l197/doors/adaptive_lookahead/_index|adaptive_lookahead]],
  walled): any registration must confront that proposition first.
- [x] Survived the batch independent fresh-context adversarial
  verification (five legs re-derived by hand, chain2
  member-by-member); tier 0 as filed — authored here.
- [ ] [[research/wall/wallb/d2_d3/entry_blindness_l197/doors/a1_window/_index|a1_window]]
  — mechanize the a = 1 cell: the K = 1 compound pattern closes it in
  prose, but no committed certificate exists.
- [ ] Regrade against the batch report of record; tier stands 0 as
  filed until then.

**Next:**

1. Commit the a = 1 certificate — instantiate the five-family compound
   pattern at window 1, where the jump-x direction couples to
   e_{3x+1}.

## Research

Approaches and exploratory work concerning L197 are collected in
[[research/wall/wallb/d2_d3/entry_blindness_l197/_index|its research collection]].
