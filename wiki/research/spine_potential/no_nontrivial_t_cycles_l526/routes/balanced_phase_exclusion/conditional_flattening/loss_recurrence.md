---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/loss_recurrence
desc: |
  Complete balanced-tree accounting for quotient rounding, one-child
  norm bounds, two-child products and exceptional mass. Singleton
  factors retain their addresses; only a separate root run argument
  certifies the extreme fibers to have zero closing incidence.
tags: []
sources: []
created: 2026-10-20T23:19:32Z
updated: 2026-10-20T23:19:32Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/loss_recurrence

***

These author-recorded bookkeeping lemmas apply to the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/_index|central
flattening sketch]]. They distinguish actual inequalities rather than
inferring losses from tree depth. No unproved local gain is inserted.

## Rounding with its exact constant

For integer `x,y` and integer `W>=1`, write
`x=Wx0+r`, `y=Wy0+s`, with `0<=r,s<W`. Then

\[
 \lfloor(x+y)/W\rfloor=x_0+y_0+c,\qquad
 c={\bf1}_{r+s\ge W}.                                 \tag{1}
\]

This also holds for negative integers, using the floor convention.
For independent random variables, let `p_z` be the law of `x0+y0`
and split it as `p_z=p_(z,0)+p_(z,1)` by the actual carry. The law
of the true quotient is `rho_z=p_(z,0)+p_(z-1,1)`. For `q>1`,

\[
 \sum_z\rho_z^q
 \le2^{q-1}\sum_z(p_{z,0}^q+p_{z,1}^q)
 \le2^{q-1}\sum_zp_z^q.
\]

The same argument in the reverse direction gives

\[
 2^{-1/q'}\|p\|_q\le\|\rho\|_q
       \le2^{1/q'}\|p\|_q,\qquad q'=q/(q-1).           \tag{2}
\]

If one remainder is identically zero, there is no carry and the
comparison constant is exactly one. This is why the commissioned
window `W=8` at a `3+3` cut is exact, whereas `W=16` needs (1).
Keeping `(r,s,c)` gives an exact address pushforward and no rounding
error. Replacing it by (2) controls only a marginal norm.

## A legitimate one-child norm recurrence

Define, on the integer line,

\[
 F(L,k;\lambda,c,W)
  =\|\operatorname{law}(\lfloor(\lambda S(w)+c)/W\rfloor)\|_q,
\]

where `w` is uniform of length `L`, weight `k`, `lambda` is a
positive integer dilation, and `c` is an integer offset. At a cut
`L=a+b`, child weight `i`, choose integers `c_left+c_right=c`.
The two states are

\[
 (a,i;\lambda3^{k-i},c_{\rm left},W),\qquad
 (b,k-i;\lambda2^a,c_{\rm right},W),\qquad
 p_i=\frac{\binom ai\binom b{k-i}}{\binom Lk}.           \tag{3}
\]

Let `K_i=1` when both the second dilation and `c_right` are
divisible by `W`; otherwise one may use `K_i=2^(1/q')`.
The default split `c_left=c,c_right=0` retains the prefix offset
from L892. Suppose a local gain `g_i<=1` has
actually been proved for the rounded convolution relative to a
specified child `c(i)` in (3). Minkowski, (2), and that local estimate
then give

\[
 F(L,k;\lambda,c,W)
 \le\sum_i p_i K_i g_i F(c(i)).                         \tag{4}
\]

Without a proved gain set `g_i=1`; Young's inequality permits either
child, in particular the one with the smaller established bound.
A singleton law has norm one and its convolution is a translation;
choose the other child with gain one. No fiber is removed from (4).
When both factors are singleton, retain their sum and its address
exactly, with no smoothing claim.

Expanding (4) follows one selected descendant for each successive
mixture choice. Conditional weights multiply and sum to one over
these paths. A balanced tree has path length at most `ceil(log_2 L)`;
therefore rounding alone costs at most

\[
 2^{\lceil\log_2L\rceil/q'}\le(2L)^{1/q'}              \tag{5}
\]

in this particular recurrence. Its gains are the products on those
selected paths, not the products over both child trees. The other
child's norm enters Young's inequality only through its total mass
one. If proving a local gain requires a separate approximate
description of that other child, its error is not accounted for by
(5); it belongs in the two-child recurrence below.

All dilations, offsets and `W` remain in the state. An offset cannot
be removed before rounding merely because unrounded norms are
translation invariant. For a centered dilation `lambda0*T`, use
`lambda=2*lambda0`, `c=-3*lambda0*Delta`, and split the offset
as `c_left=-3 lambda0 3^(k-i) Delta_left` and
`c_right=-3 lambda0 2^a Delta_right`; their sum is the parent
centered offset. Changing to a child's own conductor or silently
reusing its undilated scale would invalidate (4). A source theorem
on a unit circle also needs a common support
normalization at the state where it is invoked. Its permitted circle
translations are used only to test its structural conclusion; they
are not changes to the literal arithmetic phase in the closing mask.

## Two-child products charge the whole tree

If a proposed bound instead has the multiplicative recurrence

\[
 E(L,k)=\sum_i p_i C(L,k,i)E(a,i)E(b,k-i),               \tag{6}
\]

its expansion is the expectation of the product of `C` over all
internal vertices, times all leaf bounds, under the uniform
fixed-weight word law. This follows by conditioning on the first
split and induction: the two child word laws are independent given
`i`, and the weights in (3) are their exact conditional probabilities.

For a complete tree with `L` one-bit leaves, there are `L-1`
internal vertices. If leaf bounds are one and every `C=2^c`, (6)
equals `2^(c(L-1))`. Its logarithmic loss is `c(L-1)`, not
`c log_2 L`. Convex mixture weights remove a separate fiber-count
factor but do not remove either child's loss.

If singleton states are stopped exactly, their coefficient is one
and their address remains in the parent. Formula (6) then expands
over the actual stopped tree. A new bound on the number or weight
of its nontrivial vertices is required before replacing `L-1` by
anything smaller. A statement about depth is insufficient.

## Exceptional mass and probability errors

Let a node's exceptional indices be `B_(L,k)`, of total conditional
probability `b0(L,k)=sum_(i in B) p_i`. Suppose every nonexceptional
child law is split into a retained submeasure and a rejected
submeasure of masses `1-b` and `b`. Declare a word rejected if its
node is exceptional or either child is rejected. Independence before
closure proves the exact recurrence

\[
 b(L,k)=b_0(L,k)+\sum_{i\notin B_{L,k}}p_i
  \bigl(b(a,i)+b(b,k-i)-b(a,i)b(b,k-i)\bigr).            \tag{7}
\]

The notation `b(b,k-i)` uses the right child's length `b`.
A more detailed profile partition has the same recurrence only if
its conditional child laws remain independent. For an arbitrary
joint restriction, replace `b_left*b_right` by the actual joint
rejection probability, or bound the union by `b_left+b_right`,
and retain those conditional laws in the state. In particular closure
conditioning does not preserve the product in (7). Singleton states
kept exactly have rejection mass zero; they do not acquire this
value merely because their probability is small.

Dropping the negative product in (7) and expanding gives the full-tree
union bound

\[
 b(A,K)\le\sum_{v\ \mathrm{internal}}\sum_k
 \frac{\binom{L_v}k\binom{A-L_v}{K-k}}{\binom AK}
        b_0(L_v,k),                                    \tag{8}
\]

with invalid binomial terms omitted. If the rule also depends on a
vertex's dilation, offset or position, retain that label inside `b0`; the
expectation over its full state replaces the inner sum. In particular
a uniform per-node upper error `epsilon` gives `(A-1)epsilon` on
the complete tree, capped by one, rather than a depth bound.

For normalized approximate probability laws, total variation obeys
the analogous inequality

\[
 e(L,k)\le\epsilon(L,k)+\sum_i p_i
       (e(a,i)+e(b,k-i)-e(a,i)e(b,k-i)),                 \tag{9}
\]

where `epsilon` is the local replacement error and the result is
capped by one. Couple each pair of child laws optimally: their
product matches with probability at least `(1-e_left)(1-e_right)`;
a deterministic address pushforward cannot increase mismatch. This
proves (9), with no smoothness assumption on the closing mask.

At the root, a rejected mass or event-probability error `b` costs at
most `Db` in `Q=D*Pr(D|S)`. To fit a bound `P(A,K)`, the
uncertified remainder must therefore be at most `P/D`. If a rejected
set contains even one whole word, its mass is at least `1/N`.
In the deep strip the common entropy bound gives

\[
 D/N>2^{A/100-1}.                                      \tag{10}
\]

For `P=C(A+K)^d2^(eta A)`, `eta<1/100`, this cannot be paid
eventually. An actual zero-avoidance proof can assign a set cost zero;
a small positive mass or an inverse theorem's retained-norm fraction
cannot. In particular repetitions are not an admissible discarded
class for the total-count consumer.

## Root singleton fibers have a separate zero certificate

For an even deep-strip cell, `K>A/2=a`. A singleton half-factor can
therefore occur only when one half is all ones. Suppose a word in
such a root fiber closed at a positive integer. Prefix integrality
from the common balanced route makes all its rotations actual integer
cycle points. Every such point obeys

\[
 x\le S_{\max}/D<2(3/2)^K<2^{3A/8+1}.                 \tag{11}
\]

The last bound is (2) in L889's proof. An all-ones run of length `a`
satisfies `x_a+1=3^a(x_0+1)/2^a`. Integrality forces
`2^a|(x_0+1)`, hence `x_0>=2^a-1`. For `A>=16`,

\[
 2^a-1\ge2^{a-1}\ge2^{3A/8+1},
\]

contradicting (11). Thus those root fibers have exactly zero closing
incidence, not merely small mass. This argument includes repeated
words. It is not an exclusion of arbitrary internal singleton
factors: a shorter constant block need not violate (11), and the
child is not itself assumed to close. Equations (4), (6), and (7)
still account for every such internal state.

The central rotation cover is another exact way to avoid requiring
root extreme-fiber estimates. Neither argument converts (5) into a
logarithmic loss for (6)-(9).

## The central repetition diagonal is retained exactly

When `A=2a` and `K=2k`, put `q0=2^a`, `b0=3^k` and
`N0=binom(a,k)`. The equal-half pairs `u=v` in the central fiber
have carry `(q0+b0)S(u)` and conductor
`D=(q0+b0)(q0-b0)`. They close exactly when `q0-b0` divides
`S(u)`. Thus the central functional has the exact decomposition

\[
 Q_c=\frac{q_0+b_0}{N_0}Q_{a,k}+Q_{\rm off},\qquad
 Q_{\rm off}\ge0,                                     \tag{12}
\]

where `Q_(a,k)=(q0-b0)H(a,k)/N0` and `Qoff` is the
contribution of unequal halves at the global conductor. This is
direct algebra, not an assumption that the half-words always close.
It includes every repeated closing word on the diagonal. An estimate
only for `Qoff`, or a statement that the diagonal is a small fraction
of all pairs, does not bound the total central count.

For comparison with the reflected-phase interface, the unit
`r=-q0*b0^(-1) mod D` is an involution. Since the odd integers
`q0-b0,q0+b0` are coprime, it is `-1` modulo the first and `+1`
modulo the second. Those identities identify the central correlation
but do not remove the nonnegative diagonal in (12). The half-law
and its reflected image must use the same global conductor and
literal centered offsets.
