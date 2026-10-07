---
name: theory/wall/wallb/connector/L334_theorem_dl_deep_horn_ladder
desc: |
  L334 (THEOREM DL, the deep-horn ladder law): THEOREM AW's repay
  mined in mantissa/headroom coordinates y = x + 1 = 2^v m. At every
  deep K-local anchor the repay lands beyond the cash step and
  escalates depth at rate 5/3 (no rest point), hops are time-bounded
  by headroom, repays contract it, and anchors carry a
  linear-in-depth headroom floor -- the all-ones face is repelled at
  d >= 17; cascades are finite, forcing undercuts infinitely often
  on deep-cofinal orbits. Proved; map: T, q = 3.
tags: []
sources: []
id: L334
statement: |
  Setting: exactly that of the anchored depth law L332 (the shortcut
  map T on the plus lane, q = 3 the committed domain constant;
  v(x) = v_2(x + 1) at odd x; D3, pd, Phi, Phi_v, K-local anchors,
  C_p and its first attainment k* as defined there; the shared tools
  package fixes the map definitions). NEW COORDINATES (this claim):
  y := x + 1, written y = 2^{v} m with m odd -- m is the germ
  MANTISSA and H(x) := log2 m >= 0 the HEADROOM. H and log-forms are
  display quantities only: every verdict below is an integer power
  compare, and the bracketed integer forms are exactly equivalent to
  their real-inequality forms (log2 is monotone -- no rounding gap).
  H = 0 exactly on the all-ones face x = 2^{v} - 1. For an anchor p
  of depth d, L := k* - p, and a hop's step counts are O odd + E
  even = L. L3 := log2 3.

  Lemma DL-2 (y-dynamics, both signs off-pole). At an odd step, y
  multiplies by EXACTLY 3/2 (T(x) + 1 = 3(x + 1)/2). At an even step
  (x >= 2, so y >= 3), y' = (y + 1)/2 <= (2/3) y, with equality only
  at x = 2. Twin mirror on y_- := x - 1: odd step exactly 3/2; even
  step y'_- = (y_- - 1)/2 <= (1/2) y_-. Hence along any plus segment
  log2 y_end <= log2 y_start + (O - E)(L3 - 1). Always v(x) <= log2 y.

  THEOREM DL. Let p be a K-local anchor of a plus orbit with depth
  d = v(x_p) >= 2, x_p >= 13, K >= p + d - 1 (the hypotheses of the
  anchored depth law L332; free anchors are the K = infinity case).
  Write H_p := H(x_p), m_p for the mantissa at p, m_{k*} at k*. Then:

  (DL-0) L >= d + 1: the repay lands strictly beyond the even cash
  step.

  (DL-1) NO-REST ESCALATION: 3 v(x_{k*}) >= 3d - 4 + 2L >= 5d - 2,
  so v(x_{k*}) >= ceil((5d - 2)/3) >= d + 1 -- strict depth
  escalation at EVERY deep anchor, asymptotic per-hop rate 5/3, and
  the repay is itself deep (v(x_{k*}) >= 3).

  (DL-3) HOP-TIME BOUND: O(5 - 3 L3) + E(3 L3 - 1) <= 3 H_p + 4.
  With the committed certificates 3^8 < 2^13 and 2^84 < 3^53:
  L <= 24 H_p + 32 [integer form m_p^24 2^32 >= 2^L]. With the
  certificate 3^41 < 2^65: 10 L <= 123 H_p + 164 [integer form
  m_p^123 2^164 >= 2^{10 L}].

  (DL-4) REPAY HEADROOM CONTRACTION: 24 H(x_{k*}) <= 24 H_p + 32 - L
  [m_{k*}^24 2^L <= m_p^24 2^32]; sharpened 123 H(x_{k*}) <=
  123 H_p + 164 - 10 L [m_{k*}^123 2^{10 L} <= m_p^123 2^164]. With
  DL-0: 24 H(x_{k*}) <= 24 H_p + 31 - d. The exact coefficient gaps
  are 5/3 - 13/8 = 1/24 and 5/3 - 65/41 = 10/123.

  (DL-5) ANCHOR HEADROOM FLOOR: d(5 - 3 L3) <= 3 H_p + 4, so
  24 H_p >= d - 32 (committed) and 123 H_p >= 10 d - 164
  (sharpened): deep anchors require linear-in-depth mantissa.
  COROLLARY (ALL-ONES REPULSION): x_p = 2^d - 1 has H_p = 0, and
  0 >= 10 d - 164 fails for d >= 17: the all-ones point of depth
  d >= 17 is NEVER a K-local anchor (any K >= p + d - 1;
  committed-certificates-only bound d >= 33). The exact repulsion
  condition d(5 - 3 L3) > 4 is the integer inequality
  2^{5d - 4} > 3^{3d}, which first holds at d = 17 -- the certified
  threshold coincides with the true-L3 threshold under DL-5's
  L >= d reading (substituting DL-0's L >= d + 1 into DL-5 lowers
  the repulsion threshold to d >= 16, and depth 16 is
  realized-repelled: C_p(2^16 - 1) = -41 <= 43 = 3d - 5). Mechanism:
  C_p <= 3d - 5, so the mid-climb criterion places a pd point at
  p + 1 whose Phi undercuts Phi(x_p).

  (DL-6) CASCADE TERMINATION. Call p_0, p_1 = k*_0, p_2 = k*_1, ...
  a REPAY-ANCHOR CASCADE while each repay is again a K-local anchor
  with x >= 13 and adequate K (free anchors: automatic). Then
  d_{i+1} - 1 >= (5/3)(d_i - 1) and 24 H_{i+1} <= 24 H_i + 31 - d_i,
  so after m hops (3/2)((5/3)^m - 1)(d_0 - 1) <= 24 H_0 + 31 m
  [exact integer guard 3(5^m - 3^m)(d_0 - 1) <=
  2 * 3^m (24 H_0 + 31 m); the derivation yields 30 m and the 31 m
  form is the conservative check]. The geometric left side exhausts
  every budget: cascades are FINITE, of length O(log H_0).
  CONSEQUENCE: along any divergent orbit whose late anchors are deep,
  the anchor sequence cannot ride its own repays -- the UNDERCUT
  EVENT (the next anchor is not the current repay; by
  suffix-minimality a pd point with Phi at-or-below the repay's
  appears off the repay chain) is forced INFINITELY OFTEN. What one
  undercut event costs the Phi/headroom bookkeeping is an open gap,
  named here and sharpened on the undercut ledger L336.

  (DL-7) GERM-ENTRY TOWER CONFRONTATION. A family-(A) germ-entry
  tower is an orbit segment with entry depths v_j = v0 + j, parity
  word prod_j [1^{v_j} 0], and hop recursion
  m_{j+1} 2^{v_{j+1} + 1} = 3^{v_j} m_j + 1 on the entry mantissas.
  HYPOTHESIS: the entry's beyond-climb supremum is attained on the
  continuing tower word. Then at every entry of depth
  d >= 3 with realized successor entry, C_p = d + 1 exactly
  (attained at the next entry), d + 1 <= 3d - 5, and the entry is
  NOT a K-local anchor (K >= p + d - 1): the mid-climb criterion
  places a pd point at p + 1 undercutting Phi. Germ-entry counting
  is strictly coarser than the Phi-anchor structure. At d = 2,
  C_p = 3 > 3d - 5 = 1: two-entry hops ARE anchor-eligible. WITHOUT
  the attained-on-the-tower-word hypothesis the claim is FALSE
  (realized counterexamples exist; the claim page explains).
  [map: T, q = 3 committed domain; twin transport off-pole verbatim]
status: proved
tier: 0
depends_on:
  - L332
created: 2026-07-23T23:05:00Z
updated: 2026-10-07T22:43:47Z
---

# theory/wall/wallb/connector/L334_theorem_dl_deep_horn_ladder

[[theory/wall/wallb/connector/_index|..]]

[[theory/wall/wallb/connector/L334_theorem_dl_deep_horn_ladder/_proof|_proof]]: Proof of L334 (THEOREM DL): DL-2 by four one-line identities on
y = x + 1; DL-0 by parity of the cash step; DL-1/DL-3/DL-4/DL-5 by
combining L332's repay inequality with the DL-2 segment bound, all
constants reduced to four integer certificates; the all-ones
corollary with its exact d = 17 threshold; DL-6 by summing the two
per-hop laws against a geometric escalation; DL-7 by an exact term
census on the tower word, plus the counterexample analysis showing
its hypothesis is not removable.

[[theory/wall/wallb/connector/L334_theorem_dl_deep_horn_ladder/evidence/_index|evidence/]]: Machine evidence for L334: certificates and exact coefficient
identities, DL-2 sweeps on both signs to ~2^180, the six ladder
laws at realized battery window anchors, the all-ones repulsion
sweep with the exact d = 17 threshold, germ-entry tower legs on a
staged 2-adic lift, the DL-7 counterexamples with their
anchor-hood, the synthetic cascade table with its integer guard,
and twin spot legs. Exact integer arithmetic; ~2.7 s --quick,
~2.9 s full; exit 0 = green.

***

**Significance.** The deep-horn ladder law mines the forced repay of the
anchored depth law
[[theory/wall/wallb/connector/L332_theorem_aw_anchored_depth_law/_index|L332]] for the
deep horn's quantitative structure, in the mantissa/headroom coordinates
y = x + 1 = 2^v m. Three consequences organize the claim. First, the ladder has
no rest point: every deep anchor's repay is strictly deeper (DL-1), so
deep-anchor structure escalates at rate 5/3 per hop. Second, the ledger is
priced by headroom: hops are time-bounded by mantissa bits (DL-3), repays burn
mantissa (DL-4), and anchors need linear-in-depth mantissa to exist at all
(DL-5) — long repays push toward the all-ones face, which by the repulsion
corollary cannot anchor deep. That tension is the ladder's engine. Third,
cascades terminate (DL-6): an orbit whose late anchors are deep must break off
its repay chain infinitely often, and the price of one such undercut event is
the named open gap of this lane — sharpened into a precise recurrence question
on the undercut ledger
[[theory/wall/wallb/connector/L336_theorem_uc_undercut_ledger/_index|L336]]. The
repulsion corollary is the claim's door-facing face: the admission bar's binding
anchor family (the all-ones climb family, whose increment vector is constant) is
expelled from the value-reading anchor structure at depth >= 17 — Phi-anchors
read exactly the mantissa data that family cannot supply. The
[[research/spine_potential/entry_sequence_realizer_l93/doors/family_entry_recurrence/_index|family_entry_recurrence]]
door of the spine-potential area consumes this row's statement as stated.

**Conventions.** The map is the shortcut T (the shared tools package
fixes charter C, shortcut T, and Syracuse; step counts are never
compared across maps); the setting, the two-form Phi/Phi_v
bookkeeping, and the anchor conventions are those of
[[theory/wall/wallb/connector/L332_theorem_aw_anchored_depth_law/_index|L332]],
consumed as stated. Headroom H and every log-form are display
quantities: each clause's verdict is carried by the bracketed integer
form, exactly equivalent to the real inequality because log2 is
monotone — no float enters any verdict. The certificate inventory is
3^3 < 2^5, 3^8 < 2^13, 2^84 < 3^53 (committed on this lane) plus
3^41 < 2^65 (this claim's sharpening certificate), with exact
coefficient consequences 5 - 3(13/8) = 1/8, 5 - 3(65/41) = 10/41,
3(84/53) - 1 = 199/53, 5/3 - 13/8 = 1/24, 5/3 - 65/41 = 10/123.

**The two 5/3's.** By the mid-climb criterion's max formula (AW-3 of
[[theory/wall/wallb/connector/L332_theorem_aw_anchored_depth_law/_index|L332]])
with C_p > 3d - 5, every interior climb point of a deep anchor is
strictly future-dominated — a tail-loud step in the window-calculus
sense — while the anchor itself is pd, so the climb-level shorthand
"a climb is tail-loud iff its entry is fd-or-tied" does not apply at
the anchor: the tail-loudness lives strictly inside the climb. At the
cash end D3 = C_p + 2(d - 1) > 5d - 7, and DL-1's 5/3 is the same
arithmetic as the window calculus's tail-loud 5/3-escalation (present
term 3d, discount 2 per step, across the d-step window). The label
"tail-loud" is used to avoid a collision with the unrelated H1
hypothesis naming of the divergence decomposition
([[theory/spine_potential/L315_reaching_one_iff_kills/_index|L315]]).

**Scope.** The theorem quantifies over K-local anchors under the hypotheses of
L332 (d >= 2, x_p >= 13, K >= p + d - 1); twin transport off-pole is verbatim
(on pole-bound twin orbits the hypothesis set is empty, by L332's pole
sharpening). DL-6's deep-cofinal consequence applies in particular when all late
pd points of a divergent orbit are deep — the hypothesis shape of the tower kill
[[theory/spine_potential/L527_g1_tower_kill/_index|L527]] — but the cascade bound
itself needs only the cascade's own anchors deep. Realized anchor batteries live
on convergent-prefix terrain and carry depths d in {2, 3}; the deep-d regime
rides the analytic proof, and engineered deep terrain is the subject of the
[[research/wall/wallb/connector/theorem_dl_deep_horn_ladder_l334/doors/deep_anchor_terrain/_index|deep_anchor_terrain]]
door. No kill on divergence is claimed: DL constrains where deep-horn structure
can live; the undercut event's cost is open, and the shallow horn's premium rate
is untouched by this claim.

**The DL-7 hypothesis is not removable.** The term census behind
DL-7 controls only the tower's own terms: the next entry contributes
3(d + 1) - 2(d + 1) = d + 1, within-climb and later-entry terms are
strictly smaller — but the post-tower continuation is unconstrained
by the family's congruence data, and a deep germ just past a short
tower prefix raises C_p above d + 1 while leaving the prefix intact.
Realized counterexample: x_0 = 3175 carries the family-(A) prefix
with v0 = 3 (entries at indices 0 and 4, depths 3 and 4), the tower
then breaks with a deep germ v(13567) = 8 at index 9, giving
C_0 = 6 (attained at the break, not on the tower word) rather than
d + 1 = 4, and entry 0 IS a K-local anchor at K = 9. Further members
265319, 396391, 527463, and infinitely many by 2-adic lifting: the
prefix-plus-break event is a congruence condition on x_0, so every
sufficiently deep lift of a witness reproduces it. The repaired
hypothesis excludes exactly these members — their beyond-climb
supremum is attained at the break, off the tower word. Nothing else
on this claim consumes DL-7, and the undercut ledger
[[theory/wall/wallb/connector/L336_theorem_uc_undercut_ledger/_index|L336]] consumes
only DL-0 through DL-6 (its UC proofs use DL-1, DL-3, DL-4 and DL-5;
DL-6 names its cascade hop and supplies the undercut events it
prices), never DL-7.

**DL-7's former "equivalently" parenthetical.** The hypothesis was
originally filed with the gloss "(equivalently, the tower word
continues through C_p's stopping horizon)" — never argued in _proof.md
("stopping horizon" is defined nowhere in the corpus), and PROVED
FALSE AS WORDED by the adversarial adjudication: 25 realized
witnesses (first x_0 = 103, then 1127, 2151 — family-(A) towers
with v0 = 3 breaking shallow at index 9) attain the supremum at the
next entry ON the tower word, so the used hypothesis is TRUE, while
the tower word ends at the break well before the natural
majorant-determination horizon (12, 18, 23 at the first three
witnesses). DL-7's conclusion is verified intact at every witness,
and nothing downstream consumes DL-7, so the parenthetical is
deleted rather than repaired; the witnesses are pinned in
evidence/verify/.

**Area frame.** [[theory/wall/_index|The wall chapter's escalation engine
for the deep horn: repays are strictly deeper at rate 5/3, hops are
priced in mantissa bits, and the admission bar's binding all-ones
family is expelled from deep anchor structure at depth >= 17 —
cascades terminate, so the deep horn's whole residue is one undercut
event, handed to the ledger that prices it]].

**Standing.** Proved as repaired (DL-7's former parenthetical deleted);
author-recorded (tier 0). This card describes an adversarial
adjudication charged to refute the claim (verdict quoted as NOT
REFUTED, with the DL-7 "equivalently" parenthetical proved false as
worded); its two reviewer legs are retained under
[[theory/wall/wallb/connector/L334_theorem_dl_deep_horn_ladder/evidence/verify/_index|evidence/verify/]]
as a harness without a report, grade or subject revision, so they
confer no tier, and no promotion record is retained. The statement as
repaired has not been the subject of a retained report. The argument
is rewritten in full on
[[theory/wall/wallb/connector/L334_theorem_dl_deep_horn_ladder/_proof|_proof]].
Machine evidence verifies the certificates and coefficient
identities exactly, the DL-2 laws exhaustively below 2^16 on both
signs and on grid members to ~2^180, all six ladder laws at every
realized deep window anchor of the committed battery, the all-ones
repulsion sweep at every d in [4, 40] and {60, 179} (zero
anchor-eligible depths realized — repulsion is empirically total far
below the certified 17), the exact d = 17 threshold arithmetic, the
germ-entry tower legs on a staged 2-adic lift (least mantissa and a
~2^180 lift), the DL-7 counterexamples with their anchor-hood, the
synthetic cascade-termination table with its exact integer guard,
and the twin transport spot legs. Realized multi-hop cascades: none
among the battery's window anchors at continuation-eligible counting
— convergent windows favor undercuts; the realized cascade family on
the undercut-ledger row
[[theory/wall/wallb/connector/L336_theorem_uc_undercut_ledger/_index|L336]]
counts hop-kinds, and the two counts
are reconciled there.

**Scope note.** The deep-horn demand ledger is split across this page
(the ladder share) and [[theory/g1_tower/L380_theorem_nd/_index|L380]]
(the deep-top pricing share).

## Roadmap

- [x] Proved: DL-0 through DL-7 — no-rest escalation, the hop-time
  bound, repay headroom contraction, the anchor headroom floor with
  all-ones repulsion at d >= 17, cascade termination, and the tower
  confrontation with its non-removable hypothesis — rewritten in
  full on
  [[theory/wall/wallb/connector/L334_theorem_dl_deep_horn_ladder/_proof|_proof]].
- [x] The adversarial adjudication of DL-7's former "equivalently"
  parenthetical is disclosed: proved false as worded, deleted
  rather than repaired, the witnesses pinned in
  evidence/verify/; DL-7's conclusion verified intact at
  every witness.
- [x] Machine evidence green (the six ladder laws at realized
  anchors, the repulsion sweep, the cascade table with its integer
  guard, the DL-7 counterexamples).
- [x] DL-6's undercut event is priced downstream by the undercut
  ledger
  [[theory/wall/wallb/connector/L336_theorem_uc_undercut_ledger/_index|L336]],
  which consumes only DL-0 through DL-6, never DL-7.
- [ ] Tier 1 needs a retained record under `evidence/verify/`: a
  report of an independent fresh-context refutation review of the
  statement as repaired, naming its subject revision, paths and
  verdict, graded by a separate grader, with the dependency L332
  reading tier at least 1 at filing (it reads tier 0 in the live
  ledger). The adjudication described in Standing has none; the
  retained legs pin the DL-7 witnesses but are a harness, not a
  report.
- [ ] Engineered deep-anchor terrain, read at the ladder laws:
  [[research/wall/wallb/connector/theorem_dl_deep_horn_ladder_l334/doors/deep_anchor_terrain/_index|deep_anchor_terrain]].

**Next:**
1. Run the DL-facing probes of the terrain door — DL-1
   escalation-bound sharpness and the DL-5 headroom floor at
   engineered members — then chain cascades
   d -> ceil((5d - 2)/3) into the multi-hop test bench the undercut
   gap asks for.

## Research

Approaches and exploratory work concerning L334 are collected in
[[research/wall/wallb/connector/theorem_dl_deep_horn_ladder_l334/_index|its research collection]].
