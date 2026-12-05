---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/repetition_consumer
desc: |
  An eventual bound for the total closing count on even cells with
  conductor at least half of 2^A excludes every nontrivial positive
  cycle by repetition. The explicit implication has no finite remainder
  and uses no Diophantine approximation theorem; its phase input is open.
tags: []
sources: []
created: 2026-10-20T21:43:11Z
updated: 2026-12-05T10:34:48Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/repetition_consumer

***

This is an author-recorded conditional consumer for the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/_index|balanced
phase sketch]]. It proves no phase estimate. Its count includes every
word, including repetitions; a bound for primitive words alone does not
meet the hypotheses. All assertions below are elementary author arguments.

## Repetition preserves the actual integer

Put `Q=2^A`, `B=3^K` and `Delta=Q-B>0`. Direct composition gives

\[
 S(w^r)=S(w)\sum_{i=0}^{r-1}Q^iB^{r-1-i}
       =S(w)\frac{Q^r-B^r}{Q-B}.                         \tag{7}
\]

The quotient is an integer. If `Delta` divides `S(w)`, the repeated
word closes at the same positive integer. In particular its total cell
count is at least one. Repetition does not increase the number of
distinct rotations beyond the word's least period; that multiplicity is
not used here.

Write `t=Delta/Q`. The elementary Bernoulli inequality gives

\[
 (B/Q)^r=(1-t)^r\le\frac1{1+rt}.
\]

Indeed `(1-t)^(-r)=(1+t/(1-t))^r>=1+rt`. Thus `r>=Q/Delta`
ensures `Q^r-B^r>=Q^r/2`. An even `r` also makes the repeated length
even. The ratio `K/A` is preserved.

Every hypothetical nontrivial positive cycle has
`4/7<K/A<log_3(2)` by the entropy-strip argument in the balanced
sketch. Its repetitions stay in that strip. The trivial cycle has
ratio `1/2`, and a negative-conductor cell cannot enter this region by
repetition. Both fences are essential.

## An explicit sufficient estimate and threshold

Suppose there are specified constants `C>0`, an integer `d>=0`, an
integer `A_start>=1`, and `0<=eta<1/100` such that, for every even
`A>=A_start` and every `K` satisfying

\[
 4/7<K/A<\log_3 2,\qquad
 \Delta=2^A-3^K\ge2^{A-1},
\]

the actual signed sum in equation (3) of the balanced sketch satisfies

\[
 1+R_{A,K}\le C(A+K)^d2^{\eta A}.                       \tag{8}
\]

This is the unproved input, not an assumption of a claimed exclusion.
Let `epsilon=1/100-eta`, and choose an integer `b>=0` with
`2^(d+1) C<=2^b`. Define

\[
 A_* = \max\left\{A_{\rm start},16,
        \left\lceil(2d/\epsilon)^2\right\rceil,
        \left\lceil4b/\epsilon\right\rceil\right\}.       \tag{9}
\]

For `A>=A_*`, the proved entropy bound `N<2^(99A/100)` and exact
count identity give

\[
 H=\frac{N(1+R)}\Delta
   <2^{d+1}CA^d2^{-\epsilon A}
   \le2^{-\epsilon A/4}<1.                              \tag{10}
\]

Here `K<A`, and `log_2 A<=sqrt(A)` for `A>=16`: equality holds at
16, and the difference is increasing thereafter. The choices in (9)
give `d sqrt(A)<=epsilon A/2` and `b<=epsilon A/4`. They prove
the last inequality, including `d=0` or `b=0`.

Now let `(A_0,K_0)` be the cell of any hypothetical nontrivial positive
cycle, and set `Q_0=2^A_0`, `Delta_0=Q_0-3^K_0`. The explicit integer

\[
 r=2\max\left\{1,
       \left\lceil\frac{Q_0}{2\Delta_0}\right\rceil,
       \left\lceil\frac{A_*}{2A_0}\right\rceil\right\}     \tag{11}
\]

makes the repeated cell even, at least `A_*`, and deep enough for
(8). Equation (7) forces `H(rA_0,rK_0)>=1`, contradicting (10).
This covers the original cell regardless of its size. There is no
unexamined finite family in this implication.

The implication uses neither L328 nor a small-cycle theorem. The
balanced sketch's general width consumer remains an alternative with
its own qualified source dependence. A future estimate restricted to
primitive words, coprime cells, or words with repetitions removed cannot
use (11); such a restriction restores a separate uncovered obligation.

## What the reduction still owes

Conversely, L526 makes the total closing count `H` zero throughout this
nontrivial entropy strip. The exact identity then gives
`1+R=Delta H/binom(A,K)=0`, which satisfies (8). Thus, with the
author-recorded bridges above, the existence of an eventual estimate
of form (8) is equivalent to L526. It is not an easier intermediate
milestone.
[[theory/g0_cycles/L13571_phase_bound_equivalences/_index|L13571 (tier 0) has the equivalence on the whole strip and for a wider range]]:
for the same bound asked on every strip cell from a starting length
on, and not only on the even deep ones, with `C>=0` and
`0<=eta<=1-h_2(4/7)`, a range that contains `eta<1/100`. Its proof
is another one: on a deep strip cell one closing word already gives
`1+R>=Delta/binom(A,K)>2^((1-h_2(4/7))A-1)`.
A local estimate on the actual paired conditional labels
remains a distinct proposed supplier, whose hypotheses and total error
must imply (8) without discarding repeated words.

Equation (8), with its constants and range, is open. The reduction
makes its conductor regime simpler and removes the independent finite
remainder, but does not make the actual zero residue random. In
particular, repetitions may belong to very small structured parts of
the word law. An exceptional-set estimate that simply discards them
cannot close this argument.

The route's
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/evidence/_index|finite
evidence]] checks (7), the explicit multiplier, and the sign and
trivial-cycle controls. These finite checks support the identities;
the implication above rests on its proof and remains conditional on
(8).
