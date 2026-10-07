---
name: theory/wall/wallb/d2_d3/L645_drift_threshold
desc: |
  L645 (the drift-threshold lemma, repaired T0-T6 + the event-pair
  law T7-T9): the all-epoch transition law (GT) with explicit
  drop-mismatch term (old T1 its equal-drop specialization); the
  margin identity; the exact event criterion; the honest two-arm
  threshold; the agreed-prefix envelope; gap-0 words event-free; the
  carrier pair PSI/CHI, alternation, persistence, event cost, and the
  corrected head-free recurrence. The margin_events door's Case A/B
  split. Candidate proof, tier 0. Map: T, q = 3.
tags: []
sources: []
id: L645
statement: |
  CONVENTIONS (L247's backward search, restated in-statement).
  q = 3; T is the shortcut map; the steered backstep on odd units
  mod 3 is 3 x_{j+1} = 2^(a_j+1) x_j - 1 with a_j the least a >= 0
  such that (x_j << a) mod 9 lies in {2, 8} (the legal unit-child
  steering). Let h be a legal odd head, a unit mod 3, l >= 1 a bump
  level, x_j the backward odd itinerary of h and y_j the itinerary
  started from 4^l h. Put beta_j = bitlen(x_j),
  B_j = 3*2^(beta_j - 2), m_j = x_j - B_j (the signed margin; deep
  iff m <= 0, a doubling-invariant cut),
  e_j = bitlen(y_j) - bitlen(x_j), and
  eta_j = (y_j - 2^(e_j) x_j)/2^(e_j) (the normalized companion
  drift). A margin event at epoch j is the first
  deep(x_j) != deep(y_j).
  (T0, general transition law.) Let b_j be the companion's steering
  gap and put
  d^x_j = bitlen(x_j)+a_j-bitlen(x_{j+1}),
  d^y_j = bitlen(y_j)+b_j-bitlen(y_{j+1}),
  sigma_j = d^y_j-d^x_j.
  Then d^x_j,d^y_j are in {0,1}, each is the deep indicator of its
  source state, and at every epoch
  eta_{j+1} = [2^(a_j+1+sigma_j) eta_j
  +(2^(a_j+1+sigma_j)-2^(a_j+1)) x_j
  +1-2^(-e_{j+1})]/3.                         (GT)
  The exponent ledger is
  e_{j+1} = e_j+b_j-a_j-sigma_j.
  At an equal-deepness source row sigma_j = 0, so (GT) specializes
  to
  eta_{j+1} = (2^(a_j+1) eta_j+1-2^(-e_{j+1}))/3. (T1)
  Consequently, if J is the first margin event, T1 holds on every
  transition i -> i+1 with i < J and computes eta_j head-freely for
  0 <= j <= J. It does not govern J -> J+1. At the event source,
  sigma_J = -1 when eta_J > 0 and sigma_J = +1 when eta_J < 0.
  (T2, companion margin; all epochs.)
  m(y_j) = 2^(e_j)(m_j+eta_j), exactly.
  (T3, exact event criterion; all epochs.) A margin event occurs at
  j iff
  -eta_j < m_j <= 0  when eta_j > 0,
  or
  0 < m_j <= -eta_j  when eta_j < 0.
  (T4, threshold with its two arms.) Every margin event satisfies
  |eta_j| >= 1. On the eta_j > 0 arm the strict form eta_j > 1 holds
  and is proved: T3 gives -eta_j < m_j <= 0 with m_j odd, so
  m_j <= -1 and eta_j > -m_j >= 1. On the eta_j < 0 arm T3's
  interval 0 < m_j <= -eta_j is closed at its right endpoint, so
  |eta_j| = 1 is not excluded by T3 and NO strict claim is proved.
  OPEN CLAUSE, with its evidence: no realized negative-arm event
  with |eta_j| = 1 is known; over the swept corpus the six
  negative-arm events have minimum |eta_j| = 485. The abstract pair
  (a_0, e_1) = (0, -2) giving eta_1 = -1 with m = 1 exhibits only
  that T1 and T3 alone cannot force strictness — it is not claimed
  realizable.
  (T5, agreed-prefix envelope and its exact scope.) With
  zeta_j = sum_{k=0}^{j-1} 2^(k+G_k)/3^(k+1),
  G_k = a_{j-k}+...+a_{j-1}:
  eta_j < zeta_j at every epoch strictly before the first
  sigma = +1 mismatch row. In particular the envelope holds on
  every agreed prefix, at the first event of either sign, and past
  every eta > 0 event pair. Consequently an event on the eta_J > 0
  arm requires zeta_J > 1. After a sigma = +1 mismatch row the
  envelope is REFUTED, with the exact witness head 911, l = 1,
  epoch 27: eta = 60219 while
  zeta = 3785396261538073/7625597484987 < 497. No zeta > 1
  consequence is proved on the eta_J < 0 arm; there L644(I) instead
  gives zeta'_J 2^(-e_J) - zeta_J = -eta_J >= 1. OPEN CLAUSE: all
  six negative-arm events in the swept corpus do satisfy
  zeta_J > 1; no proof of that is offered and none is consumed
  downstream.
  (T6, gap-0 prefixes.) If a_i = 0 for every i < j, no margin event
  occurs at any epoch <= j, for any legal head and any bump level.
  Indeed, at a hypothetical first event the equal-drop exponent
  ledger gives e_{i+1} = e_i+b_i >= e_i and e_0 = 2l, so eta_i > 0
  throughout, whereas zeta_i = 1-(2/3)^i < 1 contradicts T4/T5.
  More generally, on an agreed transition eta_j < 1 implies
  eta_{j+1} < (2^(a_j+1)+1)/3;
  hence the positive level +1 can first be crossed only after a
  base gap a_j >= 1. No corresponding negative-threshold crossing
  claim is made without exponent information.
  SIGN CONSEQUENCE. If J is the first event and e_i >= 1 for every
  1 <= i <= J, then eta_J > 0; hence the base is deep, the
  companion is shallow, and eta_J > 1.
  (T7, carrier identities.) Put PSI_j = 2 eta_j + x_j and
  CHI_j = eta_j - x_j. In (T0) the base state enters only through
  one functional per drop mismatch: sigma_j = 0 through eta_j
  alone, sigma_j = -1 through CHI_j, sigma_j = +1 through PSI_j.
  Moreover each mismatch row leaves the OTHER functional head-free
  at the next epoch:
  sigma_j = -1  =>  PSI_{j+1} = (2^(a_j+1) eta_j + 1 - 2^(1-e_{j+1}))/3,
  sigma_j = +1  =>  CHI_{j+1} = (2^(a_j+2) eta_j + 2 - 2^(-e_{j+1}))/3.
  Both are exact identities at every epoch, with no hypothesis.
  (T8, the event pair.) Let j be a mismatch row with eta_j > 0 (by
  T3 the base is deep, the companion shallow, sigma_j = -1), and
  put t = beta_j - 2, so x_j = 3*2^t + m_j with m_j <= -1 odd.
  Then:
  (a) eta_{j+1} < 0 and the companion y_{j+1} is DEEP — both
  unconditionally;
  (b) hence the mismatch persists at j+1 iff x_{j+1} is shallow,
  and that holds exactly when
  2^(a_j+1) |m_j| + 1 < 3*2^(a_j+t-1),
  in particular whenever |m_j| < 3*2^(t-2), hence (T3 + T5)
  whenever zeta_j <= 3*2^(t-2);
  (c) on that branch sigma_{j+1} = +1 and the two-step composite is
  HEAD-FREE:
  eta_{j+2} = (2^(a_{j+1}+1) PSI_{j+1} + 1 - 2^(-e_{j+2}))/3
  with PSI_{j+1} as in T7 — a function of
  (a_j, a_{j+1}, e_{j+1}, e_{j+2}, eta_j) alone;
  (d) equivalently, writing T1 for the old drift map at the stated
  gap and exponent, the exact price of the event in the drift
  ledger is one 2-adic subtraction:
  eta_{j+2} = T1^2(eta_j) - 2^(a_{j+1}+1-e_{j+1})/9;
  (e) SELF-REPAIR: if e_{j+1} >= 0 and e_{j+2} >= 0 then
  PSI_{j+1} > 0 and eta_{j+2} > 0 — a margin event is a one-epoch
  negative spike in eta, not a change of regime.
  The mirror statements hold at a mismatch row with eta_j < 0
  (sigma_j = +1) with CHI in place of PSI; note the following row's
  (T0) coefficient is then 2^(a_{j+1}) and not 2^(a_{j+1}+1).
  (T8', persistence and alternation — the unified form, both arms.)
  At ANY mismatch row j (not only a first event) let D_j be the
  DEEP side's margin magnitude normalized to the base's bit scale:
  D_j = |m_j| when x_j is deep, and D_j = |m(y_j)| 2^(-e_j) when
  y_j is deep — by T2 the second equals |eta_j| - m_j. Put
  t_j = beta_j - 2. Then:
  (i) ALTERNATION IS FORCED. After a sigma_j = -1 row the companion
  y_{j+1} is deep; after a sigma_j = +1 row the base x_{j+1} is
  deep. Both are unconditional. Hence if the mismatch persists at
  j+1 then sigma_{j+1} = -sigma_j: mismatch rows alternate in sign,
  so the (T7) carrier a mismatch row leaves is exactly the one the
  next mismatch row consumes.
  (ii) PERSISTENCE IS ONE EXACT INEQUALITY on D_j:
  x_j deep :  2^(a_j+1) D_j + 1            < 3*2^(a_j+t_j-1),
  y_j deep :  2^(a_j+2) D_j + 2^(-e_{j+1}) < 3*2^(a_j+t_j),
  i.e. up to the displayed 2-adic terms, the mismatch persists
  exactly when the deep side's margin lies below three quarters of
  its range.
  (iii) Consequently a mismatch RUN continues while (ii) holds and
  heals when it fails; run lengths are even in every swept trace,
  and evenness — not any further mechanism — is what makes the
  head-dependence cancel (odd length would leave eta itself
  head-dependent from then on). Case-A fence: when zeta_j < 2,
  T3/T4 force |m_j| = 1, so (ii) holds at once — inside L645's
  Case A the pairing is automatic; only gap-rich Case B words can
  approach the three-quarter boundary.
  (iv) WORD-SIDE SUFFICIENT CONDITION (the reduction). At a
  run-opening mismatch row on an agreed prefix (a first event), if
  both word envelopes sit below a quarter of the cut
  B_j = 3*2^(beta_j-2), i.e.
  zeta_j < 3*2^(beta_j-4)  and  zeta'_j 2^(-e_j) < 3*2^(beta_j-4),
  then (ii) holds and the mismatch pairs. Indeed T3 gives
  D_j < |eta_j| on both arms and L644(I) gives
  |eta_j| <= max(zeta_j, zeta'_j 2^(-e_j)) on the agreed prefix,
  while (ii) needs exactly D_j < B_j/4. At a later run-opening row
  L644(I) is not proved, so there the implication is swept-corpus
  evidence only. The condition is stated in word data alone — no
  head, no state — and holds at every run-opening row of the swept
  corpus, the worst base ratio being
  zeta_j/(B_j/4) = 0.9734: it is a SHARP condition, and a proof of
  zeta_j < B_j/2 would not suffice.
  (T9, the corrected head-free clause.) sigma_j is exponent data,
  not head data: sigma_j = e_j + b_j - a_j - e_{j+1}. Define eta~
  from the gap words a, b and the exponents e alone by eta~_0 = 0;
  at sigma_j = 0 apply T1; at sigma_j = -1 (resp. +1) leave
  eta~_{j+1} undefined and set eta~_{j+2} by T8(c) (resp. its
  mirror). Then eta~_j = eta_j at every epoch outside
  {j+1 : sigma_j != 0}: the head enters the normalized drift for
  exactly one epoch per mismatch row and is annihilated by the next
  one. Old T1's head-free assertion therefore survives the repair
  in this corrected form — it holds at every epoch except the one
  immediately after each mismatch row — exactly when every mismatch
  run has EVEN length. Alternation is proved (T8'(i)); evenness is
  decided by T8'(ii) at each row and holds in every swept trace; it
  is not claimed as a theorem.
  MACHINE CAPS. (GT), the exponent/drop ledger, T2/T3 and repaired
  T4 are asserted at every checked transition over all 5459 unit
  heads through 13 bits, both bump levels: 243 first events in the
  original 3*bitlen horizon, four transitions beyond every first
  event (972 post-event transitions), 391727 transitions total. The
  agreed-prefix T5 envelope and its positive-arm consequence are
  asserted on the same corpus. An independent
  forward-from-event-state sweep checks 501 legal prefixes, 55
  genuine first events and every event-successor transition. The
  h = 137, l = 2 counterexample is recovered, and two genuine
  first-event rows with identical (a, e, e_next, eta, sigma, b) but
  different eta_next certify that no head-free all-epoch recurrence
  in those variables exists.
  MACHINE CAPS (event pair). T7-T9, T8(a)-(e) and the T5 scope are
  asserted over all 5459 unit heads through 13 bits (the same
  superset of odd units the T0 gate uses, even units included),
  both bump levels, horizon 3*bitlen + 12 so that mismatch rows
  beyond the first event are exercised: 535150 transitions against
  (T0); 963 mismatch rows, at each of which the carrier identity of
  its sign is asserted and old T1 is asserted to FAIL; 491 sigma=-1
  rows carrying T8(a),(b) and 472 sigma=+1 rows carrying the
  mirror; T8'(ii) deciding all 963 mismatch rows correctly (501
  persisted, the sign flipping at every one; 462 healed); 464 pairs
  carrying the T8(d) cost identity; 472 pair-opening rows each
  followed by an opposite-sign mismatch row with no exception; the
  corrected head-free recurrence matching eta at 534678 epochs with
  472 spike epochs skipped and no discrepancy; the T8'(iv)
  hypothesis asserted at all 481 run-opening rows with the pairing
  asserted at every one, grounded by L644(I) at the 303 first-event
  openers (worst base ratio zeta_j/(B_j/4) = 0.9734); the T5
  envelope asserted at 518813 epochs before any negative-arm row
  and violated at 8 of the 5419 epochs after one, the recorded
  witness re-derived. The 243-event/237-positive/6-negative
  first-event tally of the original horizon is reproduced inside
  the same run, and the minimum |eta| over the 6 negative-arm
  events is 485. The same gate asserts L644(I)'s exact scope: the
  identity holds at all 518524 agreed-prefix epochs and 5236
  post-mismatch epochs, and fails at exactly the 472 spike epochs.
  All arithmetic exact (int / Fraction).
  [map: T; q = 3 committed domain]
status: proved
tier: 0
depends_on: []
created: 2026-07-30T11:30:29Z
updated: 2026-10-07T21:01:36Z
---

# theory/wall/wallb/d2_d3/L645_drift_threshold

[[theory/wall/wallb/d2_d3/_index|..]]

[[theory/wall/wallb/d2_d3/L645_drift_threshold/_proof|_proof]]: Proof of the repaired drift-threshold lemma: the general
transition law (GT) by direct subtraction of the normalized
backstep rows with the drop ledger (no equal-drop assumption);
the collision disproof of any head-free all-epoch law; the
honest repairs to T4-T6; and the event-pair law T7-T9 — carrier
identities, the pair structure P3-P6 with the event cost, the
alternation theorem (M1 + P3), the exact persistence criterion,
and the corrected head-free recurrence.

[[theory/wall/wallb/d2_d3/L645_drift_threshold/evidence/_index|evidence/]]: L645's machine evidence, three legs: main.py (pre-event legs:
T1-T3 on agreed rows, 243 events, gap-0 evaluation, crossing sups);
event_law_driver.py (the repaired law: (GT), drop ledger, repaired
T4, the forward-from-event-state sweep, the batch verification's
counterexample and head-free collision, a drop-term mutation (must
exit 1)); event_pair_main.py (T7-T9, T5's exact scope, T8'(ii) on
all 963 mismatch rows, the quarter-cut leg, L644(I)'s scope). Exact
int/Fraction; exit 0 = green.

***

Author-recorded (tier 0); every clause is a candidate proof — exact
arithmetic throughout, no analytic input — pending fresh-context
adversarial verification. The lemma is the fence instrument of
[[research/wall/wallb/d2_d3/shallow_chain_kill_l247/doors/margin_events/_index|margin_events]]
(L247's F-a door): it turns "when can the 4^l-bumped itineraries
diverge" into exact word conditions. On 2026-10-07 the statement's
T8'(iv) scope was corrected from "at a run-opening mismatch row" to
"at a run-opening mismatch row on an agreed prefix (a first event)",
later openers stated as swept-corpus evidence, because its proof
consumes L644(I), which L644 proves only along an agreed itinerary;
the clause is weakened. T8'(iv) stands author-recorded in both
forms: no audit of the clause is retained in the tree.
On 2026-10-07 the proof's T2 step was
corrected from the undefined "+ delta_j" to "+ 2^(e_j) eta_j", and
its T6 display from sum (2/3)^(k+1) (which sums to
2(1 - (2/3)^j)) to sum 2^k/3^(k+1), the G_k = 0 terms of T5, which
sum to the stated 1 - (2/3)^j. On 2026-10-07 the Roadmap's claim
that proving the opener inequality gives even run lengths and T9
unconditionally was corrected: it pairs only a run's opening row,
and a run of length 3 or more needs the pairing at its third row
too. On 2026-10-07 this row's consumption of
[[theory/wall/wallb/d2_d3/L644_drift_carry_identity_and_p1/_index|L644]](I)
(tier 0, author-recorded) was made explicit: T5's negative-arm
identity zeta'_J 2^(-e_J) - zeta_J = -eta_J and T8'(iv)'s bound
|eta_j| <= max(zeta_j, zeta'_j 2^(-e_j)) take it as a premise on the
agreed prefix. The premise is recorded here and not in `depends_on`,
because L644 already depends on this row and the edge would close a
cycle.

INDEPENDENT ADJUDICATION. The former all-epoch T1 and strict two-sided
T4 were refuted-as-stated by a batch fresh-context verification at the
pin of 2026-07-31: T1 omitted the unequal-drop normalization term on
the first post-event row, and T3 supplied only a weak threshold on the
negative-drift arm. The repaired T0–T6 above execute that verdict. The
exact state-dependent correction is unavoidable: two realized
first-event transitions share the complete proposed head-free input
tuple but have different next drift. The equal-drop/pre-event fragment
survives and remains the fragment consumed downstream.

WHAT THE PAIR LAW BUYS, PRICED. T7-T9 close the coverage hole the
independent verdict opened: the card states what happens after a
margin event instead of fencing the region off, and old T1's
head-free assertion is recovered in corrected form (T9), which
matters because this door's arguments are word-side — an argument
that must continue across an event no longer loses the word. It buys
nothing else: no clause here closes the margin_events door, L247's
F-a obligation, or any divergence statement, and no wall separator
is consumed — sigma is a bit-length datum, so L260 (tier 0,
author-recorded), L261 (tier 0, author-recorded, kernel declaration
retained) and L321 (tier 0, author-recorded) are priced exactly as
T1-T6 already price them. The +1 of 3n+1 is consumed twice over: as
the 1 - 2^(-e) term of T1 and as the boundary term
2^(a+1)(2^sigma - 1) x of (T0); on the 3n-1 twin the carrier
identities' constants move (1 - 2^(1-e) becomes its negative
counterpart), so the pair law is sign-consuming, not sign-blind, and
the constant-stride ghost has no eta at all.

**Consequence for the door (the Case A/B split).** By T3, T4 and T5
any margin event on the eta_j > 0 arm splits into: **Case A —
gap-poor word (zeta_j < 2)**: |m_j| = 1 is forced, and eta_j > 0
gives m_j = -1, i.e. x_j = 3*2^(beta_j-2) - 1 exactly; substituted
into the door's event-center identity the head satisfies an exact
2-adic divisibility per (word, beta_j) — a reduction from
archimedean approximation to exact divisibility. **Case B — gap-rich
word (zeta_j >= 2)**: the gap tail must carry excess weight,
sum_k 2^(k+G_k)/3^(k+1) >= 2, where the gap-free value
1 - (2/3)^j is below 1 — a condition on the object
[[theory/wall/wallb/d1/L260_schedule_rigidity/_index|L260]] /
[[theory/wall/wallb/d1/L261_cf_ladder/_index|L261]] price. Case A is a
genuine reduction; Case B is a restatement whose
tractability is not established, so the split is a case
decomposition with only Case A called a reduction. On the
eta_j < 0 arm the zeta classification rides the T5 open clause (no
zeta > 1 consequence is proved there), so the split is stated for
the positive arm — the arm every downstream consumer uses.

**Wall-custody pricing.** L260 (tier 0, author-recorded, schedule
rigidity) and L261 (tier 0, author-recorded, kernel declaration
retained, the certified CF ladder) are the terrain the previous
route needed and this one does not: T1-T6 consume no
continued-fraction data and no irrationality measure, so
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]] (tier 1)
is not consumed at all — the substantive content of the Case-A
reduction.
[[theory/wall/strips/L321_twin_strip_finiteness/_index|L321]]
(tier 0, author-recorded) prices the sign consumption: the +1 of
3n+1 enters T1 as the +1 in the drift recurrence's numerator; on
the 3n-1 twin that term becomes -1, moving eta's fixed point from
+1 to -1 and inverting T6 — the lemma is sign-consuming, not
sign-blind. The constant-stride ghost (L34, bare id) has no state
satisfying the steered +1 backstep relation, so it has no eta at
all. No divergence-only conclusion is drawn: this is a
chain-existence statement inside L247's F-a fence.

**How to verify.** Run from the repo root (standard library only;
main.py ~5 s, event_pair_main.py ~15 s); the repaired-law driver
carries the forward-from-event-state sweep and the collision rows,
and its drop-term mutation (must exit 1) is listed on the evidence
page:

```sh
python3 wiki/theory/wall/wallb/d2_d3/L645_drift_threshold/evidence/main.py
python3 wiki/theory/wall/wallb/d2_d3/L645_drift_threshold/evidence/event_law_driver.py --output /tmp/event_law_results.json
python3 wiki/theory/wall/wallb/d2_d3/L645_drift_threshold/evidence/event_pair_main.py
```

## Roadmap

- [x] T1-T6 and the sign consequence recorded with proofs; machine
  leg green (243 events, exhaustive through 13 bits, both levels).
- [x] Case A/B split filed on the margin_events door as a case
  decomposition.
- [x] Independent verdict executed: T0/(GT) general law with the
  counterexample recorded in statement and caps; honest two-arm T4;
  T5 exact scope; repaired T6; the event-pair clauses T7-T9 recorded
  with proofs; extended exact machine leg green (535150 transitions,
  963 mismatch rows, 534678 head-free matches).
- [ ] OPEN, the word-side opener inequality: prove T8'(iv)'s
  hypothesis at run-opening rows — zeta_j < B_j/4 and
  zeta'_j 2^(-e_j) < B_j/4. That pairs each run's opening row; even
  run lengths, and hence T9 unconditionally, also need the pairing
  at every odd-position row of a run (the third, the fifth, ...)
  and L644(I) at openers past the first event. Inside Case A
  (zeta_j < 2) it is immediate. The
  crude route zeta_j < 2^(S_j) (equivalently 2^(beta_j+D_j-b)) is
  PROVED but too weak: it fires at only 26 of 303 first-event
  openers because D_j outruns b; sharpening it needs a prefix-wise
  bound A_j - A_{k+1} <= (j-k) log2 3 + beta_j - c for every k,
  which is a statement of H2's family (L644(K) is conditional on H2)
  and is not a theorem in this tree. Recorded as a failed approach
  with that obstruction.
- [ ] OPEN: negative-arm strictness in T4 (|eta| = 1 is permitted by
  T3 and realized by nothing known; the swept minimum is 485) and
  the negative-arm zeta_J > 1 consequence (all six swept events
  satisfy it; no proof offered).
- [ ] VERIFY DEBT: the repaired T0-T6 row and the event-pair clauses
  T7-T9 are to be verified together — fresh-context
  adversarial verification owed; tier 0 until that pass lands.

**Next:**

1. Prosecute Case A's exact divisibility per (word, beta_j) on the
   m = -1 class — the spine form ([[theory/wall/wallb/d2_d3/L646_spine_window_family/_index|L646]])
   already settles that class's l = 1 arm.
2. Price Case B against the L260/L261 terrain: what the gap-tail
   excess sum_k 2^(k+G_k)/3^(k+1) >= 2 costs a word that must
   also stay supercritical.
3. The quarter-cut opener inequality (T8'(iv)) as a claim-sized
   pose: word-side only, sharp at 0.9734, automatic inside Case A —
   the margin_events door's Case A/B split is exactly its terrain.
