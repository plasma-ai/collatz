---
name: g2_divergence/L419_coset_minimum_reduction/routes/transport_window_induction
desc: |
  Open route: the transport-recursion induction in its
  general form -- the strengthened (beta-general, canonical-range)
  descent lemma moves offset-windowed coset minima between
  consecutive rungs with exact drift and asymmetric loss; the
  scalar (beta-erased) forms are dead by exact bricks; sign, beta,
  and phase transport in closed form; the residual price maps onto
  DL-POSITION + DL-ANCHOR plus one anchor-side bit.
  Tier-0 lead material; nothing here is a claim of record.
tags: []
sources: []
status: open
created: 2026-07-26T07:37:13Z
updated: 2026-07-30T02:44:30Z
---

# g2_divergence/L419_coset_minimum_reduction/routes/transport_window_induction

[[g2_divergence/L419_coset_minimum_reduction/routes/_index|..]]

[[g2_divergence/L419_coset_minimum_reduction/routes/transport_window_induction/evidence/_index|evidence/]]: Bounded route evidence for transport_window_induction: exact
conductor-step, descent-carry, Bezout-walk, anchored-floor,
anchor-zone, collapse-rung, prediction, and telescoped-loss
checks through (149,94), both signs; sigma_itinerary.json
carries the per-pair orientation crossings. The formerly
untested spine steps are covered by the sibling
ladder_step_closure evidence leg. Route evidence only: no
claim, tier, adoption, ranking, or missing minimum bound.

***

**Status: open.** The door's first opener (the
transport-recursion induction, general form) made concrete, with two
independent derivations converging on the same mechanism.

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

**The induction inequality.** For any window [0, T] with 2^T < D_k,
M_k(±, [0,T]) >= (M'_{k-1}([0,T]) D_k - 2^T)/D_{k-1}, where M' is the
transported member's windowed minimum one rung down. Author-recorded
sharpening: on the minus sign the transport is an equality up to
window fuzz (slack ≈ 2^T at every tested rung pair), so the normalized
minimum mu_k(T) := M_k(T)/D_k is a slowly varying invariant with
per-step additive loss 2^T/(D_k D_{k-1}) -- summable along the ladder.
Consequence if the lemma holds: for windows with 2^T <= theta D_k, the
offset-windowed family minimum at every rung collapses, with total
loss < 2^{T+1}/(D_j D_{j-1}), to ONE finite certified computation at
the first rung j whose scale exceeds the window -- computable by
modular powers past the factoring wall.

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
exact multiplicative orders of 2 (established by the order-minimality
check — prime-by-prime cofactor tests from the factored orders — not by
the probe driver, which only verifies 2^period ≡ 1).

**Permanent bricks (both exact; walling-grade obstructions).**

- **The beta = 0 same-window scalar recurrence is FALSE.** At
  (19,12)->(27,17), sigma = -1, window [0,12]:
  33363*7153 + 2^4 = 47*5077565, so the transported minimum is 47 while
  the ordinary predecessor minimum over both signs is 549; substituting
  549 asserts max(1, ceil((5077565*549 - 2^12)/7153)) = 389708 > 33363 =
  M_k. Four same-sign and two twin-paired exact failures across the bed.
  The counterexample kills the scalar-substitution interface, not the
  lemma: the lemma's own bound with B = 47 holds on all 14 sign rows.
- **An anchored beta = 0 Zone-I lemma cannot telescope.** 0/7 nonseed
  pairs admit any one-sided predecessor representation, exhausting both
  signs, every predecessor beta, and every phase with
  3^{beta'} 2^{r+T} < D_p. Beta-indexed re-entry exists (36 cells at 2 of
  7 pairs) but at none of the five middle pairs — so **beta is a state
  variable**, neither a universal repair nor a universal obstruction.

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
strong enough to telescope.  No 18-cell prediction table is claimed until
those anchors and the amplification loss are fixed.

**Consolidated route price.** The route's residual obligations map entirely
onto already-filed objects: (1) the generic-offset phase repulsion — the
whole remaining quantitative load — is DL-POSITION on
[[g2_divergence/L419_coset_minimum_reduction/leads/dlog_avoidance_count/_index|dlog_avoidance_count]]
(now lane-restricted by the (PRUNE) sieve recorded there, and carrying its
Fourier fence); (2) the turn-quotient closure condition is dissolved
(false at the <2> level, unnecessary at the <2,3> level — the
ladder_step_closure sharpening); (3) beta-index transport is discharged in
closed form; (4) orientation attachment reduces to a parity count plus one
anchor-side bit (below); (5) the consumer-window weld is the same species
as DL-ANCHOR (one window-identification theorem discharges both).
Implication direction: weaker-but-informative relative to the missing
generic-offset lower bound — exact transport, exact sieve, exact kills; no
coset-minimum lower bound is proved or implied.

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
