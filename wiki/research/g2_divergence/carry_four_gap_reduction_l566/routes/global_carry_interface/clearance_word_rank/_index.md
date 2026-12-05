---
name: research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/clearance_word_rank
desc: |
  A clearance-discounted ordered-word rank would exclude the H2 horn.
  Synchronization, periodic rational words and actual deep pd resets
  reject the opposite-triangular construction even with exact future
  clearance. A return-only or nonsynchronizing construction remains open.
tags: []
sources: []
created: 2026-10-21T21:23:19Z
updated: 2026-12-05T03:44:34Z
---

# research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/clearance_word_rank

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/_index|..]]

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/clearance_word_rank/evidence/_index|evidence/]]: Exact finite controls for rational-period digit counts, complete
multiplier embeddings, progression distributions, synchronization,
actual future clearance and explicit ordered-rank failures.

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/clearance_word_rank/synchronizing_obstruction|synchronizing_obstruction]]: Proof that bounded context replacement and exact constant-block
synchronization make multiplication costs incompatible with the
proposed deep-pd clearance rank. A separate specialization rejects
the universal depth-two guarded both-slope rank.

***

The target is the global CARRY face in the
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/_index|combined
sketch]]. The attempted supplier is a weakly decreasing rank on complete
positive binary words, with future depth clearance subtracted at its
terminal readout. It would give a bound at the cofinal shallow pd times
and therefore contradict divergence. The particular construction below
is impossible. Its obstruction also uses the **actual** future clearance;
replacing local annotations by that exact value does not repair it.

All proofs here are author-recorded by Plasma AI. They exclude a class
of sufficient certificates, not a divergent orbit or the CARRY face.

## The clearance consumer

Write `d(x)=v_2(x+1)` and

\[
 q(x)=\max_{s\ge0}\{3d(T^s x)-2s\}.
\]

The maximum is attained, and a time is pd exactly when `q(x)=3d(x)`;
[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577 supplies
these clearance and checkpoint interfaces at tier 0]]. Splitting the
maximum at its first term gives the exact identity

\[
 q(x)=\max(3d(x),q(Tx)-2).                         \tag{1}
\]

Use the three-state max-plus matrices of the
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/ordered_word_bounds/sparse_switching|both-slope
ordered-word construction]], namely

\[
 A_{\eta,0}=\begin{pmatrix}
 \alpha&a_\eta&b_\eta\\-\infty&1&c_\eta\\
 -\infty&-\infty&1
 \end{pmatrix},\qquad
 A_{\eta,1}=\begin{pmatrix}
 1&-\infty&-\infty\\d_\eta&1&-\infty\\
 e_\eta&f_\eta&\beta
 \end{pmatrix}.                                  \tag{2}
\]

Here `eta` is the previous bit, `alpha,beta>1`, and all displayed
coefficients are fixed rationals. A canonical low-to-high binary word
begins with a finite row `u_b`, each coordinate at least one, and its
remaining digits multiply (2). Let `v(x)` be the resulting row. Choose
fixed positive rational numbers `lambda_i` and put

\[
 R(x,q)=\max_i(v_i(x)-\lambda_i q),\qquad
 \lambda_* =\min_i\lambda_i.                     \tag{3}
\]

Each coordinate has a path of weight at least the word length `ell(x)`.
For constants depending only on the coefficients,

\[
 \ell(x)-\lambda_*q\le R(x,q)\le C\ell(x)+C_0.
                                                               \tag{4}
\]

If `R(Tx,q(Tx))<=R(x,q(x))` held for every `x>=2`, then at every
shallow pd time of an H2_V orbit,

\[
 \ell(T^t n)\le R(n,q(n))+3\lambda_*V.             \tag{5}
\]

This contradicts divergence. Thus the supplier would exclude all
`Div AND H2`, which is stronger than the CARRY face: it would need
neither NT, the SAT/DEEP split, nor the conditional CT exclusion.
The implication is valid, but the supplier is false.

## The construction fails with actual clearance

There are no coefficients of (2)--(3) for which the proposed inequality
holds on every positive input `x>=2`. The
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/clearance_word_rank/synchronizing_obstruction|proof]]
has three steps:

1. Normalized rows stay bounded and a sufficiently long zero block resets
   them exactly. Consequently the word reader has a fair-digit mean
   weight `c` and a bounded error when the incoming context is replaced.
2. For its fixed-context readout `G`, an inequality
   `G(b(a+1)-1)<=G(a)+K` on all even `a>=0`, with `b=3` or `b=9`,
   forces `c>=beta` and `K>=c log_2 b`. Periodic words of denominator
   a power of three give the first bound; averages over exact integer
   progressions give the second. No distribution theorem about an actual
   Collatz orbit is used.
3. For each positive odd mantissa `m`, sufficiently deep seeds
   `2^d m-1` and their next iterates are both actual pd states. The
   high-clearance terminal readout then forces the preceding inequality
   with `b=3` and `K=beta-3lambda_*`. This contradicts
   `K>=beta log_2 3>beta`.

The same proof rejects the two-state version obtained by removing the
middle state. It also rejects the corresponding *universal guarded-step*
SAT construction at every cap `B>=2`: its actual `110` segments force
`b=9`, `K=3beta`, whereas `log_2 9>3`. The guards are only finite
depth guards on those segments. A rank assumed only on whole-future
survivors is outside this conclusion.

The proof also tests a nonlinear repair. Replacing the three linear
penalties by any three finite nondecreasing functions of q still fails.
After normalizing their terminal vectors, a convergent subsequence
produces a fixed readout with multiplication cost at most beta, which
is again incompatible with step 2. Thus the obstruction does not
depend on choosing a linear clearance discount.

The elementary long-pd construction follows the method in
[[theory/g1_tower/L825_pd_return_local_charge_obstruction/_index|L825's
actual pd reset test]], whose first two proof sections are re-derived in
the linked proof. L825's obstruction for four additive statistics is
not used to exclude these ordered products.
[[theory/g2_divergence/L963_sparse_zero_slope_rank_obstruction/_index|L963's
zero-slope obstruction]] is likewise contextual: (2) is outside its
zero-ceiling hypothesis.

## Local annotation and return-only alternatives

Equation (1) permits a reset with `q=3d`,
`3d(Tx)<=q(Tx)<=3d+2`, or a strict carry with
`q>3d` and `q(Tx)=q+2`. Requiring decrease on every such locally legal
pair is stronger than using actual clearance. The obstruction above
therefore rejects both versions. An actual shallow pd checkpoint may
lie inside a very deep odd run; H2 never provides an all-depth cap.

Allowing an error `R(Tx,q(Tx))<=R(x,q(x))+epsilon` would remove the
strict one-step target. The same reset argument gives the necessary
cost

\[
 \varepsilon\ge\beta(\log_2 3-1)+3\lambda_*>0.     \tag{6}
\]

A fixed positive error accumulates with elapsed time, so (5) no longer
follows. To use this repair, one must prove that actual excursions
between shallow pd times repay their total positive error. Neither
the terminal clearance, which is bounded at those endpoints, nor the
upper Cesaro estimate from L785 proves that repayment. Equation (6)
is a cost of this supplier, not an obstruction to a different excursion
charge.

A rank compared only at successive shallow pd times avoids the deep
adjacent-reset test. No such rank or useful excursion repayment law is
constructed here. The exact pd return operation is nevertheless explicit.
If `tau(x)` is the least index maximizing
`3d(T^s x)-2s`, then

\[
 P(x)=T^{1+\tau(Tx)}x                              \tag{7}
\]

is the first pd state after x, with its time retained. Every index before
the least maximizing one has strictly smaller score and is defeated by
that later maximum; the maximizing index itself is pd. Formula (18) of
the proof bounds the finite search, so this operation needs no convergence
assumption. Iterating P enumerates all subsequent pd times, rather than
an unspecified subsequence that might miss H2's shallow times.

The first return among these states with `d<=V` is a partial operation;
H2 supplies its repeated existence on the target orbit. The score bound
for one pd jump does not bound the number or total cost of intervening
deep pd jumps. This is the exact unpaid part of the return-only repair.
Defining a rank as the supremum of all future checkpoint heights would
simply restate the original boundedness demand. A
nonsynchronizing word interpretation also lies outside the proof, but
it must supply its own coercivity, complete odd/even transport and
terminal bounds; the existence of an unbounded internal register is
not that construction.

## Post-mortem and remaining link

The universal ordered-word construction fails because its synchronization
links two incompatible costs. Normal periodic rational words force its
average digit weight to be at least its constant-one weight, while a long
actual pd reset demands that multiplication by three cost at most one
constant-one digit, less the positive clearance discount. Multiplication
increases binary length by `log_2 3` digits on average. This incompatibility
holds for all coefficients in (2), not merely a finite fitting range.

Raising both slopes, retaining the complete word and using exact future
clearance do not repair this supplier. A reopening must change a stated
hypothesis of the obstruction: for example a proved whole-future domain
restriction, a return-only comparison with an actual repayment theorem,
or a reader without bounded context replacement. The full CARRY link
and both fixed-orbit branch suppliers remain open. The
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/_index|combined
sketch]] retains their separate obligations and the conditional CT input.

The [[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/clearance_word_rank/evidence/_index|finite
controls]] test the exact rational-word counts, actual multiplier
embeddings, synchronization and pd witnesses. The infinite obstruction
rests on the written proof, not on that finite coverage.
