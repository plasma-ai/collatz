---
name: theory/g1_tower/L578_clearance_financing_cap
desc: |
  L578 (the clearance financing cap): at pd anchors Q <= 5d; on every
  positive-clearance witness window the exact (E, O)-form cap charges
  every even step 5 and every odd step only c = 5 − 3·log2(3); on a
  divergent tail the even-step budget E < (3/5)(log2 x_e + 1) with
  integer certificate 32^E < 8·x_e^3; under H1 the demand side reads
  on the canonical next-pd witness. A price board, not a kill. Map: T.
tags: []
sources: []
id: L578
statement: |
  THE CLEARANCE FINANCING CAP. Setting (the anchor-clearance
  vocabulary of L577, carried verbatim): positive shortcut-T orbit,
  T(x) = (3x+1)/2 at odd x and x/2 at even x; checkpoint depth
  v(x) = v_2(x+1); D3(x) = max_k(3v(T^k x) − 2k), an attained max; x
  is pd iff D3(x) = 3v(x). Anchors are the maximal-odd-run starts r
  (v(x_r) >= 1 and r = 0 or v(x_{r−1}) = 0); an anchor of depth
  d = v(x_r) has even exit e = r + d with v(x_e) = 0, and the
  CLEARANCE is Q_r = D3(x_e). L3 = log2 3; c = 5 − 3·L3 > 0
  (certificate 3^3 = 27 < 32 = 2^5); c_6 = 5 − 3·log2(19/6) > 0
  (certificate 19^3 = 6859 < 6912 = 32·6^3); eta~ is the window's
  sum over odd steps of log2(1 + 1/(3x_j)). (a) ELEMENTARY CAP AT A
  PD ANCHOR (no divergence hypothesis): at a pd anchor,
  Q_r <= 5d <= 5·log2(x_r + 1); the second step is the LOCK
  2^d | x_r + 1 (L521's LOCK primitive). The pd hypothesis is
  necessary — the non-pd initial anchor of the orbit of 9 has d = 1
  and Q = 7 > 5d. (b) THE FINANCING CAP, EXACT (E, O) FORM
  (unconditional — every positive orbit, every anchor with Q_r > 0,
  no hypotheses): let the attaining witness be the earliest later
  anchor r_{j*} realizing the closed maximum, tau = r_{j*} − e,
  D = v(x_{r_{j*}}), and let the witness window [e, r_{j*}] have O
  odd and E even steps (O + E = tau; E >= g >= 1 always, since x_e
  is even). Then the accounting identity Q_r = 3D − 2·tau holds
  exactly, and Q_r <= 3(log2 x_e + 1) + 3·eta~ − 5E − c·O, with the
  exact integer certificate 2^{Q_r + 5·tau}·prod_{odd}(3x_j)^3 <=
  8·x_e^3·3^{3O}·prod_{odd}(3x_j + 1)^3. The tau-form
  Q_r <= 3(log2 x_e + 1) + 3·eta~ − c·tau follows by O <= tau and is
  STRICTLY WEAKER: the exact form charges every even step 5 and
  every odd step only c, a ratio above 20. (c) THE EVEN-STEP BUDGET
  (divergent orbits, tail hypothesis named): on a divergent orbit
  the values tend to infinity and are pairwise distinct (consumed:
  L29(i)), so past a fixed index every odd window value is >= 6,
  whence eta~ <= O·log2(19/18) (consumed: L134(iii)'s value-floor
  funding cap, span form) and 5E + c_6·O < 3(log2 x_e + 1), hence
  E < (3/5)(log2 x_e + 1), with integer certificate 32^E < 8·x_e^3;
  in particular the block's own even gap obeys
  g < (3/5)(log2 x_e + 1). This is sharper than the tau-form's
  tau < 3(log2 x_e + 1)/c_6 by a factor above 409 on the even-step
  count. (d) THE PACKING CORRECTION, PER WINDOW (divergent orbits):
  with eta~ <= 1/(2 ln 2) + (1/6)·log2 O (consumed: L134(iii), span
  form; L63(ii) is the prefix-form ancestor) and the elementary
  log2 N <= N/3 + 1 for integers N >= 1 (certificate
  2·4^3 = 128 > 125 = 5^3), tau < (3X + 3/(2 ln 2) + 1/2)/kappa with
  X = log2 x_e + 1 and kappa = c − 1/6 > 1/30 (certificate
  3^5 = 243 < 256 = 2^8), hence tau < 90X + 45/ln 2 + 15 and
  Q_r <= 3·log2 x_e + 3 + 3/(2 ln 2) + (1/2)·log2(90X + 45/ln 2 +
  15), i.e. 3·log2 x_e + O(log log x_e) with the displayed
  constants. Part (d) is read at O >= 1 (its packing step consumes
  log2 O via the L134(iii) span form, an O >= 1 estimate). The O = 0
  boundary — witness windows with NO odd step — is admitted by
  positive-clearance windows (witness family: gap-1 near-critical
  windows, where the window is the single even step of the gap;
  executed examples on the rank-1 door's repaired clause 1) and
  carries the direct (b)-form with eta~ = 0: Q_r <= 3(log2 x_e + 1)
  − 5E, i.e. tau = E < (3/5)(log2 x_e + 1) — no log2 O term and no
  packing constant. Every display of (d) quantifies over windows
  with O >= 1 only. (e) THE DEMAND SIDE (under the tower horn H1, in its
  TENDING form only): H1 holds iff Q_r -> infinity along pd anchors
  (L577's leg (E)). Then, eventually always at every pd anchor:
  d >= Q_r/5 -> infinity; D = (Q_r + 2·tau)/3 > (2/3)·tau — a
  two-thirds-rate deep hit at EVERY late pd anchor, not merely
  infinitely many; log2 x_e >= Q_r/3 − 1 − eta~ + (c/3)·tau; and the
  witness may be taken canonically to be the NEXT PD ANCHOR, whose
  witness windows are pairwise disjoint and whose absolute
  suffix-record scores S_n = 3·delta_n − 2·p_n satisfy
  S_n − S_{n+1} = 5·delta_n − Q_n >= 0, telescoping to
  sum(5·delta_n − Q_n) = S_a − S_b. (f) SCOPE, STATED LOUD. Nothing
  here bounds the re-anchored start value x_e, so (b)–(d) are
  FINANCING caps and not a contradiction; (e) is a demand, not a
  kill. Every quantifier is read past the first anchor (L577's
  initial-segment fence). Every eventual statement is the
  eventually-always TENDING form, never infinitely-often and never
  merely-unbounded — a rate statement against merely-unbounded
  depths would overlap L528's H2 and register false progress.
  [map: T]
status: proved
tier: 0
depends_on: [L577, L521, L134, L29]
created: 2026-07-29T14:45:00Z
updated: 2026-10-07T21:09:14Z
---

# theory/g1_tower/L578_clearance_financing_cap

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L578_clearance_financing_cap/_proof|_proof]]: Proof of L578: the elementary pd cap from the LOCK, the exact
(E, O) financing form from L521(e) at the even exit with its
integer certificate, the even-step budget and packing corrections
from L134(iii)/L29(i) on divergent tails, and the demand side under
H1 with the canonical next-pd witness and the score telescope.

[[theory/g1_tower/L578_clearance_financing_cap/evidence/_index|evidence/]]: Exact-integer re-derivation of the financing cap from the
definitions: the tau-form and exact (E, O)-form certificates, the
even-step budget 32^E < 8·x_e^3, L521(e)'s own integer form on the
same windows, the canonical-witness and score-drop legs, and the
neighboring rows' finite content on the same machinery, with
mutation controls.

***

**Area frame.** [[theory/g1_tower/_index|The g1_tower chapter frames the financing
caps as the price board every tower rate argument composes against]].

## Significance

The first theorem in the clearance currency: what the archimedean side
charges for the clearance the tower horn demands. The even-step form is the
load-bearing sharpening — the clearance is financed not by window LENGTH but
by window EVEN STEPS, at five units each against c ≈ 0.245 per odd step — so
the rank-1 door's demand law
([[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/_index|break_ledger_rate]])
is posed as a budget on halvings inside the canonical witness windows, never
on window length (a tau-denominated bar wastes a factor above 409 on the
even-step count). Under H1 the demand side (e) is exact: every late pd anchor
forces a two-thirds-rate deep hit within a window the caps price, with the
canonical witness the next pd anchor and the witness windows pairwise
disjoint — the additive accounting the door's bar demands.

## How to verify

[_proof.md](_proof.md) proves (a)–(f) from [[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]]'s reduction, [[theory/g1_tower/L521_lock_pinch_package/_index|L521]](e)'s
unconditional window ceiling, [[theory/wall/drift/L134_depth_capacity_ledger/_index|L134]](iii)'s span funding cap, and [[theory/wall/foundations/L29_divergence_dichotomy/_index|L29]](i) —
every consumed row named at its consumption site, every constant carried by
an integer certificate. `evidence/main.py` re-derives the machinery from the
definitions and checks the certificates in exact integers on every seed in
[1, 3000) plus 2^60 − 1, 2^101 − 1, 27, 703, 26623 (sections S2 and S7 are
this claim's legs), with mutation controls; every S2/S7 check is
exit-determining — in particular the record-margin pinch leg (eq21) checks
the exact clause-(c) consequence 2^{Q + 5·tau}·6^{3O} <= 8·x_e^3·19^{3O}
with Q written through the score drop (19), never a stronger rearrangement.
The checks were additionally reproduced on an independent implementation
over a battery including the 2^N − 1, 2^N − 3, 2^N − 5 saturation skeletons
to N = 200.

## Current standing

Proved as repaired; author-recorded (tier 0): the warrant on this page is
[_proof.md](_proof.md), `evidence/main.py`, and the retained
`evidence/verify/` harness, which by its own index is the keeper harness of
the earliest independent pass; that pass adjudicated the PRE-repair
statement refuted-as-stated on the unfenced O = 0 branch of the packing
display (its other finding was that the citation of L577 could not stand
while L577's own pre-repair row read refuted-as-stated in the same pass),
and the later batch pass refuted the pre-repair evidence on its decorative
eq21 leg. No report, grade or decision record for the repaired statement
is retained anywhere in the tree. This row read tier 1 as of
2026-09-18T00:26:09Z; that standing rested on the post-repair batch
verification (L600, L601, L599, L428, then L578, L579, L580), an isolated
fresh-context pass reading only bytes at the pin of 2026-07-30T19:37:09Z,
which filed this row refutation-failed — the repaired eq21 leg is the
actual clause-(c) consequence, has no bypass, and is exit-determining; the
mathematical package and the O = 0 fence survived. That report survives
only in git history, as the post-repair batch report: the tracked
`REPORT.md` as it stood on 2026-07-30T20:39:31Z, whose frozen-commit line
names the pin of 2026-07-30T19:37:09Z, in the sections headed L578; it was
never copied to `evidence/verify/`. Its only PASS grade was recorded inside
the author's own working context, which the verification law does not count
as a grade, and a later booking-fidelity countersign of the L578/L579/L580
bookings (tracked `REPORT.md` as it stood on 2026-07-31) returned
countersign-defect on this card and made no tier move. Independently of the
record, the four declared premises L577, L521, L134 and L29 read tier 1 in
the live ledger: the load-bearing premise L521 reads tier 1 again on the
refutation review filed under its card at
`evidence/verify/refutation_review_2/` (lowered to tier 0 on 2026-09-17 for
want of a retained record of its own; at the pin it read
tier 1), and L134 and L29, lowered with it, read tier 1 again, their review
records filed under their cards at
`evidence/verify/refutation_review/` and
`evidence/verify/refutation_review/`; what keeps this row
author-recorded is the absence of a retained record of its own, not a
premise's standing. The card directory was
byte-identical to that pin at booking; the statement field now differs from
the pinned text by one spelling change only (the American spelling of
"realizing"). On 2026-10-07 the proof's (b) charging-ratio step was
corrected from `5/c < 21` alone to `20 < 5/c < 21` with the lower
certificate `3^12 = 531441 > 524288 = 2^19` (`c < 1/4`), which the
statement's "a ratio above 20" consumes; the statement is unchanged.

Earlier standing, kept for the record (written before the post-repair pass
ran): author-recorded; walked and re-derived on two independent same-chain
implementations. The batch independent verification pass
adjudicated the pre-repair package refuted-as-stated on its
evidence-coverage surface alone: the harness's eq21 pinch leg was
decorative (its comparison was ORed with True) and its raw predicate —
2^Q·19^{3·tau} <= 8·x_e^3·6^{3·tau}, the c_6 factor reversed — is false at
seed 145; that leg now codes the actual clause-(c) consequence and is
exit-determining. Clauses (a)–(f) survived that pass's independent
re-derivation and structurally disjoint attack route. Tier stays 0 until
the repaired package survives a fresh pass.

**Scope note on leg (e) — the canonical witness is per-anchor, not
H1-conditional.** At ANY pd anchor `r` with `Q_r > 0`, on ANY positive
orbit, the earliest attaining witness of the clearance's closed maximum is
exactly the next pd anchor — four lines from L577(B)'s positional
criterion (the earliest attainer is pd by maximality; an earlier pd anchor
would attain earlier by the criterion run backwards; no anchor lies inside
the odd run). Leg (e) states the canonical-witness reading "under H1" only
because there it is combined with eventual positive clearance; H1 buys
"eventually every", never the identity itself. Hence
`Q_n = 3δ_{n+1} − 2τ_n` and legs (c)/(d)'s witness-window budgets, where
their own hypotheses hold, price the consecutive-pd window per-anchor.
Machine-checked (with the "next anchor instead of next pd anchor" mutation
control firing) in the
[evidence of L595, the pd_pair_three_log_exclusion route's claim](../L595_pd_pair_three_log_exclusion/evidence/main.py)
and on the map's evidence (the canonical-witness check). Negative knowledge recorded beside the caps: the
record-drop currency is the clock (the score identity S_n − S_{n+1} =
2(delta_n + tau_n) + 3(delta_n − delta_{n+1}) makes descent 2 per elapsed
step identically, against a demand rate c < 2, certificate 3 > 2) — so
accounting-only attacks on the (e)-pinch cannot deplete it at any constants;
and L305's stretch meter evaluates, in last-pd/next-pd coordinates, to the
clearance accounting identity 2g + prof = 3D itself — a second reading, not a
second bound. Both facts live as bar rationale on the rank-1 door.

## Roadmap

- [x] (a)–(f) proved and machine-checked; the even-step budget is the door
  bar's currency.
- [x] The CG threshold collapse composes (a)/(b)/(e) with L577's clauses
  into the clearance-grammar normal form — `CG(V)` ⟺ the threshold clause
  alone — recorded on the
  [[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/_index|break_ledger_rate]]
  door and consumed by the
  [[research/spine_potential/g1_tower_kill_l527/leads/clearance_conditioned_wall/_index|clearance_conditioned_wall]]
  lead.
- [x] The evidence-coverage repair: the eq21 pinch leg checks the actual
  clause-(c) consequence and is exit-determining (the decorative bypass and
  reversed c_6 factor the batch pass refuted are gone).
- [x] Independent fresh-context verification of the repaired package ran:
  refutation-failed under the post-repair batch verification's isolated
  blind pass at the pin of 2026-07-30T19:37:09Z (the pre-repair package's
  batch pass had returned refuted-as-stated on the evidence-coverage
  surface only; clauses (a)–(f) survived it). Its report survives only in
  git history, as the post-repair batch report as it stood on
  2026-07-30T20:39:31Z, with no grade the verification law counts, and is
  not a retained record; the harness under `evidence/verify/` is the
  earliest pre-repair pass's keeper.
- [ ] Tier 1 needs a retained record under `evidence/verify/`: a report of
  an independent fresh-context refutation review of the repaired statement
  naming its subject date, paths and verdict, graded PASS by a separate
  grader, with the premises L577, L521, L134 and L29 reading tier at least
  1 at filing (L521 read tier 0 in the live ledger from 2026-09-17 until
  the refutation review of 2026-09-18T23:06:10Z was filed under its card;
  all four read tier 1 in the live ledger).
- [ ] Spend the budget against the surviving face: the density-adequate
  g ≡ 1 regime, where E_n = 1 meets the budget with room and the residual
  obstruction is the coset demand (L428's object) — the door's gap, not this
  claim's.

**Next:**

1. The composition with
   [[theory/g1_tower/L579_bounded_recycling_exclusion/_index|L579]]'s bank laws
   is filed: the per-anchor payment display and the exact increment
   ledger live as the rank-1 door's price displays (with their committed
   checks on the map's evidence), and the phi(Q)-shaped candidate is the
   [[research/g1_tower/shared_break_ledger_l428/routes/pd_pair_three_log_exclusion/_index|pd_pair_three_log_exclusion
   route]], minted as
   [[theory/g1_tower/L595_pd_pair_three_log_exclusion/_index|L595]] (proved,
   tier 0, conditional on the L591 import for its u ≠ 1 face). Remaining
   composition distance is tracked there and on the door.
