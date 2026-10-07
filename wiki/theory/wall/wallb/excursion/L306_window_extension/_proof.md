---
name: theory/wall/wallb/excursion/L306_window_extension/_proof
desc: |
  Proof of L306: census completeness one budget level up (any
  window candidate at l <= 20 has E <= B_cert(l) <= B_cert(20) =
  42, by monotonicity), then VF2's dichotomy executed per length --
  branch (i) at l = 13, 14, branch (ii) at l = 15..20 by exact
  integer floor comparison -- composed with L297's l <= 12 cells
  through EX0's corollary; the direct-BFS second route closes by
  budget completeness.
tags: []
sources: []
created: 2026-07-24T00:52:00Z
updated: 2026-10-07T20:42:36Z
---

# theory/wall/wallb/excursion/L306_window_extension/_proof

***

All objects are those of
[[theory/wall/wallb/excursion/L297_excursion_ledger/_index|L297]]: U_c,
excursions, X_c(l), B_1^c(r), t(l) = 4^l/(2 3^l), the window W(l)
(length-l excursions with E <= B_cert(l)), and VF2's dichotomy --
for each l, either W(l) is empty (then X_+(l) > B_cert(l) >= 2l - 1,
so X_+(l) >= 2l) or every member's deep state is >= t(l) (then
m(l) >= t(l), which forces X_+(l) >= 2l by the port identity leg of
VF2).

**Census completeness.** B_cert is nondecreasing and B_cert(20) = 42
(machine-checked, with B_cert(13..20) = 26, 29, 31, 33, 35, 37, 39,
42 and B_cert(l) >= 2l - 1 throughout). A candidate member of any
W(l) with l <= 20 has E <= B_cert(l) <= 42, so the single backward
census of all excursions with length <= 20 and letter sum <= 42
(118,629 of them) enumerates every candidate of every window in
range. This is the frozen l <= 12 argument run one budget level up.

**Branch (i), l = 13, 14.** Both windows are empty; the census
minima are X_+(13) = 28 > 26 = B_cert(13) and X_+(14) = 30 > 29 =
B_cert(14). Emptiness alone already gives X_+(l) >= 2l.

**Branch (ii), l = 15..20.** The windows are nonempty with member
counts 2, 1, 3, 3, 3, 13 -- the dichotomy's second branch executed
live. For every member the exact integer comparison
deep * 2 * 3^l >= 4^l holds, i.e. every in-window deep state clears
t(l); since VF2's budget bound puts every excursion with deep
end < t(l) inside the window (such an excursion has E <= B_cert(l)),
none lies outside it, so m(l) >= t(l) follows, and VF2 yields
X_+(l) >= 2l.

**Composition.** X_+(l) >= 2l now holds for all l <= 20 (l <= 12 by
L297's frozen cells, 13..20 above). EX0's corollary
B_1^+(r) = min_{l <= r} [X_+(l) + 2(r - l)] then gives
B_1^+(r) >= 2r, and the pure ride realizes 2r: B_1^+(r) = 2r for all
r <= 20.

**Second route.** The direct backward BFS from 1 with loop edges and
letter budget 40 is complete for every walk of depth r <= 20 and
letter sum E <= 39: any undercut of the diagonal would have
E <= 2r - 1 <= 39 <= 40, hence would be enumerated. The BFS returns
min E = 2r exactly at every r <= 20 -- no undercut exists -- and the
same code at c = -1 returns min E = r, the all-ones ride of the L284
baseline realized at the anchor. The two routes agree cell-by-cell,
and the (2r, r) pair is a sign read from a single implementation.

**The watch.** The live-window margins deep/t(l) compress from the
l <= 12 band (max 459/32 ~ 14.3) to a minimum of exactly
61599857751/34359738368 (~1.7928) at l = 18, with l = 20 close by at
986759985483/549755813888 (~1.7949). t(l) grows by 4/3 per step
while the observed deep ends do not keep pace at l = 18, 20 -- if the
compression continues, branch (ii)'s hypothesis must eventually fail.
It does: L314 (bare cite; the resolution) certifies l = 21 as the
last clearing cell and exhibits the floor failure from l = 22. None
of that weakens the finite cells proved here.
