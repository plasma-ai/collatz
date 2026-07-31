---
name: g2_divergence/L419_coset_minimum_reduction/routes/transport_window_induction
desc: |
  Open route: the strengthened (beta-general, canonical-range)
  transport lemma moves offset-windowed coset data between
  consecutive rungs with exact drift and asymmetric loss -- a
  strictly one-step mechanism (anti-telescope: the guarded
  same-offset recursion has depth one) whose floor's ceiling
  D_k/D_{k-1} is census-exact at the seven recorded pairs
  (denominator rigidity, scoped); the scalar (beta-erased)
  forms are dead by exact bricks; sign, beta, and phase transport
  in closed form; the consumer attachment owes five separate
  clauses (ANCHOR-ID, SIDE, GUARD-COVER, DOMINANCE,
  POSITION/COHERENCE). The drifted-family identification is exact
  (fan modes, ladder-exponent drifts, no certificate input); its
  missing quantitative input IS L568's (MISSING) windowed coset
  minimum at the predecessor conductor (the 3-power twist removes
  the discrete log); four workshop scalar interfaces are dead by
  exact witnesses.
  Tier-0 lead material; nothing here is a claim of record.
tags: []
sources: []
status: open
created: 2026-07-26T07:37:13Z
updated: 2026-07-31T02:24:18Z
---

# g2_divergence/L419_coset_minimum_reduction/routes/transport_window_induction

[[g2_divergence/L419_coset_minimum_reduction/routes/_index|..]]

[[g2_divergence/L419_coset_minimum_reduction/routes/transport_window_induction/evidence/_index|evidence/]]: Bounded route evidence for transport_window_induction: exact
conductor-step, descent-carry, Bezout-walk, anchored-floor,
anchor-zone, collapse-rung, prediction, and telescoped-loss
checks through (149,94), both signs; sigma_itinerary.json
carries the per-pair orientation crossings. The formerly
untested spine steps are covered by the sibling
ladder_step_closure evidence leg. loss_law.py carries the
loss-law reconciliation, guarded census, anti-telescope,
redundancy, and scanned-box rigidity/ratio checks;
denominator_census.py carries the exhaustive seven-pair
signed guard-admissible census (1,580,062 candidates, zero
improvements); floor_closed_form.py carries the exact
two-sheet window-floor closed form and brackets.
drifted_transport.py carries the drifted-family identification,
sign-split floors, and the four workshop kills; three_twist.py
carries the conductor congruence and the 3-twist form;
beta_reentry.py defines and exhausts the one-sided predecessor
inventory, quoted cap-relative (36 cells at the declared cap
32, sweep 8..40 checked; only the beta=0 emptiness is
cap-robust). Exact phase orders are certified in the
sibling ladder_step_closure phase_orders.py leg. Route
evidence only: no claim, tier, adoption, ranking, or missing
minimum bound.

***

**Status: open.** The door's first opener (the
transport-recursion induction, general form) made concrete, with two
independent derivations converging on the same mechanism.

**Verification status (candidate; frozen pin `d6730a83`, verifier report
commit `ef68d776`).** The fresh-context pass returned **refuted-as-stated**.
The four transport clauses; minimal floor; redundancy; dossier
reconciliation; anti-telescope; scalar brick; and guarded 0/7 obstruction all
survived attack. The undefined 36-cell consequence and the claimed-but-absent
phase-order check fell. The present evidence tree defines and exhausts the
one-sided beta-reentry inventory (quoted cap-relative; only the beta = 0
emptiness is cap-robust), while the sibling phase-order leg supplies
complete conductor, primality, order-minimality, and phase certificates. This
is author repair and asserts no verification tier.

**Postrepair verification status (candidate; frozen pin `cfc37e3c`, verifier
report commit `2d729e2a`).** The independent fresh-context pass returned
**refuted-as-stated** on the advertised reproduction scope, the whole-family
denominator ceiling, and the literal exact-exponent consequence — all three
repaired on this page (the scoped exhaustive census and the two-sheet closed
form below). The strengthened transport lemma, exact drift/asymmetric loss,
reconciliation, redundancy, guarded anti-telescope, cap-32 beta census,
structural degeneracies, and seven certificates survived that pass at their
stated finite scopes. The scoped census and prose repairs are author repairs
and assert no verification tier; re-verification is owed.

**Postrepair verification status — drifted package (candidate; frozen pin
`cfc37e3c`, verifier report commit `2d729e2a`).** The independent
fresh-context pass returned **refuted-as-stated** on the separate displayed
turn equality and its claimed checker coverage — both repaired on this page
(the corrected turn display in the 3-power-twist paragraph, and
`evidence/three_twist.py` extended to check the separate equality at every
turn before the combined carry). The drifted-family identification,
no-certificate drift, conditional actual-μ floors, corrected combined
3-power low-window form, identification of L568's missing quantitative
input, and four workshop kills survived that pass at their stated scopes.
The corrected separate equality and coverage check are author repairs and
assert no verification tier; re-verification is owed.

**Dependency fence.** L419 is refuted context, not a premise. L337 and L568
name the coordinate/settings rows; the displayed algebra is re-derived here.
L580 is not consumed. Under a reading that treats L580 as a load-bearing
premise, the dependency check remains unsatisfied at its live tier.

**Mechanism.** Write rung k's conductor step exactly: with
(a, c) = (A_k - A_{k-1}, K_k - K_{k-1}) and e' := 2^a - 3^c, the signed
errors e_k = 2^{A_k} - 3^{K_k} satisfy the step identity
**e_k = 2^a e_{k-1} + 3^{K_{k-1}} e'** (author-recorded: exact at all
eight consecutive certified rung pairs, with gcd(D_k, D_{k-1}) = 1 and
gcd(e', D_{k-1}) = 1 throughout). Two equivalent readings of the same
descent follow, each author-verified in exact integers at every
computable rung pair, both signs:

- **Descent integer.** For y representing the family member at offset
  t >= 0 at rung k, S := (y D_{k-1} - sigma 2^t)/e_k is an exact
  integer with S ≡ -sigma 3^{-K_{k-1}} e'^{-1} 2^t (mod D_{k-1}) --
  same offset, index shifted by -K_{k-1}, basis twisted by e' -- and
  |S| <= (y D_{k-1} + 2^t)/D_k with S never 0.
- **Bezout ledger.** The late-window quotients s_t in
  b_t 3^{K-beta} D_{k-1} = sigma 2^{A-t} + s_t D_k themselves run the
  digit recurrence at conductor D_{k-1}, so
  b_t = (s_t D_k + sigma 2^{A-t})/(3^{K-beta} D_{k-1}) exactly: the
  windowed problem renormalizes onto the family one rung down
  (observed: the s-walk at rung (27,17) passes through
  13^{-1} and -13^{-1} mod 7153, the transported cosets of (19,12)).

**The induction inequality — local, and exactly one step.** For any
window [0, T] with 2^T < D_k,
M_k(±, [0,T]) >= (M'_{k-1}([0,T]) D_k - 2^T)/D_{k-1}, where M'_{k-1} is
the minimum of the **exact transported carries** on the same offsets
with sign, beta, phase, and index retained (the strengthened lemma's B
below). It does not licence substitution of the previous rung's
pinned-window head minimum — killed by the first permanent brick below.
On the minus sign the one-step transport is exact up to the drift term:
the normalized per-step loss is at most 3^beta 2^{t_+}/(D_k D_{k-1})
(clause 4 below), and the observed slack is ≈ 2^T at every tested rung
pair — a one-step statement; no cross-rung invariant is asserted. And
the inequality does not iterate:

**Anti-telescope (guard monotonicity; author-recorded, candidate
proof).** The transport preserves the offset index — the carry at
offset t is [g 2^t]_{D_{k-1}} at the same t — so a second,
index-preserving application at rung k-1 carries its own guard
3^{beta'} 2^t < D_{k-1} over the same offsets, hence requires
2^T < D_{k-1}. Increasing beta' or the transported phase only enlarges
the witness, so no bookkeeping choice relaxes this. Consequently:

- the recursion admits a j-th step only when 2^T < D_{k-j+1};
- at the natural window T = floor(log2 D_k) the second step is already
  unguarded whenever the conductor sequence at least doubles, since
  2^floor(log2 D_k) > D_k/2 >= D_{k-1};
- iterated to the anchor the recursion reaches only offsets
  t < log2 D_anchor.

On the recorded spine the guarded descent depth at the natural window
is zero at all seven non-seed pairs (conductor bit lengths
1, 3, 4, 13, 23, 41, 59, 76, 143; natural windows
0, 2, 3, 12, 22, 40, 58, 75, 142), and a window telescopes to the
smallest non-unit spine conductor 5 only for T <= 2. The guarded
same-offset transport is therefore a strictly one-step mechanism, by
conductor growth alone — independently of representability, phase,
membership, orientation, and beta. Scope: the kill binds the
index-preserving recursion, whose hypotheses the argument names; an
iteration that re-indexes the transported carry to a shifted offset is
a different object outside these hypotheses, and owes its own family
identification (the POSITION/COHERENCE clause of the consolidated
price below) together with whatever drift the re-indexing accumulates.
This brick is the general form of the anchored-Zone-I brick below,
which records the same conclusion as a seven-pair census.

**Unconditional base (anchored-window floors).** With D = |2^A - 3^K|,
D' the previous conductor, states b_t of the digit recurrence: outside
one predicted degenerate cell, b_t >= (D - 3^beta)/(2^t D') and
b_t >= (D - 2^{A-t})/(3^{K-beta} D') -- elementary two-line size
forcing from the conductor relation, author-recorded with zero
violations across computed rungs (both signs, T up to 128) and TIGHT:
at rung (19,12), beta = 12, minus sign, the window minimum
549 = (7153 - 2^4)/13 attains the floor at s = 1. The floors are kin
to [[wall/wallb/d1/L260_schedule_rigidity/_index|L260]]'s T3 floor
(tier 2) read in coset coordinates; they cover the anchored window
[0, A], not the period bulk (see
[[g2_divergence/L419_coset_minimum_reduction/leads/window_zone_localization/_index|window_zone_localization]]).


**Rung convention.** The non-unit conductor census and the recursion spine are
different nine-element lists.  Through (149,94), the census is
(5,3),(8,5),(11,7),(19,12),(27,17),(46,29),(65,41),(84,53),(149,94), whereas
the transport spine is
(3,2),(5,3),(8,5),(19,12),(27,17),(46,29),(65,41),(84,53),(149,94).
The spine keeps the unit anchor (3,2), omits the lower intermediate (11,7),
and is the list carrying the step-error sequence.  Every statement below uses
the spine.

**Exact descent lemma and its price.** For a consecutive spine pair, put
e_j=2^A_j-3^K_j, D_j=|e_j|, a=A_k-A_(k-1), c=K_k-K_(k-1), and
e'=2^a-3^c.  Assume D_(k-1)>1 is odd and
gcd(D_k,D_(k-1))=gcd(e',D_(k-1))=1.  If 1<=y<D_k represents
y D_(k-1) = sigma 2^t mod D_k, then

    S=(y D_(k-1)-sigma 2^t)/e_k

is an integer,

    S = -sigma 3^(-K_(k-1)) (e')^(-1) 2^t  (mod D_(k-1)),
    0 < |S| <= (y D_(k-1)+2^t)/D_k.

The step identity proves the congruence after reduction modulo D_(k-1), and
oddness excludes S=0.  The upper bound is only the triangle inequality (an
equality for sigma=-1); it supplies no repulsion.  Thus the lemma is exact
finite-step transport, not the missing quantitative minimum bound.

**Strengthened transport lemma (beta-general, canonical range; rung:
candidate proof).** Four verified strengthenings of the displayed descent,
under the explicit hypotheses A > A_p >= 0, K > K_p >= 0; D, D_p > 1;
gcd(D_p, 6) = 1; gcd(D, D_p) = gcd(e', D_p) = 1; and gcd(D, 6) = 1 (which
the canonical section genuinely needs, automatic from A, K >= 1):

1. **The 3^beta generalization** — formerly this card's named open item.
   With y_t = [sigma 3^beta D_p^{-1} 2^t]_D under the one-sided lift
   3^beta 2^t < D, and s_t = (y_t D_p - sigma 3^beta 2^t)/D, the
   congruence becomes s_t ≡ -sigma eps 3^{beta-K_p} (e')^{-1} 2^t
   (mod D_p), eps = sgn(2^A - 3^K).
2. **Canonical range** (the load-bearing improvement):
   1 <= s_t <= D_p - 1, replacing the triangle-inequality bound — s_t is
   literally the canonical representative at D_p, so s_t = [g 2^t]_{D_p}
   and the coset reading is available (a prime factor >= 5 of D_p cannot
   divide 3^beta 2^t).
3. **Exact drift identity**, replacing "slack ~ 2^T":
   y_t/D = s_t/D_p + sigma 3^beta 2^t/(D D_p).
4. **Asymmetric bounds** — the plus side loses nothing:
   M(+1) >= ceil((D B + 3^beta 2^{t_-})/D_p) and
   M(-1) >= max(1, ceil((D B - 3^beta 2^{t_+})/D_p)), so the minus side's
   normalized loss is at most 3^beta 2^{t_+}/(D D_p).

Runnable check (all four clauses plus the 228 + 228 spine cell census):
`math/g2_divergence/L568_coset_minimum_reduction/leads/ladder_step_closure/evidence/main.py`
(exit 0 = green). The previously recorded evidence discrepancy — the
ladder omitting spine rung (5,3) — is closed by that census, which covers
the (3,2)-(5,3) and (5,3)-(8,5) steps. The reported beta = 0 phases
(3, 11, 1686, 1001113, 9365962583, 1507584097278761,
1146192361748037144726) are minimal because all seven periods are the
exact multiplicative orders of 2. The runnable certificate is the sibling
`math/g2_divergence/L568_coset_minimum_reduction/leads/ladder_step_closure/evidence/phase_orders.py`:
it factors each conductor, proves every factor prime by complete trial
division, combines local orders prime-by-prime, runs nontrivial cofactor tests,
and verifies each phase up to the recorded sign. This route's probe driver
checks only `2^period ≡ 1` and is not represented as the minimality check.

**Minimal hypotheses of the range and bound clauses (author-recorded,
candidate proof).** Clauses 2 and 4 do not use the conductor step
identity. Let D > 1, z > 1 with gcd(z, D) = 1, 0 < u < D with u not a
multiple of z, and let y in (0, D) satisfy y z ≡ sigma u (mod D). Then
s := (y z - sigma u)/D is an integer with 1 <= s <= z - 1, so
y >= (D + u)/z at sigma = +1 and y >= (D - u)/z at sigma = -1. Proof:
integrality is the congruence; for sigma = +1, -D < yz - u < Dz gives
-1 < s < z, and s = 0 forces z | u; for sigma = -1, s > 0 and
yz + u <= (D-1)(z+1) < D(z+1) give s <= z, and s = z forces z | u.
Clauses 2 and 4 are the case z = D_p, u = 3^beta 2^t, where z | u is
impossible by gcd(D_p, 6) = 1 and D_p > 1. The step identity, e', and
gcd(e', D_p) = 1 enter only in clause 1's closed form for the residue.

**One listed hypothesis is redundant (author-recorded, candidate
proof).** gcd(e', D_p) = 1 follows from gcd(D, D_p) = 1: if a prime
p | D_p divided e', then p | 2^a e_p and p | 3^{K_p} e', so the step
identity gives p | e, i.e. p | gcd(D, D_p). It is retained in the
hypothesis list only as a reader's convenience and must not be priced
as an assumption.

**Reconciliation with the rung-transfer dossier (author-recorded,
candidate proof).** In the coordinates of
[[g2_divergence/L568_coset_minimum_reduction/leads/rung_transfer_break/_index|rung_transfer_break]],
the raw carry here is exactly the dossier's s_t = r_t + lambda_t D_p
(Euclidean decomposition at D_p), and clause 2 reads: the guard
3^beta 2^t < D forces lambda_t = 0. The dossier's (LIFT) witness and
the unguarded half of its (COLL) pair sit at t = 9 with 2^9 = 512 > 13,
outside the guard — they kill only the period-reduced (lift-discarding)
form, which the strengthened lemma never uses. The guarded half of
(COLL) has (y, s, r, lambda) = (3, 1, 1, 0), as clause 2 requires. The
(CHAIN) witness is guarded with (y, s, r, lambda) = (5, 2, 2, 0) and s
even: inside the guard the surviving kill is head-membership — a
canonical transported carry need not be an odd least-chain head — and
the dossier's exact 200000-offset census (zero transported-carry
membership in either previous-sign pinned window at (46,29)->(65,41)
and (65,41)->(84,53), recorded there) shows the membership interface is
dead as data, not merely unproved. Witness instantiations:
`evidence/loss_law.py`.

**The drifted-family identification (the workshop package;
author-recorded, candidate proof; floors conditional on the drifted
minimum).** The strengthened lemma's transported carry is the
predecessor's OWN hover element at a computable drifted offset — the
exact drifted-family identification whose absence the scalar bricks
below price. In fan notation r, v = (A_p, K_p), u = current − v, under
|det(v,r)| = |det(v,u)| = 1, D_p > 1, current = v + u: on a straight
step (u = r + n·v) the guarded carry equals the predecessor family
member [σ' 3^{β'} D_pp^{−1} 2^{t−Δ}]_{D_p} with σ' = −σεη, β' = β,
Δ = (n+1)A_p; at a turn (u + r = m·v), σ' = σεη, β' = β + S,
Δ = A_p + a — the transport-shift law of
[[g2_divergence/L568_coset_minimum_reduction/leads/ladder_step_closure/_index|ladder_step_closure]]
with the offset drift made explicit. The drift needs no step-closure
certificate: at a turn Δ = A_p + a = A_current identically, and on a
straight step Δ = (n+1)A_p with n = 0 at every recorded straight pair,
so Δ = A_p. Modes and drifts on the seven recorded pairs:
straight/turn/straight/straight/turn/turn/straight and
Δ = 5, 19, 19, 27, 65, 84, 84. Verified at all 718 guarded
(pair, sign, offset) cells, both signs, at β = 0 — the β-shift law is
the sibling lead's, already filed in closed form
(`evidence/drifted_transport.py`, exit 0 = green, RESULT PASS; its
scratch-copy mutation audit kills a planted drift-off-by-one at the
named check).

For the actual drifted minimum μ = min_{t<N} s_t the sign-split floors
are exact bookkeeping: M_+ ≥ ⌈(Dμ+1)/D_p⌉ and
M_− ≥ max(1, ⌈(Dμ−2^{N−1})/D_p⌉), verified on all 704 nontrivial
windows (N = 2..bitlength D, both signs, seven pairs); the minus sheet
realizes y = 1 TIGHTLY at (5,3)→(8,5), t = 3 (y = s = μ = 1) — the
twin's cycle shadow. The package is twin-stable as an unordered pair
and cannot purchase the consumer's +1 orientation per step; everything
is proved GIVEN μ, and μ is exactly what the package does not control.

**The 3-power twist: the drifted window is the SAME low window, and the
missing input is L568's (MISSING) bound.** The conductor congruence
2^{A_p} ≡ 3^{K_p} (mod D_p) — definitional — removes the discrete
logarithm from the drift outright: on a straight step
2^{−Δ} ≡ 3^{−(n+1)K_p}, so s_t = [σ'·3^{−(n+1)K_p}·D_pp^{−1}·2^t]_{D_p}
with the 2-offset unshifted; at a turn 2^{−Δ} ≡ 3^{−(m+1)K_p}·2^R, a
short positive shift by R = A_pp (5, 27, 46 on this ladder), never
period-deep. Here u + r = m·v gives Δ = A_p + a = (m+1)A_p − R,
and the conductor congruence gives the display — multiplied
through it is 2^{(m+1)A_p} ≡ 3^{(m+1)K_p}, the congruence raised
to the (m+1)-st power. The separate transport shift is
β' = β + S, so the combined carry has 3-exponent
β + S − (m+1)K_p: the S-factor occurs exactly once, in the shift,
never in the drift. The separate turn equality is checked at all
three turns and the combined carry at all 718 guarded cells at
input β = 0 (the displayed algebra carries general β); at the
telescope cell
below the 3-twist and the 2^1686-phase presentation name the same
element, 450 (`evidence/three_twist.py`, exit 0 = green, RESULT PASS;
its scratch-copy mutation audit kills a planted twist erasure at the
named check). A pure-2-phase normal form does import a discrete log
(the erased-phase presentation's 1686), but that normal form is
optional — so no factoring wall stands in any drift-corrected window
statement. With the window in the low range, the package's missing
quantitative input is exactly a lower bound for
min_{t<N} [σ'·3^β·D_pp^{−1}·2^{t+shift}]_{D_p} — a windowed ⟨2⟩-coset
minimum at the predecessor conductor, shift bounded by a ladder
exponent: [[g2_divergence/L568_coset_minimum_reduction/_index|L568]]'s
(MISSING) clause verbatim (*"the bound itself — no row here or in the
source registry lower-bounds any windowed coset minimum"*). The
identification prices that bound's consumers honestly: closing
(MISSING) closes this package's Zone-II gap, and does NOT yield TIF*
through the tape bands — the family-uniform band-forcing route is dead
([[spine_potential/L527_g1_tower_kill/leads/tape_weld_dichotomy/_index|tape_weld_dichotomy]]'s
band-run kill): the same bound, two consumers, opposite verdicts.

**Permanent bricks (both exact; walling-grade obstructions).**

- **The beta = 0 same-window scalar recurrence is FALSE.** At
  (19,12)->(27,17), sigma = -1, window [0,12]:
  33363*7153 + 2^4 = 47*5077565, so the transported minimum is 47 while
  the ordinary predecessor minimum over both signs is 549; substituting
  549 asserts max(1, ceil((5077565*549 - 2^12)/7153)) = 389708 > 33363 =
  M_k. Four same-sign and two twin-paired exact failures across the bed.
  The counterexample kills the scalar-substitution interface, not the
  lemma: the lemma's own bound with B = 47 holds on all 14 sign rows.
- **An anchored beta = 0 Zone-I lemma cannot telescope.** At a nonseed pair,
  fix the cap-selected window
  `T = min(32, bitlength(D)-1, bitlength(D_p)-1)`. A one-sided predecessor
  representation is a tuple `(sigma,beta,sigma',beta',q)`, with
  `sigma,sigma' in {+1,-1}` and `beta,beta',q` nonnegative integers, satisfying
  `3^beta 2^T < D`, `3^beta' 2^(q+T) < D_p`, and
  `-sigma eps 3^(beta-K_p) (e')^(-1) =
  sigma' 3^beta' D_pp^(-1) 2^q (mod D_p)` — e' the signed step error
  2^a - 3^c of the current step and D_pp the rung-two-back conductor
  |e_{k-2}|, both from the Mechanism block's step identity. The exhaustive
  `evidence/beta_reentry.py` inventory has no cell with current `beta=0` at
  any of the seven pairs. Across every guard-admissible current beta at the
  declared cap 32, its pair counts are `(2,0,0,0,0,0,34)`: 36 cells at the
  first and last pairs, none at the five middle pairs. The count is quoted
  cap-relative, never bare (the same discipline as the K1 census below):
  sweeping the cap over 8..40 moves the total from 74 to 26, and at caps 8
  and 12 the middle pair (27,17)->(46,29) carries 8 and 4 cells — the leg
  checks the sweep. What is cap-robust — zero current-`beta=0` cells at
  every cap tested — is exactly what the conclusion consumes. Both
  inhabited pairs are structural degeneracies, not re-entry phenomena:
  (5,3)->(8,5) sits on the degenerate seed conductor D_pp = 1 (e' = -1),
  and at (84,53)->(149,94) the step (65,41) IS the rung two back, so
  e' = +D_pp identically and (with eps = +1) every in-guard solution has
  sigma' = -sigma, q = 0, beta' = beta - 53: the 34 cells are 17
  guard-admissible betas times two signs of one beta-independent identity
  (the leg checks these shapes). The inventory therefore exhibits zero
  substantive beta-re-entry. Thus **beta is a state variable**, neither a
  universal repair nor a universal obstruction.

**Workshop kills — four more exact obstruction records
(author-recorded; witnesses re-verified in
`evidence/drifted_transport.py`).**

- **Naive anchored recursion (pinned-for-drifted substitution) is
  FALSE.** Replacing the actual drifted carry minimum μ in the
  sign-split one-step floor by the pinned same-offset predecessor
  minimum is false at six of seven pairs — ≥ 327 of 704 guarded cells
  under the recorded phase representatives. The count is
  representative-dependent (the retained sheet orientation is read off
  declared erased-phase exponents — discrete logs at conductors up to
  |2^84 − 3^53| — and the un-phased τ = +1 convention returns 435/704
  with a six-pair failing set of which five coincide), so both the count
  and the failing-pair set are convention-dependent and the census is
  quoted only as ≥ 327/704, never bare. The kill is intrinsic: witness (19,12)→(27,17), σ = −1, N = 2 —
  true minimum 319,433, pinned predecessor minimum 2,201, conservative
  floor 1,562,382 > 319,433 (asserted sign-split bound 1,562,383) —
  reproduced field-for-field under either orientation convention, and
  under the other convention the floor only rises (μ_pinned = 2,751).
  Reopen only with the exact drifted-family identification above;
  scalar substitution is permanently dead.
- **Same-offset return is FALSE.** At (8,5)→(19,12), σ = +1, t = 0 the
  carry is 4 (mod 13) while the two pinned same-offset sheet values are
  {5, 8}. The return is at a drifted coordinate, never the same
  coordinate. Reopen only by retaining the drift.
- **The canonical two-step telescope is dead — on range admissibility,
  not on the discrete log.** At (19,12)→(27,17), σ = −1, t = 0 the
  first carry is 450; the pure-2-phase reading of its predecessor
  coordinate is the canonical exponent 1686 in the 2-orbit mod 7153
  (order 1705), and the next raw carry q = (450·13 − 2^1686)/7153 is
  integral, negative, of absolute bitlength 1674 — not a canonical
  state in 1..12. The precise cause: the second step's range hypothesis
  2^{t'} < D_p is violated by the offset 1686; in the 3-twist reading
  the offset is low and the erased-phase witnesses show the discrete
  log is solvable at these conductors, so the obstruction is
  admissibility, not factoring. This folds into the
  anti-telescope/canonical-range brick above. The workshop's own
  differently normalized composite was not supplied; this entry claims
  identity only with the canonical-carry composite displayed here, and
  transcription is required before asserting identity with any other
  normalization.
- **Class-uniform finite-width repulsion is dead, prefix-surgery
  immune.** After any finite parity prefix and for any width W,
  demanding the read-prefix endpoint's own orbit parity for W steps and
  then its opposite preserves the prefix and writes exactly 0^W 1 on
  the inverse-cylinder tape (the
  [[spine_potential/L527_g1_tower_kill/leads/tape_bit_dictionary/_index|tape_bit_dictionary]]
  mechanism applied W times; its classical-contact embargo carries
  over). So no class-uniform fixed-width rule forces a nonzero aligned
  event. This is the transport-side form of
  [[g1_tower/L600_post_tape_universality/_index|L600]]'s finite-window
  obstruction, not a new escape from it — and it kills forcing uniform
  over all finite cylinders, NOT forcing restricted to the unresolved
  DIV* ∧ H1 tail class: the constructed words need not satisfy
  DIV* ∧ H1, and no executed check tests that they do. Reopen only with
  a non-finite-window input: the infinite tail, seed
  bitlength/non-uniformity, or a permitted archimedean comparison.

**Collapse-rung check.** At (149,94)<-(84,53), the displayed Bezout reading
survives: the residue of s_(t,beta) modulo D_(k-1) is beta-independent, and at
beta=K the quotient lies in (0,D_(k-1)) and follows the borrow recurrence for
both signs throughout the anchored interval.  The beta-shift is now defined
and proved in closed form (the sibling lead's transport-shift law:
beta' = beta + S at a turn, beta' = beta on a straight step, with
sigma' = +/- sigma eps eta by mode — see
[[g2_divergence/L568_coset_minimum_reduction/leads/ladder_step_closure/_index|ladder_step_closure]]);
no survival statement stronger than that closed form is inferred.

**The 3-exponent budget re-opens at (149,94).** At this conductor the order of
3 in (Z/D)^*/<2> is exactly 2: 343 divides D, ord_343(2)=147, and
3^147=-1 mod 343 show 3 not in <2>, while 9 is a checked power of 2 modulo D.
Consequently the family has two <2>-classes per sign, indexed by the
3-exponent modulo 2.  The route is not killed -- its pinned shape permits an
index -- but every future transport landing at this conductor must carry that
bit rather than absorb it into an anchor translation.

**Executed first increment and remaining problem.** The descent congruence
and nonzero size statement are proved above, and the displayed Bezout walk
survives the (149,94) collapse rung for both signs.  The same computation
finds the first genuine 3-index, so index-free closure is capped rather
than smoothed over.  The beta-shift is now defined and proved (the
closed-form transport shift on
[[g2_divergence/L568_coset_minimum_reduction/leads/ladder_step_closure/_index|ladder_step_closure]]),
and the scalar (beta-erased) forms of the induction are dead by the
permanent bricks above.  Still open: identify the wall-relevant offset
anchors rather than generic windows; and prove a quantitative lower bound
at those anchors — one the guarded recursion cannot supply by iteration
(the anti-telescope above).  No 18-cell prediction table is claimed until
those anchors and the amplification loss are fixed.

**Denominator census — the seven recorded pairs, exhaustively
(author-recorded; candidate theorem-by-computation).** By the
minimal-hypothesis floor above, the bound is available for every
denominator z representing the same coset, i.e. for every
z_{i,j} = [±3^i 2^j D_p]_D with shifted witness 3^i 2^{t+j} — and
the strict guard 3^i 2^{t+j} < D makes that exponent domain finite
at every fixed (pair, sign, offset). Exhausting both multiplier
signs and every admissible i, j >= 0 gives 1,580,062 candidate
bounds; maximizing the legitimate bound at each offset and
minimizing over the window produces zero aggregate improvements in
all fourteen recorded (pair, sign) cells. No endpoint-only binder
law follows: at (5,3)->(8,5) on the plus sheet, multiplier 3 is
guard-admissible, gives z = [3*5]_13 = 2, raises the t = 0 bound
from 3 to 8 (= y_0, tight), and leaves the aggregate at 3, attained
only at the interior offset t = 1; across the three shallow pairs
the optimized binder sits at the endpoint t = T uniquely on the
minus sheet, while on the plus sheet the argmin is an interval —
excluding t = 0 at (5,3)->(8,5), containing it non-uniquely at
(8,5)->(19,12) (t in {0,...,3}) and (19,12)->(27,17)
(t in {0,...,10}). At the three shallow pairs smaller representatives do
exist — 2, 2, 283 at (5,3)->(8,5), (8,5)->(19,12),
(19,12)->(27,17) — but they demand witnesses of bit length 5,
1337, 649 against conductor bit lengths 4, 13, 23 and are
forbidden by the guard. Thus, at these seven pairs and for this
minimal-hypothesis floor, no representing denominator in the
displayed family improves the aggregate natural-window floor over
z = D_p; "shrink the transport denominator" is a dead improvement
direction at the recorded spine, with its obstruction recorded. No
statement about unrecorded rungs, all S-unit conductors, or a
different denominator mechanism is made. The earlier finite scan
(`evidence/loss_law.py`) does not settle this even at the recorded
pairs: its multiplier loop runs i = 0..30 while the strict guard
admits i up to 36, 47 and 89 at the three deepest pairs, so
admissible cells were omitted rather than merely under-advertised
— the exhaustive census replaces that scan for this statement, and
the scan is retained for its other finite checks. Runnable exact
census: `evidence/denominator_census.py` (exit 0 = green, sentinel
DENOMINATOR_CENSUS_PASS).

**Distance to the target, in exponents (author-recorded; exact
two-sheet closed form).** With T = floor(log2 D) the guarded
window floor is exact on each sheet and attained at an endpoint:
F_+ = ceil((D+1)/D_p) at t = 0, and F_- = ceil((D-2^T)/D_p) at
t = T, the max(1, ·) guard inert because D is odd, so 2^T < D
strictly. The integer brackets D <= D_p F_+ <= D + D_p and
D - 2^T <= D_p F_- < D - 2^T + D_p give, with
theta_k = log D_{k-1}/log D_k: log_D F_+ = 1 - theta_k +
O(D_p/(D log D)), and log_D F_- = 1 - theta_k -
log_D(D/(D - 2^T)) + O(D_p/((D - 2^T) log D)). So the exponent
1 - theta_k is a plus-sheet asymptotic, never an identity —
F_sigma·D_p = D is impossible on either sheet whenever D_p > 1,
since it would force D_p | D against gcd(D_p, D) = 1 — and the
minus sheet's deficit is exactly the 2^T-truncation term, not
o(1), which is why the minus cells sit visibly below the plus
cells. Reading bit-length ratios against log2 D_k:
floor 0.615 / 0.435 / 0.463 / 0.305 / 0.224 / 0.171 / 0.455 against
truth 0.769 / 0.826 / 0.878 / 0.915 / 0.934 / 0.934 / 0.951 at
(8,5)->(19,12) sigma=-1, (19,12)->(27,17) sigma=+1,
(27,17)->(46,29) sigma=+1, (46,29)->(65,41) sigma=+1,
(65,41)->(84,53) sigma=+1 and sigma=-1, (84,53)->(149,94) sigma=-1.
The deficit widens with depth — 0.154, 0.391, 0.415, 0.610, 0.711,
0.763 — before the (149,94) structural break returns it to 0.497. The
residual on this route is half an exponent and growing, not a constant
factor. Runnable check for the witness reconciliation, guarded census,
vacuity, anti-telescope depths, redundancy scan, and scanned-box
rigidity comparison: `evidence/loss_law.py` (exit 0 = green, sentinel
ROUTE_EVIDENCE_ALL_CHECKS_PASS); the exhaustive denominator census:
`evidence/denominator_census.py` (DENOMINATOR_CENSUS_PASS); the
two-sheet closed form: `evidence/floor_closed_form.py`
(FLOOR_CLOSED_FORM_PASS).

**Consolidated route price.** The route's residual obligations map onto
already-filed objects, no longer one-for-one: (1) the generic-offset phase
repulsion — the whole remaining quantitative load — is DL-POSITION on
[[g2_divergence/L419_coset_minimum_reduction/leads/dlog_avoidance_count/_index|dlog_avoidance_count]]
(now lane-restricted by the (PRUNE) sieve recorded there, and carrying its
Fourier fence); (2) the turn-quotient closure condition is dissolved
(false at the <2> level, unnecessary at the <2,3> level — the
ladder_step_closure sharpening); (3) beta-index transport is discharged in
closed form; (4) orientation attachment reduces to a parity count plus one
anchor-side bit (below); (5) the consumer-window weld is NOT one theorem:
the earlier reading here — that a single window-identification theorem
discharges both the consumer weld and DL-ANCHOR — does not survive the
rung-transfer break
([[g2_divergence/L568_coset_minimum_reduction/leads/rung_transfer_break/_index|rung_transfer_break]]).
The consumer attachment owes five separate clauses, none deletable:

- **ANCHOR-ID** — identify the consumer exponent window with the
  transported window, per prime ledger and per sign (this is DL-ANCHOR,
  unchanged).
- **SIDE** — one anchor-side bit selecting which transported orientation
  is the c = +1 consumer side (L568's BOTH SIGNS clause, tier 0).
- **GUARD-COVER** — prove 3^beta 2^t < D_k at every minimizer the
  recursion touches, or prove an unguarded theorem controlling the
  integer lift lambda_t. Not implied by ANCHOR-ID.
- **DOMINANCE** — the numerical comparison at those selected guarded
  minimizers; exact at all fourteen recorded cells, no theorem.
- **POSITION/COHERENCE** — DL-POSITION, plus identification of the
  step-specific transported beta/index/phase family with the next rung's
  consumable family. Summable numerical loss supplies no such
  identification.

Implication direction: relative to L568's missing windowed lower bound
the guarded transport and the dominance fragment are
**weaker-but-informative**, conditional on all five clauses — exact
transport, exact sieve, exact kills; no coset-minimum lower bound is
proved or implied. Relative to DL-ANCHOR + SIDE the dominance form is a
**separate obligation with no recorded implication in either direction**
— an inequality, an offset-set identification, and an orientation datum
are statements of three different types, and no filed theorem discharges
more than its own clause. The dominance form is twin-symmetric at every
recorded cell and so cannot supply the side bit. Read against the
previous wording, this route's residual price is larger, not smaller.

**Sign-site.** The +1 enters twice: D_k is the realizer denominator
|2^A - 3^K| (the +1's shadow), and the descent integer / Bezout ledger
is the carry of the digit-ledger identity -- the mechanism sits at the
digit recurrence and conductor arithmetic.

**Orientation (one anchor bit).** The walk's orientation after any run of
steps is sigma_k = sigma_anchor * prod_j f_j with f_j = +eps_j eta_j at a
turn and -eps_j eta_j on a straight step — closed-form bookkeeping, all
B-atoms in L146(IV)'s classification. The sigma-itinerary on the recorded
spine (`evidence/sigma_itinerary.json`): the transport crosses sides at 4
of 7 pairs — sign is a state variable of the walk, like beta and phase.
The oriented content of the attachment obligation is exactly one bit at
the anchor rung — which side the c = +1 consumer's geometry occupies —
and that bit is L568's BOTH SIGNS clause (tier 0); everything else is
proved bookkeeping. At the 21 (PRUNE)-dead pairs no re-entry can swap
sides, so re-entry events cannot silently re-anchor the orientation along
those stretches.

**Double-pricing fence (posing language).** Per L146(IV): this
instrument's genuine Archimedean bank is the residue-size floor B and the
canonical sections — magnitude data on residues, not recoverable from
exponents; sign is consumed against that bank at the ordered equality
y_t D_p - sigma 3^beta 2^t = D s_t. The Zone-I window 3^beta 2^t < D is,
after taking logs, a linear inequality in the exponent lattice (beta, t) —
tape-side data in Archimedean costume. A pose that counts the Zone-I
inequality as the Archimedean consumption double-prices the exponent
data; the genuine R side of this instrument is residue smallness in
anchored windows — DL-POSITION — never the window inequality.

**The guard is a theorem hypothesis, not a normalization.** Outside
3^beta 2^t < D_k the raw carry leaves the canonical range and the
integer lift lambda_t is nonzero — the minimal recorded witness is
(sigma, beta, t) = (+1, 0, 9) at (5,3)->(8,5), where 2^9 > 13 and
(y, s, r, lambda) = (1, -39, 1, -8). The guard is sufficient and not
necessary: unguarded cells with lambda = 0 exist (24 of 398 sampled
cells at (19,12)->(27,17), t in (22, 222)), so the correct reading is
"the guard forces lambda = 0", never "lambda = 0 exactly on the guarded
zone". A consumer proxy window must therefore buy guard coverage
explicitly or an unguarded lift theorem; the fixed 200000-offset window
of the rung-transfer dossier is outside the guard at every recorded
spine conductor — every recorded conductor is below 2^{149} while that
window reaches t = 199999.

**Fences.** Offset-windowed, per-prime, index-carrying,
chain-compatible by construction; no Fourier object, no
ride-termination Baker, no fixed-profile re-walk;
[[wall/wallb/d1/L261_cf_ladder/_index|L261]] (tier 2) consumed only
for the certified convergents.

**What would kill or cap it.** The window cap is real (the inequality
dies at 2^T ~ D_k); mid-period offsets are untouched; a rung with the order of 3 in (Z/D)*/<2> exceeding 1 re-opens the
3-exponent budget -- this occurs at (149,94), where the order is exactly
2; earlier computed rungs absorb the shift.  The displayed-Bezout law
survives the collapse rung, but any stronger beta-shift law remains
undefined and therefore unproved.
