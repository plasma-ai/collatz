---
name: theory/wall/wallb/connector/L336_theorem_uc_undercut_ledger
desc: |
  L336 (THEOREM UC, the undercut ledger): the y-form pd instrument
  Phi_y = m^24 2^(39v) is EXACTLY linear along climbs (burn
  39 - 24 L3 per odd step); even steps pay arrival premiums --
  deep arrivals the only funding channel. Hop trichotomy with
  repay cap; windows fund their own length in germ arrivals; hop
  budget < 25L + 35; post-repay stretches wash to < 3 bits; anchor
  depth obeys a linear speed limit. Realized two-hop cascade: 61
  members, least 2139. Proved; map: T, q = 3.
tags: []
sources: []
id: L336
statement: |
  Setting: exactly that of the anchored depth law L332 and the
  deep-horn ladder law L334 (the shortcut map T on the plus lane,
  q = 3 the committed domain constant; v(x) = v_2(x + 1) at odd x;
  D3, pd, Phi, Phi_v as defined there; y := x + 1 = 2^{v} m with m
  odd the MANTISSA and H := log2 m the HEADROOM, display only;
  L3 := log2 3; the shared tools package fixes the map
  definitions). WINDOW/ANCHOR CONVENTIONS
  (restated so every predicate below is reproducible
  from this page alone): for an orbit prefix x_0..x_n, the analysis
  window is [0, k_peak] with k_peak the FIRST argmax of Phi over the
  odd pd indices of the pre-1 prefix; K := k_peak; the ANCHORS are
  the odd pd indices k <= K attaining the suffix minimum of Phi over
  odd pd indices in [k, K] (ties kept). For an anchor p of depth
  d = v(x_p): C_p := sup over odd k >= p + d of 3 v(x_k) - 2(k - p),
  k* its first attainment (the REPAY), L := k* - p. Deep-anchor
  hypotheses (those of L332/L334): d >= 2, x_p >= 13,
  K >= p + d - 1. THE y-FORM INSTRUMENT (this claim):
  Phi_y(x) := (x + 1)^24 2^{15 v(x)} = m^24 2^{39 v(x)};
  Lambda := log2 Phi_y = 24 H + 39 v (display only: every verdict
  below is an exact integer power compare, and each bracketed
  integer form is exactly equivalent to its real-inequality form).
  At an even step, the landing point's germ depth v' := v(T x) is
  the step's ARRIVAL DEPTH. At every pd point x >= 13:
  Phi = Phi_v < Phi_y and 0 < Lambda - log2 Phi < 3 (the y/x
  BRIDGE, certificate UCc4).

  Certificates (exact integers). UCc1: 2^64 < 3^41 < 2^65 -- both
  sides of ONE power pin, L3 in (64/41, 65/41). UCc2: the burn
  bracket 39 - 24 L3 in (39/41, 63/41) reduces to UCc1 on BOTH ends,
  via 39*41 - 39 = 1560 = 24*65 and 39*41 - 63 = 1536 = 24*64.
  UCc3: 3^24 > 2^38, giving (1 + 1/y)^24 < 2^10 for y >= 3. UCc4:
  14^24 < 13^24 2^3, giving (1 + 1/x)^24 < 2^3 for x >= 13 (the
  3-bit bridge) and (1 + 1/y)^24 < 2^3 for y >= 14. UCc7:
  3^123 < 2^195 and 3^123 > 2^192 (UCc1 cubed): 123 L3 < 195 and
  123 (L3 - 1) > 69.

  Lemma UC-1 (exact step ledger; plus lane, both parities). (a) At
  every odd x: Phi_y(T x) 2^39 = Phi_y(x) 3^24 -- an IDENTITY
  (y -> 3y/2 exactly, so m -> 3m, v -> v - 1): the pd instrument is
  EXACTLY LINEAR along climbs in y-coordinates, with constant
  per-odd-step burn Delta Lambda = -(39 - 24 L3) in
  (-63/41, -39/41). (b) At every even x >= 2:
  Phi_y(T x) 2^24 y^24 = Phi_y(x) (y + 1)^24 2^{15 v'} -- an
  identity (2 T(x) + 2 = y + 1); Delta Lambda = 15 v' - 24 + eps(y)
  with eps(y) := 24 log2(1 + 1/y) in (0, 10) for y >= 3 and (0, 3)
  for y >= 14; the ARRIVAL PREMIUM 15 v' - 24 is net positive
  exactly at arrival depth v' >= 2 (Delta Lambda itself is positive
  at v' = 1 only at x = 2, the step into 1). Deep arrivals are the
  ONLY funding channel of the pd potential.

  Lemma UC-0 (hop trichotomy + repay cap). Let p < p' be CONSECUTIVE
  anchors of one window, p deep with repay k* <= K. Then exactly one
  of: EARLY (p' < k*); CASCADE (p' = k*, the repay-anchor hop of
  L334's DL-6); UNDERCUT-PAST (p' > k*). In every case
  Phi(x_p) <= Phi(x_{p'}) <= Phi(x_{k*}), exact integers, the second
  inequality STRICT in the undercut-past case.

  THEOREM UC (hypotheses per part; window/anchor conventions above;
  q = 3 throughout).

  (UC-2) FUNDING LAW: for consecutive anchors p < p' with every
  orbit point of [p, p'] at least 13, with O odd steps, E even
  steps, and arrival depths v'_1..v'_E on [p, p'):
  15 Sum v'_j > 21 E + (39/41) O - 3, integer form
  615 Sum v'_j > 861 E + 39 O - 123. Anchor-to-anchor windows fund
  their own length in germ arrivals; an all-shallow window (every
  v'_j = 1) is impossible once E >= 1.

  (UC-3) HOP BUDGET: at every deep hop (p deep, k* <= K,
  x_p >= 13), the repay overshoot obeys
  log2 Phi(x_{k*}) - log2 Phi(x_p) < 25 L + 35 [integer form
  x_{k*}^24 2^{15 v(x_{k*})} < x_p^24 2^{15 d + 25 L + 35}]; with
  UC-0, the anchor chain's per-hop Phi growth obeys the SAME bound.

  (UC-4) POST-REPAY WASH (the undercut's cost): at every
  undercut-past hop with x_{p'} >= 13:
  Phi_y(x_{p'}) < 2^3 Phi_y(x_{k*}) -- the post-repay stretch banks
  LESS THAN 3 BITS of Lambda; its arrival premiums are burned to
  within the bridge slack. ALL net funding of the anchor ladder
  lands on the PRE-repay legs (p, k*).

  (UC-5) DEPTH SPEED LIMIT: (a) m-telescope, hypothesis-free on
  positive orbits: over any stretch from s to t with O odds and E
  evens, m(t) 3^E <= m(s) 3^O 2^E (odd steps m -> 3m exact; even
  steps m' <= (2/3) m, automatic since every even orbit point is
  >= 2). (b) chained with L334's DL-5 (sharpened form) at any later
  DEEP in-window anchor p' of depth d':
  2^{10 d'} 3^{123 E} <= m(s)^123 3^{123 O} 2^{123 E + 164}
  [display 10 d' < 164 + 123 H(s) + 195 O - 69 E by UCc7]: from any
  suffix start, anchor depth grows at most linearly in elapsed odd
  steps, and every even step subtracts.

  REALIZED CASCADE: the two-hop repay-anchor cascade is realized
  terrain. Template = v-profile (2, 3, 5) at orbit indices
  (0, 3, 7) with half-conditions v_2(x_2) = v_2(x_6) = 1; staged
  2-adic lift to residues mod 2^26 keeping ALL surviving residues
  (greedy pruning is lossy), 64 lift multipliers per surviving
  residue: 61 members in budget, least x_0 = 2139. Every member
  passes the full realized predicate: window anchors (0, 3, 7)
  CONSECUTIVE under the suffix-min convention, x_0 pd,
  (C_p, k*) = (3, 3) at p = 0 (inside the AW(ii) window (1, 6] for
  d = 2) and (7, 7) at p = 3 (window (4, 9] for d = 3), anchor
  depths (2, 3, 5) with DL-1 escalation realized at both hops, and
  UC-0 monotonicity + UC-3 budgets on both hops. Hand replay of the
  least member: 2139 -> 3209 -> 4814 -> 2407 -> 3611 -> 5417 ->
  8126 -> 4063, with v = 2, 3, 5 at the three anchors.

  NOT claimed: no kill on divergence -- UC constrains HOW the deep
  horn can fund itself (where funding lands, at what rate, under
  what cap); the pre-repay recurrence question is open. UC-2
  requires window min >= 13 (below-13 windows carry no funding
  claim). The 3-bit bridge and wash constants are certificate
  values, not tight. No functional is stated and no admission-bar
  verdict is claimed. The shallow-horn premium rate (the v2 gap,
  named on L332) is untouched by this claim.
  [map: T, q = 3 committed domain; twin odd-step identity
  transports verbatim off-pole]
status: proved
tier: 0
depends_on:
  - L332
  - L334
created: 2026-07-23T23:30:00Z
updated: 2026-10-07T20:13:12Z
---

# theory/wall/wallb/connector/L336_theorem_uc_undercut_ledger

[[theory/wall/wallb/connector/_index|..]]

[[theory/wall/wallb/connector/L336_theorem_uc_undercut_ledger/_proof|_proof]]: Proof of L336 (THEOREM UC): the two exact step identities of the
y-form instrument and their eps brackets; the trichotomy cap by
suffix-minimality; the funding law by telescoping the ledger
against the y/x bridge; the hop budget from DL-4 + AW(ii) + the
bridge; the post-repay wash; the speed limit by the m-telescope
chained with DL-5; the realized 61-member cascade construction
with the reconciliation of the two cascade counts.

[[theory/wall/wallb/connector/L336_theorem_uc_undercut_ledger/evidence/_index|evidence/]]: Machine evidence for L336: certificates, the step identities
exhaustively and on grid members to ~2^180, the clause-shaped y/x
BRIDGE dichotomy sweep (pd-restricted positive + non-pd control,
d3_plus even-x regression), the telescoped product identity,
UC-0/2/3/4 at every realized battery instance, the UC-5 legs, the
cascade hunt (61 members, least 2139), the reconciliation census,
the twin spot leg; verify/ holds the adversarial legs.
Exact integers; ~0.5 s full; exit 0 = green.

***

**Significance.** The undercut ledger closes the anchored-lane triptych: the
anchored depth law
[[theory/wall/wallb/connector/L332_theorem_aw_anchored_depth_law/_index|L332]] forces
the tight-future window and the repay, the deep-horn ladder law
[[theory/wall/wallb/connector/L334_theorem_dl_deep_horn_ladder/_index|L334]] prices the
repay in mantissa/headroom coordinates and forces the undercut event infinitely
often on deep-cofinal orbits, and this claim prices the undercut itself. The
engine is the y-form instrument: in y-coordinates the pd potential is EXACTLY
linear along climbs (UC-1a is an identity, not an estimate), so Lambda moves
only by a constant per-odd-step burn and by even-step arrival premiums — deep
arrivals are the only funding channel. On that exact ledger the anchor chain is
priced hop by hop: every window between consecutive anchors must fund its own
length in germ arrivals (UC-2), every hop's Phi growth is capped by its repay
overshoot (UC-3), post-repay stretches bank less than 3 bits (UC-4) — so ALL net
funding of the anchor ladder lands on pre-repay legs — and anchor depth obeys a
linear-in-time speed limit (UC-5). The forced consequence on integral orbits:
the deep ladder must bank its entire DL-1 escalation demand inside the (p, k*)
legs, at arrival depths, at a rate the orbit's own odd steps tax at 39 - 24
L3 > 39/41 bits each. What remains open is exactly the pre-repay recurrence
question, recorded on the
[[research/wall/wallb/connector/theorem_uc_undercut_ledger_l336/doors/v3_pre_repay_recurrence/_index|v3_pre_repay_recurrence]]
door. The realized cascade family discharges the construction target stated loud
on L334: the multi-hop repay-anchor regime is realized terrain, not
engineered-only — and it is the natural test bench for any future closing lemma.

**Conventions.** The map is the shortcut T (the shared tools package
fixes charter C, shortcut T, and Syracuse; step counts are never
compared across maps); the setting and the anchor calculus are those
of L332/L334, consumed as stated, and the window/anchor conventions
are restated in full in the statement so its predicates are
reproducible from this page alone. Lambda, H, and every log-form are
display quantities: each clause's verdict is carried by its integer
form, exactly equivalent because log2 is monotone — no float enters
any verdict. The certificate inventory is UCc1 (2^64 < 3^41 < 2^65),
UCc3 (3^24 > 2^38), UCc4 (14^24 < 13^24 2^3), and UCc7 (3^123 <
2^195 with 3^123 > 2^192, UCc1 cubed); the burn bracket's BOTH ends
reduce to the single pin UCc1 by the exact reductions
39*41 - 39 = 1560 = 24*65 and 39*41 - 63 = 1536 = 24*64. Provenance
echo: 39 - 24 L3 = 24 (13/8 - L3) is the recession rate of the
committed germ(-1) instrument stack's bar rows — the y-form makes
the recession response the pointwise odd-step rate.

**The two cascade counts.** L334 states that realized multi-hop
cascades number zero among the committed battery's window anchors;
this claim's census on the same battery reports cascade-kind hops.
Both stand: L334 counts CONTINUATION-ELIGIBLE chains (each repay
must itself carry an in-window climb, k* + v(x_{k*}) - 1 <= K),
while the hop trichotomy classifies by position alone (p' = k*).
Every realized cascade-kind hop on the battery has its repay's climb
exiting the window — the repay anchors the next hop, but no
continuation-eligible chain forms. The engineered 61-member family
realizes the two-hop cascade with both repay climbs read against
adequate windows at the low anchors, its second repay exiting; the
family is a hop-kind realization, which is what DL-6's undercut
bookkeeping asks for.

**Scope.** UC-1, UC-0, and UC-5(a) are hypothesis-free on positive
plus orbits (UC-1b needs x >= 2, automatic at even points); UC-2
carries the window-min >= 13 hypothesis, which is real (below-13
windows carry no funding claim); UC-3/UC-4/UC-5(b) quantify over
deep anchors under L332's hypotheses. The twin odd-step identity
transports verbatim off-pole; on pole-bound twin orbits the deep
hypothesis set is empty by L332's pole sharpening. Realized
batteries live on convergent-prefix terrain; divergent tails are
unscannable, and the theorems carry no fence — they are proved. No
kill on divergence is claimed anywhere on the anchored lane.

**The bridge repair.** The y/x BRIDGE clause originally read
"Always Phi < Phi_y, and 0 < Lambda - log2 Phi < 3 for x >= 13" —
refuted as worded by adversarial verification. The unrestricted
clause is false at EVERY non-pd point x >= 13, both parities, and
not marginally: non-pd means the integer gap D3 >= 3v + 1, which
with UCc4 forces 4 Phi_y < Phi — reversed by more than two bits
(first counterexample x = 14, first odd x = 27; the failing side is
exactly the lower bound — the upper bound Phi_y < 8 Phi never fails
in range). The statement now carries the pd-restricted form, which
is exactly what the proof uses: every bridge application is at a pd
point (UC-2 at the anchors, UC-3 at the deep anchor, UC-4 at p' and
at k*, pd by L332's AW(iii)), so UC-0/2/3/4/5 stand unchanged on
the repaired bridge. The verifier's two attack legs — adopted
runnable under evidence/verify/ — confirm the repaired form
at every point of [13, 2e5] with D3 = 3v, both parities, with the
x >= 13 fence exactly placed (at pd x = 11 the upper bound fails as
integers, 12^24 >= 8 * 11^24; at x = 13 the clause holds), and the
evidence carries a clause-shaped bridge leg testing the same
dichotomy. The repaired statement has no adversarial verdict of its
own: the claim stays tier 0, and a future verification batch owns
the tier.

**Area frame.** [[theory/wall/_index|The wall chapter's closing act of the
anchored triptych: in y-coordinates the pd potential is exactly
linear along climbs, so the deep ladder's entire escalation demand
must be banked on pre-repay legs at arrival depths, taxed per odd
step at a pinned rate — the lane's residual is confined to one
pre-repay recurrence question, held open with its constants named]].

**Standing.** Proved; recorded by the author (tier 0); the argument
is rewritten in full on
[[theory/wall/wallb/connector/L336_theorem_uc_undercut_ledger/_proof|_proof]].
Machine evidence verifies the certificates and exact reductions, both
step identities exhaustively below 2^16 and on grid members to
~2^180, the y/x BRIDGE as restated via a clause-shaped dichotomy
sweep on [13, 2e5] both parities (pd-restricted positive plus the
non-pd counterexample control, with a second D3 evaluator
cross-validated against the primary -- the even-x regression), the
telescoped product identity as an exact big-integer
equality over every realized consecutive-anchor window, chain
monotonicity, repay caps, the funding law, hop budgets, and the
post-repay wash at every realized instance on the committed battery,
the two UC-5 legs plus the combined speed limit, the full cascade
hunt reproducing 61 members with least 2139 and the complete
realized predicate on every member, the reconciliation census (zero
continuation-eligible chains beside the cascade-kind hops), and the
twin transport spot leg; evidence/verify/ preserves the
adversarial legs of the bridge adjudication, runnable. Exact
integer arithmetic; ~0.2 s --quick, ~0.5 s full; exit 0 = green.
On 2026-10-07 the statement's UC-1(b) premium clause was corrected
from "Delta Lambda ...: the ARRIVAL PREMIUM, net positive exactly
at arrival depth v' >= 2" to the premium 15 v' - 24 net positive
exactly at v' >= 2, with Delta Lambda positive at v' = 1 only at
x = 2 (y = 3, where -9 + 24 log2(4/3) > 0), per UC-1(b) of
[[theory/wall/wallb/connector/L336_theorem_uc_undercut_ledger/_proof|_proof]].

## Roadmap

- [x] Proved: the exact step ledger (UC-1), the hop trichotomy with
  repay cap (UC-0), the funding law (UC-2), the hop budget (UC-3),
  the post-repay wash (UC-4), the depth speed limit (UC-5), and the
  realized 61-member two-hop cascade family, rewritten in full on
  [[theory/wall/wallb/connector/L336_theorem_uc_undercut_ledger/_proof|_proof]].
- [x] The bridge repair disclosed: the y/x bridge restated
  pd-restricted after adversarial refutation of the unrestricted
  wording, the verifier's attack legs adopted runnable under
  evidence/verify/; the repaired statement carries no
  adversarial verdict of its own — tier 0, a future verification
  batch owns the tier.
- [x] Machine evidence green (identities to ~2^180, the
  clause-shaped bridge dichotomy on [13, 2e5], every clause at
  realized battery instances, the cascade hunt with the
  reconciliation census).
- [ ] The pre-repay recurrence question — the anchored lane's sharpened
  residual:
  [[research/wall/wallb/connector/theorem_uc_undercut_ledger_l336/doors/v3_pre_repay_recurrence/_index|v3_pre_repay_recurrence]].

**Next:**
1. Attack pre-repay recurrence quantitatively on the realized
   cascade family: whether a deep-cofinal orbit can recur pre-repay
   (p, k*) arrival mass matching DL-1's escalation demand forever,
   every constant pinned on the proved rows.
2. Fresh-context verification of the repaired statement — the
   promotion path the bridge-repair paragraph leaves to a future
   batch.

## Research

Approaches and exploratory work concerning L336 are collected in
[[research/wall/wallb/connector/theorem_uc_undercut_ledger_l336/_index|its research collection]].
