---
name: theory/wall/wallb/d2_d3/L200_beyond_horizon
desc: |
  L200 (beyond-horizon c > 1, parked): at c = 2 the window
  k0 = floor(2 log2 x) exceeds every guaranteed-population residue
  class's pinnable bit budget. Such classes cannot force their own
  scheduled word or response; sporadic singleton classes and
  symbolic responses along sporadic families are not excluded.
  Schedules with k(x) - log2 x -> +infinity inherit only the
  excess-step budget law. Proved; map: T, q = 3.
tags: []
sources: []
id: L200
statement: |
  q = 3 throughout; T is the 2-branch shortcut map T(n) = (3n+1)/2
  for odd n, n/2 for even n (the shared tools package fixes the map
  definitions). SETTING as on L195 (door 2 of the wallb build): MARF
  potential over template (m, U_PRIMARY); a growing-window
  certificate for a schedule k(.) is (R, delta > 0, n0) with
  R(T^{k(x)}(x)) - R(x) <= -delta for every x >= n0. CLAIM: for
  c > 1 (concretely c = 2, k0(x) = floor(2 log2 x)) the scheduled
  window exceeds every start's pinnable bit budget — no residue
  class mod 2^B pins even the parity WORD of its own window once
  k0 > B. Via the L199 bijection: a class mod 2^B determines exactly
  the first B letters, and the two lifts of the class mod 2^(B+1)
  have distinct length-(B+1) words agreeing on the first B.
  Committed exhibit: the three members r + i 2^30, i in {1, 3, 5},
  of one class mod 2^30 (r = 2^30 + 12345; windows k0 in [62, 65])
  agree for the 30 pinned steps plus one step forced by their common
  class mod 2^31 (r + i 2^30 = 12345 + (1 + i) 2^30, 1 + i even) and
  first diverge at word position 31 (0-indexed) — the theory needs
  only divergence at SOME position >= B = 30; the pinned count 30 is
  the guaranteed budget, not the measured shared prefix. CONSEQUENCE:
  no class family of the kind consumed by L167's recession reduction
  (P7 of its proof) — one with guaranteed population at its scale
  (at scale s, a class mod 2^B with B <= s, so every dyadic scale
  interval contains members) and with kill-direction responses
  forced by the class — can be built against the c = 2 schedule,
  because k0 > B prevents the class from pinning its scheduled word.
  Equivalently, the bar's response computation through guaranteed-
  population residue classes is VACUOUS at c = 2. Sporadic classes
  with at most one member per scale are not excluded, and no claim is
  made against symbolic responses along sporadic families. VERDICT:
  parked as VACUOUS-FOR-GUARANTEED-POPULATION-CLASS-VERIFICATION, not
  killed — the honest live schedule at the door was the horizon
  c = 1 (the L247/L558/L559 story; L301, the original horizon row,
  is refuted). INHERITANCE: any registration of
  intermediate growth (e.g. k(x) = floor(log2 x) + h(x) with h
  unbounded, sub-linear in log2 x) must locate itself against the
  same budget law; any schedule with k(x) - log2 x -> +infinity
  outruns every fixed class's pinned budget on its excess steps.
  NOT claimed: no kill at c > 1; no failure of verification methods
  using sporadic families or information beyond guaranteed-
  population residue classes; no nonexistence of symbolic responses
  along sporadic families; and nothing about c <= 1 [map: T, q = 3]
status: proved
tier: 0
depends_on: [L199, L195]
created: 2026-07-24T03:30:00Z
updated: 2026-10-07T20:09:41Z
---

# theory/wall/wallb/d2_d3/L200_beyond_horizon

[[theory/wall/wallb/d2_d3/_index|..]]

[[theory/wall/wallb/d2_d3/L200_beyond_horizon/_proof|_proof]]: Proof of L200: word pinning stops exactly at the class's bit
budget (two-lifts argument from the L199 bijection), the c = 2
window exceeds every start's budget, the committed three-member
exhibit, the scoped guaranteed-population consequence, and the
excess-step budget inheritance clause.

[[theory/wall/wallb/d2_d3/L200_beyond_horizon/evidence/_index|evidence/]]: Machine evidence for L200: exhaustive word pinning at B = 8 (pins
stop exactly at the class bit budget), a fresh bijection instance
at (k, d) = (8, 5), the c = 2 window exceeding the full bit budget
to n = 64, the committed three-member exhibit with first
divergence at position 31 exactly, and a seeded random-class probe
mod 2^40. Exact arithmetic; quick = full, < 1 s.

***

**Significance.** The door's far boundary. Door 2's schedules grow
the window with the start; L199 prices what a residue class can force
about its own window; this row identifies the regime where a class
whose population is guaranteed at each scale cannot pay that price.
At c = 2 the window is roughly twice the start's bit length, so the
bar's guaranteed-population class-family machinery loses contact
with the schedule. The verdict is deliberately not a kill: nothing
is refuted at c > 1, and neither sporadic singleton classes nor
symbolic responses along sporadic families are excluded. The door's
live fight was at the horizon c = 1 (the L247/L558/L559 story; L301,
the original horizon row, is refuted), with this row recording the
exact excess-step budget fence.

**Conventions.** Window data and reads as on
[[theory/wall/wallb/d2_d3/L195_instrument_crosscheck/_index|L195]]; parity
words and the window bijection as on
[[theory/wall/wallb/d2_d3/L199_depth_budget_law/_index|L199]]. Word
positions are 0-indexed. In the exhibit, the recorded pinned count
(30) is the class's GUARANTEED budget B; the measured shared prefix
may exceed it — here it does, by exactly one step, because the three
members r + i 2^30 = 12345 + (1 + i) 2^30 (1 + i even) also share one
class mod 2^31, so their agreement at position 30 is forced, not
coincidental — and only divergence at some position >= B carries
content.

**Scope.** Parked, not killed, and the inventory qualifier is
load-bearing. The row asserts failure only for class families with
guaranteed population at their scale (class modulus 2^B with B no
larger than the scale), because their word budget is too short.
Classes with at most one member per scale are sporadic rather than
guaranteed-population; this row neither excludes them nor makes any
claim about symbolic responses supported by them. The inheritance
clause transfers only the budget law: intermediate-growth schedules
must locate their excess steps against it before claiming the
horizon's scoped standing.

**Area frame.** [[theory/wall/_index|The wall chapter's grade vocabulary at its
most careful: parked as vacuous only for guaranteed-population class
verification, deliberately not a kill — excess steps outrun the class's
pinned budget, while sporadic-family access remains outside this row]].

**Standing.** Proved as stated (see [_proof.md](_proof.md)); the
evidence checks word pinning exhaustively at B = 8, a fresh bijection
instance at (k, d) = (8, 5), the c = 2 window exceeding the full bit
budget at sampled scales to n = 64, the committed three-member
exhibit with first divergence at position 31 exactly, and a seeded
random-class probe mod 2^40 (quick = full, < 1 s). These computations
support the budget law and exhibit; the scoped consequence follows
from the guaranteed-population bound B <= s, not from a finite
nonexistence search. Tier 0 as filed: authored here; independent
verification of the narrowed whole statement is pending. On
2026-10-07 the statement's horizon gloss was corrected to name L301
as refuted with L247/L558/L559 as the live horizon rows. On
2026-10-07 the statement's exhibit gloss was corrected from "plus one
coincidental step" to "plus one step forced by their common class mod
2^31": r + i 2^30 = 12345 + (1 + i) 2^30 with 1 + i even, so the L199
bijection at (31, 0) pins position 30 (proof, "The committed
exhibit").
The statement text was reworded to remove predecessor
identifiers and stale standing glosses; its mathematical content is
unchanged (see the verification record below).

## Roadmap

- [x] Proved: at c = 2 the scheduled window exceeds every
  guaranteed-population class's pinnable bit budget, so the bar's
  response computation through such classes is vacuous.
- [x] Evidence green: exhaustive word pinning at B = 8, the committed
  three-member exhibit diverging at position 31 exactly, and the
  c = 2 budget sweep to n = 64; quick = full, < 1 s.
- [x] Scope fenced: sporadic singleton classes and symbolic responses
  along sporadic families are not excluded; the inheritance clause
  transfers only the excess-step budget law.
- [ ]
  [[research/wall/wallb/d2_d3/beyond_horizon_l200/doors/intermediate_growth/_index|intermediate_growth]]
  (dormant) — the band k(x) = floor(log2 x) + h(x), h unbounded sub-linear;
  no registration exists, and the budget law fixes the entry duty.
- [ ] Fresh-context verification of the narrowed whole statement;
  tier stands 0 as filed until then.

**Next:**

1. Await an intermediate-growth registration; its first duty is to
   locate its excess steps against the budget law.
2. Re-run a fresh-context whole-statement verification against the
   narrowed scope and have the result graded.

## Verification record (grade of record)

The independent verification pass on this row returned
**refuted-as-stated against its pinned statement**: the exact
bit-budget premise and the committed exhibit SURVIVE; the pinned
version's two vacuity consequences omitted the sporadic singleton
inventory. The repair the verdict orders is implemented by the
statement as repaired (the repair pass on the wall pages,
prior to the grade): sporadic singleton classes and symbolic responses along
sporadic families are excluded from neither vacuity consequence,
in-statement. Status stays proved, tier stays 0; the row is ready for
regrade against the current statement. After that pass the statement
was reworded once more, to remove a bare predecessor claim identifier
(the consequence clause names the class-family kind by L167's
recession reduction, P7 of its proof); the text before that rewording,
as this path stood on 2026-09-17, is not retained, and the reworded
statement is mathematically identical to it --
no hypothesis, conclusion, quantifier, convention or constant changed.

## Research

Approaches and exploratory work concerning L200 are collected in
[[research/wall/wallb/d2_d3/beyond_horizon_l200/_index|its research collection]].
