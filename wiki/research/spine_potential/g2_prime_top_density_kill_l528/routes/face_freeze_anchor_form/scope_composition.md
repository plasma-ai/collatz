---
name: research/spine_potential/g2_prime_top_density_kill_l528/routes/face_freeze_anchor_form/scope_composition
desc: |
  Exact DIV, CARRY, H2 and FLOOR interfaces. The face partition is
  logical; FLOOR leaves PF-H2-minus as the whole residual. H2 is a
  future-clearance condition, not its one-hop consequence. The signed
  AF density bound does not exclude the formal NT fence words.
tags: []
sources: []
created: 2026-10-21T10:08:55Z
updated: 2026-12-05T03:59:31Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/routes/face_freeze_anchor_form/scope_composition

This is an author-recorded composition of the
[[research/spine_potential/g2_prime_top_density_kill_l528/routes/face_freeze_anchor_form/_index|global
face freeze]]. It proves no orbit exclusion and confers no new tier.
The literal statements of the cited claims retain their own scopes.

## The sets and the implication directions

Fix the shortcut map on positive integers. Write `D` for divergence,
`H` for `exists V H2_V`, and `F` for convergence of the odd-point
reciprocal sum. For a fixed base `r`, put

\[
 A_r(N)=3^{O_r(N)}/2^N,\qquad
 CT=\exists r,W\ \exists^\infty N\ A_r(N)\leq2^W,
 \qquad NT=\neg CT.
\]

A change of fixed base multiplies the clock by a fixed positive
factor, so the existence of a width is independent of that base.
The same numerical width need not survive a change of base.
Define classes of positive integer orbits

\[
 \mathcal A=\{D\land CT\},\quad
 \mathcal A_H=\{D\land CT\land H\},\quad
 \mathcal C_H=\{D\land NT\land H\},\quad
 \mathcal B=\{D\land NT\land\neg F\}.
\]

Without using FLOOR, propositional logic gives

\[
 \{D\land H\}=\mathcal A_H\mathbin{\dot\cup}\mathcal C_H,
 \qquad
 L528\ \Longleftrightarrow
 (\mathcal A_H=\varnothing\ \land\ \mathcal C_H=\varnothing).       \tag{1}
\]

The tier-0 [[theory/g2_divergence/L393_exact_factorization/_index|L393]]
factorization instead concerns *all* divergent orbits. Its clause (b),
also supplied by the tier-1
[[theory/g2_divergence/div/L325_divclose_equivalence_package/_index|L325(e)]],
gives `D and CT => not F`, or `D and F => NT`. Thus its two kills are
`A=empty` and `B=empty`, and

\[
 FLOOR\ \Longleftrightarrow
 (\mathcal A=\varnothing\ \land\ \mathcal B=\varnothing).          \tag{2}
\]

The missing reverse in a proof **without FLOOR** is
`A=empty => B=empty`. It is not a missing reverse of (1).
Finite-cylinder realizability and a formal NT word do not refute this
implication about positive integer orbits, much less its global antecedent.
Likewise `A_H` is a restriction of `A`; strict inclusion is not proved.

L393(c)'s all-odd formal word witnesses NT and finite-prefix realizability.
Its multiplicative clock is `(3/2)^p`, so the reciprocal-clock series
`sum_(p>=0) (2/3)^p=3` converges. It is not a formal witness for the
divergent-series cell. The adaptive-greedy anchor word on
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/even_bank_ledger_cap/_index|the even-bank
ledger page]] does supply NT, H2 and a divergent ledger series, without
supplying any positive integer orbit. That page's stage-doubled word has
ledger sum below 108 and cannot replace it. L393(d)'s separate two-band
composition retains the open L535 weld as a hypothesis; none of (1)--(3)
uses that proposed reduction.

On the held ground, [[theory/spine_potential/L683_garcia_tal_floor/_index|L683]]
supplies FLOOR at tier 0 and L325(e) supplies its forward consequence at
tier 1. Hence

\[
 \mathcal A=\mathcal A_H=\mathcal B=\varnothing,
 \qquad \mathcal C_H=\{D\land H\}=\{D\land H\land NT\land F\}.    \tag{3}
\]

The [[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/_index|PF-H2-minus
exclusion]] is therefore the whole remaining L528 obligation, with the
tier-0 premise preserved. A direct H2-sensitive CT exclusion is an
alternative proof independent of FLOOR, not a second open half on (3).

## What the CARRY templates supply

The literal carrier of
[[theory/g2_divergence/L396_carry_deep_sat_reduction/_index|L396]] is `D and NT`,
without an H2 assumption. The conditional
[[theory/g2_divergence/L566_carry_four_gap_reduction/_index|L566]] template
likewise does not impose H2 in its statement. Each may be restricted to
`C_H`. Neither literal statement is already exactly that restriction.
L566 supplies conditional sufficiency, not an exhaustive list of methods.
[[theory/g2_divergence/L565_ks_mass_closing_composite/_index|L565]] is a
conditional cashing lemma with its own financing hypotheses, not a CT
exclusion or a definition of either face.

Inside `C_H`, the alternatives `sup_t d_t<infinity` and
`sup_t d_t=infinity` are exhaustive. Consequently the restricted SAT and
DEEP exclusions together would prove PF-H2-minus. They are one proposed
proof of the residual, not additional conjuncts required after it is proved.
The [[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/_index|global
CARRY interface]] owns these restrictions. SAT's global bound `B` is
different from H2's cofinal pd bound `V`. DEEP must keep the H2 hypothesis
when it uses this restriction. Positional density, small nonzero signed
lifts, eligible conductors and a common cofinal event family remain
separate supplier obligations.

## The full H2 datum and the one-hop consequence

At an actual qualifying pd time `p`, H2 supplies the whole future cone

\[
 d_{p+s}\leq V+2s/3\qquad(s\geq0).                              \tag{4}
\]

If `p_V(t)` is the last such time at or before `t`, then
`d_t<=V+2(t-p_V(t))/3`. In particular a depth `d_t>V` requires
age at least `ceil(3(d_t-V)/2)`. This is a separation bound, not an
event density or a bound on mantissas or signed lifts.

The tier-0 [[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577(E)]]
expresses H2 as cofinally many pd blocks with future clearance `Q<=5V`.
Its recursion

\[
 Q_i=\max\{0,3d_{i+1}-2g_i,
                  Q_{i+1}-2(d_{i+1}+g_i)\}
\]

implies `3d_(i+1)<=2g_i+5V` at those blocks. The latter inequality
alone neither bounds `Q_i` nor implies H2.

An exact formal countermodel takes `g_i=1` and alternating depths
`a_j,1`, where `a_j=j+2`. Let the large anchor be `R_j`, so
`R_(j+1)=R_j+a_j+3`. Its score is `B_j=3a_j-2R_j` and
`B_(j+1)-B_j=-2a_j-3`. The intervening depth-one anchor has score
`1-2R_j-2a_j`; the next large anchor exceeds it by `3a_j-4>0`.
Thus the large anchors are pd, the small ones are not, and the largest
future score after the large odd run comes from the next large anchor.
Its clearance is exactly

\[
 Q_j=3a_j-3,\qquad
 \min\{\hbox{pd depth in that block}\}
       =\lceil(3a_j-3)/5\rceil\longrightarrow\infty.
\]

The word has H1, not H2. Nevertheless every large-to-small hop obeys
`3<=2+5V` already for `V=1`. Its odd density tends to one, so it has
NT too. This is a formal word, not a divergent positive integer orbit;
it rejects replacing the clearance hypothesis by the one-hop inequality.

## Cofinality on one stream is not a common subsequence

The face route's boundary lemma preserves a fixed tame width on the
**full** anchor stream at a fixed base. It does not preserve tameness
on just the bounded-depth pd subsequence. Rebase an even seed to its
first anchor `r_0`: the initial odd count is zero, so a width `W` at
base zero becomes `W+r_0` at base `r_0`. This is consistent with
losslessness when the base is held fixed.

For a direct CT exclusion, the tier-0
[[theory/g2_divergence/div/L581_supercritical_count_escape/_index|L581]]
consumer uses one fixed base and width: infinitely many endpoints in
`T_W` force unbounded supercritical count along `T_(W+1)`.
An H2 cap must bound that count on the same sufficiently late tame
endpoints, or prove a common subsequence carrying both the unboundedness
and the cap. Cofinality of two unrelated sets supplies no intersection.
No such cap is established here; on (3), each tame set is already finite.

## Why the signed density pinch does not remove NT words

The tier-0 [[theory/wall/wallb/d1/L304_end_to_end_map/_index|L304]],
Theorem AF(ii), bounds the **signed** defect

\[
 \frac1{\log_2 3}-\frac ON
 \leq\frac{15(V-d_s)+24\eta_N}{24N\log_2 3},\qquad \eta_N\geq0.   \tag{5}
\]

It is not an absolute-value estimate or an upper bound on `O/N`.
Here is a stronger compatibility check. For any formal NT word with
finite depths and a nonempty pd set, put
`psi(t)=24 log_2 A_0(t)+15d_t`. Since `A_0(t)->infinity` and
`d_t>=0`, `psi(t)->infinity`; it attains a minimum on the pd set.
At such a minimum `s`, every later pd time `t=s+N` satisfies

\[
 15(d_t-d_s)\geq24(N-O\log_2 3).                                \tag{6}
\]

This is the formal shape of AF(i) already with zero correction.
Subtracting any nonnegative `24 eta_N` preserves it. At endpoints
`d_t<=V` it implies (5). This argument does not assign integer orbit
values or identify this minimum with L304's integer-potential anchor.
It shows that the one-sided inequalities supply no exclusion of these
formal NT words.

For the concrete `{P,Q}` fence, `P=B_3 B_4`, `Q=B_4 B_3`,
`B_m=10(110)^m`, each macroletter has length 25 and 16 odd symbols.
The exact comparison `3^16=43046721>33554432=2^25` makes the limiting
defect in (5) negative. This includes the candidate word on
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/repetition_length_rigidity/_index|repetition-length
rigidity]]. Its infinite repetition affordability and its positive
integer realizability remain unproved; AF(ii) resolves neither.
The protected L304 statement is consistent with this calculation.

The composition leaves two kinds of work distinct: proof of the full
fixed-integer PF-H2-minus exclusion, and optional independent-of-FLOOR
proofs with their stated common-subsequence obligations. Neither is
supplied by a one-hop condition or the signed density estimate.
