---
name: wall/wallb/d2_d3/L200_beyond_horizon
desc: |
  L200 (beyond-horizon c > 1, parked): at c = 2 the window
  k0 = floor(2 log2 x) exceeds every start's pinnable bit budget —
  no residue class mod 2^B pins even the parity word of its own
  window once k0 > B (via L199's bijection). Both directions go
  vacuous: no class family can be built against the schedule, and no
  symbolic response exists for it. Parked as vacuous-not-live, not
  killed; schedules with k(x) - log2 x -> +infinity inherit the
  verdict on the excess steps. Map: T, q = 3.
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
  agree for the 30 pinned steps PLUS ONE COINCIDENTAL STEP and first
  diverge at word position 31 (0-indexed) — the theory needs only
  divergence at SOME position >= B = 30; the pinned count 30 is the
  guaranteed budget, not the measured shared prefix. CONSEQUENCES,
  both directions: (i) no L7-style class family (one residue class
  per scale, kill-direction responses forced by the class) can be
  built AGAINST the schedule; (ii) no symbolic-in-(t, w) response
  exists FOR it — the bar's response computation is VACUOUS at
  c = 2, and the candidate's own delta-validity claims are beyond
  residue-class verification. VERDICT: parked as VACUOUS-NOT-LIVE,
  not killed — the honest live schedule at the door was the horizon
  c = 1 (the L301/L247 story). INHERITANCE: any registration of
  intermediate growth (e.g. k(x) = floor(log2 x) + h(x) with h
  unbounded, sub-linear in log2 x) must locate itself against the
  same budget law; any schedule with k(x) - log2 x -> +infinity
  inherits the c = 2 verdict on the excess steps. NOT claimed: no
  kill at c > 1 (nothing is refuted; verification access is what
  fails), and nothing about c <= 1 [map: T, q = 3]
status: proved
tier: 0
depends_on: [L199, L195]
created: 2026-07-24T03:30:00Z
updated: 2026-07-24T03:20:42Z
---

# wall/wallb/d2_d3/L200_beyond_horizon

[[wall/wallb/d2_d3/_index|..]]

[[wall/wallb/d2_d3/L200_beyond_horizon/_proof|_proof]]: Proof of L200: word
pinning stops exactly at the class's bit budget (two-lifts argument from the
L199 bijection), the c = 2 window exceeds every start's budget, the committed
three-member exhibit, the two-directional vacuity consequence, and the
excess-growth inheritance clause.

[[wall/wallb/d2_d3/L200_beyond_horizon/doors/_index|doors/]]: Doors of L200: the
intermediate-growth band (dormant) — schedules k(x) = floor(log2 x) + h(x), h
unbounded sub-linear, whose entry duty against the budget law the inheritance
clause fixes.

[[wall/wallb/d2_d3/L200_beyond_horizon/evidence/_index|evidence/]]: Machine
evidence for L200: exhaustive word pinning at B = 8 (pins stop exactly at the
class bit budget), a fresh bijection instance at (k, d) = (8, 5), the c = 2
window exceeding the full bit budget to n = 64, the committed three-member
exhibit with first divergence at position 31 exactly, and a seeded random-class
probe mod 2^40. Exact arithmetic; quick = full, < 1 s.

***

**Significance.** The door's far boundary. Door 2's schedules grow
the window with the start; L199 prices what a residue class can
force about its own window; this row is the regime where the price
cannot be paid at all. At c = 2 the window is roughly twice the
start's bit length, so the class-family machinery — the bar's own
verification instrument, and equally L167's kill-family machinery —
loses contact with the schedule in both directions at once. The
verdict is deliberately not a kill: nothing is refuted at c > 1;
what fails is verification access, and the honest statement is
vacuity. The door's live fight was therefore at the horizon c = 1
(the L301/L247 story), with this row standing as the fence that
keeps over-fast growth from masquerading as an escape.

**Conventions.** Window data and reads as on
[[wall/wallb/d2_d3/L195_instrument_crosscheck/_index|L195]]; parity
words and the window bijection as on
[[wall/wallb/d2_d3/L199_depth_budget_law/_index|L199]]. Word
positions are 0-indexed. In the exhibit, the recorded pinned count
(30) is the class's GUARANTEED budget B; the measured shared prefix
may exceed it by coincidence — here it does, by exactly one step —
and only divergence at some position >= B carries content.

**Scope.** Parked, not killed, and the distinction is load-bearing:
a kill would assert no certificate exists, and no such assertion is
made — at c = 2 the response computation that would test one is
itself vacuous, so the row asserts unverifiability, in both the
attack and defense directions. The inheritance clause is the row's
forward duty: intermediate-growth schedules
(k(x) = floor(log2 x) + h(x), h unbounded sub-linear) must locate
themselves against the budget law before claiming the horizon's
scoped standing, and k(x) - log2 x -> +infinity inherits this row's
vacuity on the excess steps (see the door below).

**Area frame.** [[wall/_index|The wall chapter's grade vocabulary at its
most careful: parked as vacuous-not-live, deliberately not a kill — what
fails at over-fast growth is verification access in both directions,
never a refutation — with the inheritance clause standing as the fence
that keeps excess growth from masquerading as escape]].

**Standing.** Proved as stated (see [_proof.md](_proof.md)); the
evidence checks word pinning exhaustively at B = 8 (pinning stops
exactly at the class's bit budget), a fresh bijection instance at
(k, d) = (8, 5), the c = 2 window exceeding the full bit budget at
sampled scales to n = 64, the committed three-member exhibit with
first divergence at position 31 exactly, and a seeded random-class
probe mod 2^40 (quick = full, < 1 s). The exhibit's divergence
position is a recorded correction: an earlier prose form
said "diverge at step 30" where the committed artifact's own field
read 31 — the record defect, not the mathematics; the theory needs
only divergence at some position >= 30 and was untouched. The row
was adversarially verified by its independent fresh-context
report of record: the theory
re-derived from the bijection lemma, the lemma re-verified
exhaustively at the fresh pair (8, 5), the exhibit independently
recomputed with fresh word code, a fresh random-class probe run, and
the excess-growth transfer checked sound; the one confirmed finding
was the record defect above, repaired in-tree. Tier 0 as filed:
authored here; verification ceremonies belong to the area manager.

## Roadmap

- [x] Proved: at c = 2 the scheduled window exceeds every start's
  pinnable bit budget, so both directions go vacuous — no class family
  against the schedule, no symbolic response for it; parked
  VACUOUS-NOT-LIVE, deliberately not a kill, with the excess-growth
  inheritance clause as the row's forward duty.
- [x] Evidence green: exhaustive word pinning at B = 8, the committed
  three-member exhibit diverging at position 31 exactly, the c = 2
  budget sweep to n = 64; quick = full, < 1 s.
- [x] Survived its independent fresh-context adversarial verification
  (theory re-derived, exhibit recomputed; the one confirmed finding a
  record defect, repaired); tier 0 as filed — authored here.
- [ ]
  [[wall/wallb/d2_d3/L200_beyond_horizon/doors/intermediate_growth/_index|intermediate_growth]]
  (dormant) — the band k(x) = floor(log2 x) + h(x) with h unbounded sub-linear;
  no registration exists, and the inheritance clause fixes the entry duty any
  future one must discharge first.
- [ ] Area-manager verification ceremony against the report of record;
  tier stands 0 as filed until then.

**Next:**

1. None funded from this row: the dormant door waits on an external
   registration, whose first duty — locating itself against the budget
   law — is already fixed here.
