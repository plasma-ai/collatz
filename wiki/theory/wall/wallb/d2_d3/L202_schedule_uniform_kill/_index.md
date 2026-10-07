---
name: theory/wall/wallb/d2_d3/L202_schedule_uniform_kill
desc: |
  L202 (D3-UK, the schedule-uniform kill): for every MARF template
  (K, m, U) with K >= 2 and U containing {x, x+1}, every n0, and
  EVERY pointwise-positive schedule delta — an arbitrary function,
  no rate, shape, or vanishing assumption — no MARF is
  delta(.)-valid above n0. The vanishing-schedule door's headline
  theorem and the program's reusable negative instrument: the
  delta = 1 normalization was never load-bearing; the -1 slack
  reappears as single-member margins delta(x*). Map: T, q = 3.
tags: []
sources: []
id: L202
statement: |
  q = 3 throughout; T is the 2-branch map T(x) = (3x+1)/2 for odd
  x, x/2 for even x (the shared tools package fixes the map
  definitions; general-q displays use T_q(x) = (qx+1)/2 for odd x,
  q odd >= 3, L_q = log2 q, and carry no general-q claim). MARF
  class over a template (K, m, U) as in L167:
  R(x) = alpha*log2 x + sum_{u in U} beta_u nu2(u(x)) +
  gamma_{x mod 2^m}, with U = U_PRIMARY = {x, x+1, x-1, x+3, 3x+1}
  committed; block aggregates B1 = sum of beta_u over the forms
  u = c(x+1), B0 = sum over the forms u = cx; general finite U
  under the genericity proviso of L167's proof section "General
  finite U: genericity, correctly scoped", inherited as a
  HYPOTHESIS. SCHEDULE VALIDITY: delta is ANY function
  {n >= n0} -> (0, infinity) — no decay rate, no monotonicity, no
  shape or vanishing assumption; R is delta(.)-valid above n0 iff
  R(T^K(x)) - R(x) <= -delta(x) for every x >= n0.
  THEOREM (D3-UK, the schedule-uniform kill): for every template
  (K, m, U) with K >= 2 and U containing {x, x+1} (at general q:
  {x, (q-2)x + 1}), every n0 >= 1, and every pointwise-positive
  schedule delta, there is NO MARF R over the template that is
  delta(.)-valid above n0. In particular the rate shapes
  s1 = c/t(x) and s2 = c/t(x)^p, every schedule at the
  anchor-surviving correction scale Theta(1/x) (the L201 exhibit
  delta_C included), and every potential-indexed schedule positive
  on the orbit range never open the fixed-(K, m, U) class at any
  rate. PART OF THE CLAIM (the normalization clause): the
  fixed-delta kill's delta = 1 normalization was never
  load-bearing — the contradiction is rebuilt with no
  normalization from a single exact DESC member's strict margin
  delta(x*) (n0-dependent), schedule-blind jump directions, and
  the cancellation identity; only the EXISTENCE of the
  contradiction is uniform in (delta, n0), the margins are not.
  Binding fences: pointwise-positive only (schedules with zeros
  are not covered and exit to the region-restricted door);
  K >= 2 (K = 1 not claimed); q = 3 committed, mechanism
  machine-checked at q in {3, 5, 9}; general finite U rides the
  genericity proviso as a hypothesis, while the killed class at
  U_PRIMARY is certificate-grounded.
status: proved
tier: 0
depends_on: []
created: 2026-07-24T03:45:00Z
updated: 2026-10-07T20:06:53Z
---

# theory/wall/wallb/d2_d3/L202_schedule_uniform_kill

[[theory/wall/wallb/d2_d3/_index|..]]

[[theory/wall/wallb/d2_d3/L202_schedule_uniform_kill/_proof|_proof]]: Proof of D3-UK by the four-step bar map, in order of load: (1)
the jump directions are schedule-blind and force B1 <= 0,
B0 <= 0; (2) one exact DESC member converts pointwise positivity
into a strict margin E_D <= -delta(x*) < 0; (3) the cancellation
identity transfers the margin to the climb face,
E_C >= (L3 - 1)*delta(x*) > 0; (4) far anchor members violate,
since E_C > 0 dominates the vanishing Theta(2^{-t}) correction.

[[theory/wall/wallb/d2_d3/L202_schedule_uniform_kill/evidence/_index|evidence/]]: Fresh machine evidence for L202 on the shared harness: the
enclosure selftest, the cancellation identity per-coordinate in
Q[L_q] at q in {3, 5, 9}, the D3-UK battery (8 parameter-sign
instances x 12 schedules, every instance killed via the proof's
named case with an exact member certificate), and the q-sweep
witnesses at q in {5, 9}. Runtimes: --quick ~0.1 s (6-schedule
battery); full ~0.1 s (all 12). Exit 0 = green.

***

**Significance.** The vanishing-schedule door's headline theorem and
its terminal kill: no positivity-only weakening of the potential-drop
requirement opens the fixed-template MARF class. The door's named
escape coordinate was real — a non-constant schedule cannot be
normalized to delta = 1, so the class genuinely leaves the hypothesis
L167 killed — and this theorem closes it anyway, from finitely many
exact family members, uniformly over every pointwise-positive
schedule. That includes the rates the threshold table
[[theory/wall/wallb/d2_d3/L201_threshold_table/_index|L201]] kills on the
anchor face alone AND the Theta(1/x) scale that survives the anchor
face: the sliver L201 prices is dead inside the format by this
theorem. The wall datum, verbatim: the delta-normalization escape
coordinate was never load-bearing; the -1 slack reappears as
single-member margins delta(x*). Where the format hits the bar is a
FINITE-MEMBER property of the family system, not a margin-size
property — which is why weakening the requirement's right-hand side
could never move it. The instrument line: any future format whose
weakening lives on the requirement side of a fixed-atom linear class
dies by the same four-step map — cite this theorem, do not rebuild
it.

**Conventions.** Map convention T (shortcut), q = 3 fixed; general-q
displays (L_q = log2 q) are mechanism notes at q in {3, 5, 9}, never
a general-q claim. Exact arithmetic only: integers and rationals;
verdict words are spelled out and no inequality is displayed in
decimals. Sign decisions on limit expressions a + b*L3 route through
a certified enclosure ladder p/s < L3 < (p+1)/s re-proved from the
big-int computation of 3^s at every evidence run — fail-loud, never
guessed. Window corrections eps = log2(1 + y) enter only through the
one-sided rational bounds log2(1+y) < 2y and log2(1+y) > y/(1+y)
(proved on the
[[theory/wall/wallb/d2_d3/L201_threshold_table/_proof|L201 _proof.md]]),
always taken on the adverse side of the decision being certified.
Log-scale convention t(x) := floor(log2 x) = bit_length(x) - 1.

**The family system.** The proof runs on the four exact member
families over the template (the recession directions of L167's kill,
re-derived fresh; the anchor family's endpoint identity and response
formula are stated in full on
[[theory/wall/wallb/d2_d3/L201_threshold_table/_index|L201]]): CLIMB (word
1^K, response E_C + alpha*eps_C with E_C := alpha*K(L3 - 1) - K*B1
and eps_C vanishing at Theta(2^{-t})), DESC (x_0 = 2^t(2w+1), word
0^K, response E_D := -K*alpha - K*B0 EXACTLY, zero correction),
JUMP_X1 (the potential-form coordinate jumps by D_pot >= t while
every other coordinate stays constant in t), and JUMP_X (the nu2(x)
coordinate jumps by t - (K - 1)). The cancellation identity
E_C + (L3 - 1)*E_D = -K*B1 - K*(L3 - 1)*B0 holds identically in
(alpha, B0, B1) — per-coordinate exact in Q[L3], machine-verified
also at q in {5, 9} — and is the margin-transfer engine of the
proof. The load ordering is DESC exactness first, jump
schedule-blindness second, the identity third, the far anchor
last; the [[theory/wall/wallb/d2_d3/L202_schedule_uniform_kill/_proof|proof
page]] presents the four steps in that order.

**Where the -1 slack reappears.** The fixed-delta kill's
contradiction had margin -1 after normalization, and the door's
charge was to find where that slack lives once normalization is
unavailable. Answer: nowhere structural. Step (2) manufactures a
strict margin at a SINGLE finite point — the DESC response is exact
with zero correction, so positivity of delta at one member x* >= n0
already gives E_D <= -delta(x*) < 0 — and the cancellation identity
transfers that margin to the climb face as
E_C >= (L3 - 1)*delta(x*) > 0, which the far anchor members violate
because their correction vanishes at Theta(2^{-t}). The margins are
n0-dependent and schedule-dependent; the existence of the
contradiction is not. The normalization escape coordinate evaporates
on inspection.

**Fences.**

- F1 — pointwise-positive only. A schedule vanishing at even one
  point above n0 is outside this theorem; zero-sets and
  region-restricted validity are the region door's terrain (routed
  there by [[theory/wall/wallb/d2_d3/L203_s3_confrontation/_index|L203]]'s
  case map), cited bare as the D4 rows.
- F2 — K >= 2. The K = 1 case is expected to die via the committed
  five-family compound of L167 and is NOT claimed here.
- F3 — margins are n0-dependent: only the EXISTENCE of the
  contradiction is uniform over (delta, n0); no uniform margin
  constant is claimed.
- F4 — general finite U inherits the genericity proviso of L167's
  genericity scoping VERBATIM, priced as a hypothesis (see Scope).
- F5 — q = 3 is the committed statement; the mechanism (families,
  identity, climb gain K(L_q - 1)) is machine-checked at
  q in {3, 5, 9}, and no general-q theorem is claimed.
- A fence-bounded not-found is a fence datum, not a non-existence
  datum.

**Scope.** The MARF class, the block aggregates, and the killed
fixed-delta class are L167's (cited bare). The general-U leg rides a
prose-level argument (L167's proof section "General finite U:
genericity, correctly scoped"), whose scoping L167's page records
as a correction folded into its standing text; this row prices
that leg as a PROVISO — a hypothesis the statement inherits, not a
theorem citation — while the committed U_PRIMARY
class is certificate-grounded (the fixed-delta kill certificates it
extends were re-verified through the canonical checker during
adversarial verification). In-cluster: shares the family and
identity infrastructure with
[[theory/wall/wallb/d2_d3/L201_threshold_table/_index|L201]] (each page
self-contained by lane convention); consumed by L203, whose
potential-indexed schedules subsume through this theorem's
universal schedule quantifier. The door-2 growing-window stratum
(L301, L246, L247, L248 in this lane) is disjoint terrain: there
the window length grows with the start; here the window is fixed at
K and only the requirement's right-hand side moves.

**Area frame.** [[theory/wall/_index|The wall chapter's reusable-instrument
grading: the door's genuinely real escape coordinate is closed uniformly
over every pointwise-positive schedule, the missing slack shown to live
nowhere structural — with the instrument line binding successors to cite
the theorem rather than rebuild it, and every fence priced as a fence]].

**Standing.** Proved; the evidence re-derives every load-bearing
numeric (the enclosure, the identity per-coordinate in Q[L3] across q
in {3, 5, 9}, the full kill battery with every instance dispatched via
the proof's named case and an exact member certificate, and the
q-sweep witnesses). An earlier record states that the claim survived
an independent adversarial verification charged to refute it (frozen
report, cited by author; no report of it is held in the repository, so
it carries no verification warrant here): the cancellation identity
was re-verified as a POLYNOMIAL identity in (alpha, B0, B1, L_q) at K
in {1, 2, 5, 12}; the margin transfer was machine-checked with the
exact bracket L3 - 1 > 4/7; the schedule-blindness attack — could a
wild oscillating schedule re-enter through the direction constraints?
— failed STRUCTURALLY, blindness being a property of the jump
responses rather than an assumption; and the K = 1 soft spot was
probed and found honestly fenced, with no over-claim to refute. A
necessary-only numeric pre-gate armed for this door never received its
input constants and never ran; because it was necessary-only, its
absence cannot hide a pass — recorded so the verification surface is
priced honestly. Old-world verification history does not transfer as
tier: filed tier 0, the area verification ceremony re-grades. On
2026-10-07 the statement's locator for the genericity proviso was
corrected from "L167's Blocks note", which no L167 page carries, to
the L167 proof section that states it; the mathematics is unchanged.

## Roadmap

- [x] Proved: D3-UK — no MARF over any K >= 2 template with
  {x, x+1} in U is delta(.)-valid above any n0, for every
  pointwise-positive schedule; the normalization clause is part of
  the claim.
- [x] Evidence leg green: enclosure selftest, cancellation identity
  per-coordinate in Q[L_q] at q in {3, 5, 9}, full kill battery
  (8 instances x 12 schedules, each dispatched via a named case
  with an exact member certificate).
- [x] Adversarially hardened on three surfaces — identity as a
  polynomial identity, margin transfer, structural
  schedule-blindness; no prior scrutiny transfers as tier.
- [ ]
  [[research/wall/wallb/d2_d3/schedule_uniform_kill_l202/doors/zero_set_exit/_index|zero_set_exit]]
  — schedules with zeros are region-restricted validity, routed out through
  L203's case map; what remains open there belongs to the region door.
- [ ]
  [[research/wall/wallb/d2_d3/schedule_uniform_kill_l202/doors/k_equals_1/_index|k_equals_1]]
  — dormant scope boundary (fence F2): the K = 1 extension via L167's
  five-family compound is expected but unclaimed; warranted only if a consumer
  appears.
- [ ] Fence F4 rider: the general-U leg rides L167's genericity
  proviso as a hypothesis; only the U_PRIMARY class is
  certificate-grounded.
- [ ] Tier re-grade: filed tier 0; L203 already consumes the
  universal schedule quantifier.

**Next:**

1. Area verification ceremony — the tier trigger is met (L203's
   subsumption cites this theorem), and the frozen report's attack
   surface (identity, margin transfer, K = 1 probe) is a ready-made
   refutation script.
2. Any push on zero-set schedules goes through the region door via
   L203's Lemma V interface — record outcomes there, not here.
3. Certificate-ground the general-U leg (F4) only if a consumer
   needs more than U_PRIMARY; otherwise the proviso stays priced.

## Research

Approaches and exploratory work concerning L202 are collected in
[[research/wall/wallb/d2_d3/schedule_uniform_kill_l202/_index|its research collection]].
