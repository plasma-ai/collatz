---
name: theory/wall/wallb/d2_d3/L196_four_family_farkas
desc: |
  L196 (door-2 bar-FAIL, s1 with c < 1): for every rational c in
  (0, 1) there is NO growing-window certificate (R, delta > 0, n0)
  for k(x) = floor(c log2 x) in the MARF class over (m, U_PRIMARY).
  Four families (anchor, jump-x1, descent, jump-x) force four exact
  rows; a Farkas combination symbolic in c cancels B1 and B0 and
  yields alpha <= 0 and alpha > 0 — contradiction, uniform in n0.
  Proved; map: T, q = 3.
tags: []
sources: []
id: L196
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
  carried symbolically, L3 > 1 by the enclosure
  84/53 < L3 < 485/306. CLAIM (scoped to U_PRIMARY): for every
  rational c in (0, 1), no growing-window certificate exists for the
  schedule s1: k(x) = floor(c log2 x) in the MARF class over
  (m, U_PRIMARY), for any m in {0, 2, 4} and any n0. Four families
  force four exact rows (each response symbolically derived and
  machine-asserted on grids whose members reach 2^196-2^216,
  affineness certified along explicit floor-period subsequences of
  t, all non-{x, x+1} U_PRIMARY reads pinned constant, gamma
  differences 0 or constant per family): ANCHOR x_0 = 2^t - 1 (word
  1^k0, D_{x+1} = -k0) forces B1 > alpha(L3 - 1), with equality
  separately refuted (at equality Delta R = alpha * corr with corr
  in (0, 2cp/(3^o x_0)] exactly; members grow and corr -> 0);
  JUMP_X1 x_0 = 2(2^t - 1) (word 0 1^(k0-1), D_{x+1} = t - k0 + 1)
  forces c alpha(L3 - 1) + (1 - c) B1 <= 0; DESC x_0 = 2^t (word
  0^k0, cp = 0 exactly, Delta R = -k0(alpha + B0)) forces
  alpha + B0 > 0 (equality gives Delta R = 0 > -delta exactly);
  JUMP_X x_0 = 2z with 3z = 2^(t+1) wt - 1 (word 01 0^(k0-2),
  D_x = t - k0 + 1, all other reads pinned 0) forces
  -c alpha + (1 - c) B0 <= 0. FARKAS CLOSURE, exact over symbolic
  L3-pairs and symbolic in c: (1 - c)[ANCHOR] + 1[JUMP_X1] cancels
  B1 and yields alpha(L3 - 1) <= 0, so alpha <= 0 since L3 > 1;
  (1 - c)[DESC] + 1[JUMP_X] cancels B0 and yields alpha > 0 strict.
  Contradiction; the weights are positive throughout (0, 1); the
  kill is uniform in n0 because every family has members above every
  n0. Machine instances at c = 1/2 and 2/3; uniformity in c is
  carried by the displayed one-line algebra, not the finite grid.
  NOT claimed: nothing about c = 1 or c > 1, and nothing beyond
  U_PRIMARY — for U' = U_PRIMARY + {x+2} the committed j = 1 jump-x1
  family has D_{x+2} = -(t+1) growing with t and the four rows no
  longer contradict [map: T, q = 3]
status: proved
tier: 0
depends_on: [L195]
created: 2026-07-24T02:35:00Z
updated: 2026-10-07T22:47:23Z
---

# theory/wall/wallb/d2_d3/L196_four_family_farkas

[[theory/wall/wallb/d2_d3/_index|..]]

[[theory/wall/wallb/d2_d3/L196_four_family_farkas/_proof|_proof]]: Proof of L196: the four families and their forced rows, the
equality refutations, the Farkas closure symbolic in c over (0, 1),
uniformity in n0, the exact U_PRIMARY scope with the D_{x+2}
counter-instantiation, and the which-wall reading.

[[theory/wall/wallb/d2_d3/L196_four_family_farkas/evidence/_index|evidence/]]: Machine evidence for L196: vendored evaluator slice re-deriving the
four family responses on grids to 2^196-2^216, the anchor equality
refutation, descent cp = 0 exact, the Farkas closure over symbolic
L3-pairs at five rationals in (0, 1), and the D_{x+2}
counter-instantiation with j = 2 re-basing. Exact arithmetic;
quick = full, < 5 s.

***

**Significance.** The s1 schedule k(x) = floor(c log2 x) with c < 1
was door 2's "grow the window slower than the scale" candidate
against the fixed-K no-decrease kill L167. This row is the bar
verdict: the candidate class fails, and fails for the kill's own
reason. The depth budget (L199) explains which wall was hit — at
rate c < 1 a start of n bits keeps ~n(1 - c) pinnable bits beyond
its window, so L167's jump recession directions remain
class-realizable at schedule scale, and the fixed-K kill cone closes
in direction form: the same four-family geometry, degraded to
directions, is still sufficient. A certificate over (m, U_PRIMARY)
would have to satisfy four simultaneously forced inequalities whose
positive combination is contradictory, symbolically in c across all
of (0, 1).

**Conventions.** Window data and reads as on
[[theory/wall/wallb/d2_d3/L195_instrument_crosscheck/_index|L195]] (the
instrument computing every machine leg here). k0 denotes the
scheduled window k(x_0) of the family member; families are indexed
by t (with w where stated), and "response" means the exact increment
vector (o, D, h0, h1) of the scheduled window, derived symbolically
in t and asserted by machine on the committed grids.

**Scope.** The claim is scoped to U = U_PRIMARY exactly; that scope
is load-bearing, not cautious. The four responses pin every
non-{x, x+1} read constant along the families — a fact about
U_PRIMARY's five reads, not about arbitrary finite U. The
counter-instantiation is committed surface: over
U' = U_PRIMARY + {x+2}, every member of the j = 1 jump-x1 family has
x_0 + 2 = 2^(t+1)(2w + 1), so D_{x+2} = -(t+1) grows with t
(machine-checked values -163, -167, -171, -175 at t = 162..174), and
the first Farkas combination yields only
alpha(L3 - 1) <= beta_{x+2}, satisfiable with beta_{x+2} free
positive — the family-tuned-observable failure mode whose correction
L167's standing records (window-length-tuned forms
u = c(x + 2^K)). Whether the
unrestricted-U form is recoverable is the open face of this claim
(see the door below): re-basing the jump-x1 family at j = 2 restores
a constant D_{x+2} = -1 read (machine-checked at c = 1/2 on four
members, t = 162..174), and the door's conjecture is that every
j >= 2 does so and any finite U excludes only finitely many j, but no
proof is filed. Nothing is claimed
about c = 1 (the horizon schedule, whose fate is the L558/L559
story with L247 — L301, the original horizon row, is refuted) or
c > 1 (L200's vacuity).

**Area frame.** [[theory/wall/_index|The wall chapter's kill-first grading with
its scope carried honestly: the growing-window candidate class dies by
the kill's own four-family geometry, symbolically across the whole
parameter range — the U_PRIMARY scope is load-bearing rather than
cautious, the counter-instantiation is committed surface, and the
unrestricted form stays an open door]].

**Standing.** Proved as stated (see [_proof.md](_proof.md)); the
evidence re-derives all four responses on grids reaching 2^196-2^216,
asserts the anchor equality-refutation bound decreasing, the descent
remainder cp = 0 exact, and the Farkas closure over symbolic L3-pairs
at five rationals spanning (0, 1), plus the D_{x+2}
counter-instantiation and its j = 2 re-basing (< 5 s, quick and full
identical). The U_PRIMARY scoping of the statement is itself a recorded
correction: an earlier form quantified over any
(m, U >= {x, x+1}), broader than the committed argument, and the
scoped form is what an independent fresh-context adversarial
verification confirmed — all four responses re-derived by hand, the
equality refutations re-derived, the symbolic-in-c closure re-derived
exactly (the batch verification report of record, shared with
L195/L197/L199). Tier 0 as
filed: promotion waits on the L195 dependency leg recorded below.
On 2026-10-07 the grid range on this page was corrected to
2^196-2^216 (the largest members at c = 1/2 and c = 2/3 have 197 to
217 bits), the proof's closure rationals to the five the evidence
checks, and the L167 erratum locator to L167's standing. On
2026-10-07 the statement's grid range was corrected from
2^196-2^207 to 2^196-2^216 (`evidence/main.py`, the family loops at
c = 1/2 and c = 2/3), and the proof's JUMP_X net log2-size change
from -(k0 - 2) + L3 - 1 to -(k0 - 1) + L3 - 1 = L3 - k0 (the window
has k0 - 1 halvings; row (4) is unchanged). On 2026-10-07 the
re-basing fence on this page and in the proof was narrowed from
"j >= 2" to the j = 2 instance `evidence/main.py` checks (c = 1/2,
t = 162..174).

## Roadmap

- [x] Proved: for every rational c in (0, 1), no growing-window
  certificate for s1 over (m, U_PRIMARY) — four exact family rows,
  Farkas closure symbolic in c, uniform in n0; the U_PRIMARY scope is
  load-bearing, with the D_{x+2} counter-instantiation committed.
- [x] Evidence green: all four responses re-derived on grids to
  2^196-2^216, the closure at five rationals spanning (0, 1), the
  j = 2 re-basing probe; quick = full, < 5 s.
- [x] Survived the batch independent fresh-context adversarial
  verification (responses and closure re-derived by hand); tier 0 as
  filed — authored here.
- [ ]
  [[research/wall/wallb/d2_d3/four_family_farkas_l196/doors/unrestricted_u_rebasing/_index|unrestricted_u_rebasing]]
  — extend the kill to arbitrary finite templates U by re-basing the jump
  families (machine-probed, unproved).
- [ ] Regrade against the batch report of record once the L195
  dependency leg regrades; tier stands 0 as filed until then.

**Next:**

1. Prove the re-basing lemma the door names: j >= 2 restores a
   constant D_{x+2} read and any finite U spoils only finitely many
   j — the route from the scoped kill to the unrestricted-U form.

## Verification record (grade of record)

The independent verification pass on this row returned
**refutation-failed on the mathematical statement**: the
arbitrary-rational realization and the Farkas closure survived the
pass's strongest attacks. Promotion is blocked ONLY by the L195
dependency leg (this row's data provenance consumes L195's compared
window data; L195's own grade was refuted-as-stated against its
pinned pre-repair statement, with the repair in place on that
page). Tier stays 0 until the dependency leg regrades.

## Research

Approaches and exploratory work concerning L196 are collected in
[[research/wall/wallb/d2_d3/four_family_farkas_l196/_index|its research collection]].
