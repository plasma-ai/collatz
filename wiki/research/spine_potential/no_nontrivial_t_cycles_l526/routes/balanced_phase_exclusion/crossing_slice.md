---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/crossing_slice
desc: |
  Rotation covers every nonconstant cyclic window by one central slice
  with opposite initial bits. At even length a near-balanced cut covers
  the entire cycle strip, with an explicit offset and two dense tail laws.
  This reduces the supplier interface; the signed estimate remains open.
tags: []
sources: []
created: 2026-10-20T23:31:08Z
updated: 2026-12-05T10:34:48Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/crossing_slice

***

The arguments here refine the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/_index|balanced
phase sketch]]. They are author-recorded by Plasma AI and give a counting
reduction and an exact conditional law, not a bound on the signed closing phase.
The reduction uses the literal rotation identity, so it does not apply
to an arbitrarily translated carry law.

## A central upward crossing

Let `w` have length `A>=2` and weight `0<K<A`. Fix a cut
`1<=a<A`, put `b=A-a`, `g=gcd(A,a)` and `j=floor(aK/A)`, and
read word indices cyclically. Define the integer window counts

\[
 h_i=\sum_{t=0}^{a-1}w_{i+t},\qquad
 h_{i+1}-h_i=w_{i+a}-w_i,\qquad
 \frac1A\sum_{i=0}^{A-1}h_i=\frac{aK}{A}.              \tag{25}
\]

Unless all `h_i` agree, their minimum is at most `j` and their
maximum is at least `j+1`. In the integer-mean case this follows
from nonconstancy and the mean; in the noninteger-mean case it follows
directly from the mean. The cyclic walk has increments in `{-1,0,1}`.
It therefore has an upward crossing from `j` to `j+1`. At that
crossing, `w_i=0` and `w_(i+a)=1`.

The exceptional case is exact. All `h_i` agree if and only if
`w_i=w_(i+a)` for every `i`, which is equivalent to invariance under
rotation by `g`. Thus precisely the words made by repeating a block
of length `g` lack the required crossing. No statement about their
closure is used.

Rotate a nonexceptional word to a crossing and write it as

\[
                 w=0u\,1v,\qquad
 |u|=a-1,\quad |u|_1=j,\quad
 |v|=b-1,\quad |v|_1=K-j-1.                            \tag{26}
\]

There is no requirement that the selected rotation be unique. Selecting
one is not a measure-preserving map and supplies no independence.
Instead, the entire slice (26) is a product of two uniform fixed-weight
word sets before closure conditioning.

## Exact count and phase interfaces

Set `D=abs(2^A-3^K)`, which is positive and odd for `K>=1`.
Let `H_exc` count closing words outside the exceptional periodic set,
and let `J_a` count closing words of the form (26). Closure is invariant
under rotation by equation (4) of the balanced sketch. Every word in
(26) is nonexceptional. Counting rotation orbits, each of size at most
`A`, gives

\[
                   J_a\le H_{\rm exc}\le A J_a.        \tag{27}
\]

This includes repeated words of shorter least period. It does not
assert that every orbit has `A` distinct rotations.

Write `k_2=K-j`. Literal concatenation, followed by division by two,
gives the integer

\[
 \frac{S(0u1v)}2
   =\alpha S(u)+\beta S(v)+c,
 \qquad
 \alpha=3^{k_2},\quad \beta=2^a,\quad
 c=2^{a-1}3^{k_2-1}.                                  \tag{28}
\]

Since `D` is odd, dividing the carry by two preserves closure. Both
dilations and the positive offset in (28) remain at the original
conductor. They are not local conductors of the tails.

Let

\[
 N_a=\binom{a-1}{j}\binom{b-1}{K-j-1},\quad
 p_a=\frac{N_a}{\binom AK},\quad
 Q_a=\frac{D J_a}{N_a}.
\]

Use `F_(L,k)(z)` for the average of `exp(2 pi i z S(t))` over
length-`L`, weight-`k` words. The exact signed functional is

\[
 Q_a=\sum_{h=0}^{D-1}e_D(hc)
 F_{a-1,j}(h\alpha/D)
 F_{b-1,K-j-1}(h\beta/D).                              \tag{29}
\]

The original probability of this slice is `p_a`. Equation (27) gives

\[
 \frac{D H_{\rm exc}}{\binom AK}\le A p_a Q_a.          \tag{30}
\]

There is one slice, with its exact probability, and a polynomial
rotation cost. No exceptional probability is discarded. Independence
of the two factors is a property of (26) before closure, not of the
closing pairs.

## Two cuts and their different consumers

At the equal or nearest cut `a=floor(A/2)`, an odd length has `g=1`.
Only constant words are exceptional, and `0<K<A` excludes them.
At even length, `g=A/2`, and the exceptions are precisely squares:
words `tt` with two identical halves. Consequently (27) covers all
non-square closing words for every length. This removes every
common-prefix length from the first-disagreement mixture: its
`m=0`, orientation `0,1` slice suffices after rotation. An even-length
estimate for this count alone still leaves odd least periods uncovered.

For the preferred total-count consumer, take instead

\[
 A=2m,\qquad a=m-1,\qquad b=m+1.                       \tag{31}
\]

Here `g=gcd(2m,m-1)` is one or two. The exceptional words therefore
have weight ratio in `{0,1/2,1}`. None belongs to the nontrivial-cycle
strip `4/7<K/A<log_3(2)`. Thus in this entire strip

\[
 H(A,K)\le A J_{m-1},\qquad
 j=\lfloor K/2\rfloor-1,\quad
 K-j-1=\lceil K/2\rceil.                               \tag{32}
\]

The formula for `j` follows from
`aK/A=K/2-K/A` and `1/2<K/A<1`. All repeated words remain covered.
The two independent tails have lengths `m-2,m`, with the weights
displayed in (32). The slightly unequal cut changes no target or
conductor.

If, with specified constants and starting length, (29) at this cut
satisfied

\[
 Q_{m-1}\le C(A+K)^d2^{\eta A},\qquad 0\le\eta<1/100,   \tag{33}
\]

on all even deep cells of the strip, then (30), `p_a<=1` and
`A<=A+K` would give the total-count estimate with exponent `d+1`.
The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/repetition_consumer|explicit
repetition consumer]] then applies with that exponent and the same
`C,eta`: it supplies its numerical threshold and repetition multiplier,
with no separate finite remainder. Equation (33) is open.
[[theory/g0_cycles/L13571_phase_bound_equivalences/_index|L13571 (tier 0) proves the converse]]:
L526 makes `J_(m-1)=0` on the strip, so that (33), for each `C>=0`,
`d>=0`, starting length and `0<=eta<=1-h_2(4/7)`, is equivalent to
L526. It is open exactly as L526 is.

This is a reduction of the supplier's input to one specified translated
convolution. It does not establish (33) by renaming the original sum.
It removes the root weight mixture, the common-prefix mixture and their
thin factors; the actual fixed-zero estimate is still owed.

## Uniform tail entropy, without discarding words

For either cut, assume `a,b>=9` and `4/7<K/A<log_3(2)`.
Since `log_3(2)<2/3`, the two tail weight ratios obey

\[
 \frac12\le\frac{j}{a-1}\le\frac34,\qquad
 \frac12\le\frac{K-j-1}{b-1}\le\frac34.                 \tag{34}
\]

Indeed `4a/7-1<j<2a/3`, and
`4b/7-1<K-j-1<2b/3`. The lower comparison with half the tail
length holds for a block length at least seven, and the upper
comparison with three quarters holds for a block length at least nine.
In (31), `A>=20` suffices. The finite range below that value is
handled by repetition in the conditional consumer, not by a new census.

For `L>=1`, `l/L` in this interval, the `l`-th mass of the
binomial law with parameter `l/L` is a mode, hence at least
`1/(L+1)`. Therefore

\[
 \binom Ll\ge\frac{2^{Lh_2(l/L)}}{L+1}
             \ge\frac{2^{3L/4}}{L+1}.                 \tag{35}
\]

For the final inequality, `h_2` decreases on `[1/2,3/4]` and
`h_2(3/4)=2-(3/4)log_2(3)>3/4`, since `3^3<2^5`.
Both tails therefore have exponential size with a uniform explicit
exponent. This supplies a concrete input for a coarse convolution
estimate; it gives no estimate for the signed functional (29).

There is also no multiplicity loss in passing these two tail laws to
the global residue space in the deep region. At either chosen cut a
tail has length `L<=A/2`. By (34), its weight `l` is at most
`3L/4`. The carry maximum and `log_2(3)<5/3` give

\[
 S(t)<2^L(3/2)^l<2^{3L/2}\le2^{3A/4}<D
 \qquad(A\ge20,\ D\ge2^{A-1}).
\]

The carry is injective as an integer at fixed length and weight.
Both dilations are units modulo `D`, so the located laws

\[
 f=\operatorname{law}((\alpha S(u)+c)\bmod D),\qquad
 g=\operatorname{law}(-\beta S(v)\bmod D)
\]

are uniform on their respective residue supports, and
`Q_a=D sum_x f(x)g(x)` exactly. A decomposition into subsets of
these supports preserves uniform leaf weights. Any proposed incidence
or packet estimate must keep the displayed offset in `f`; no
independent translation of one support is justified.

## The repeated-word contribution is still present

The unequal cut avoids an identical-half representation, but it does
not remove repeated words from the count. In the even-weight case
`A=2m,K=2k`, put `q=2^m`, `B=3^k`. For any length-`m-2`,
weight-`k-1` word `u`, let `P=0u1`. The square `PP` belongs to
(26) at the cut (31), with right tail `v=0u1`. Its divided carry is

\[
 \alpha S(u)+\beta S(0u1)+c
       =(q+B)\bigl(3S(u)+2^{m-2}\bigr)
       =(q+B)S(P)/2.                                  \tag{36}
\]

Thus it closes exactly when `q-B` divides `S(P)`. The graph
`v=0u1` has probability `1/binom(m,k)` inside the independent
tail product, but deleting it by a probability bound costs
`D/binom(m,k)` in (29). Its contribution is precisely

\[
 \frac{D H^{01}(m,k)}{\binom{m-2}{k-1}\binom mk},       \tag{37}
\]

where `H^{01}` counts closing half-words starting with zero and
ending with one. Their closure has not been disproved in the strip.
The new cut is not permission to treat this graph as independent
noise or as an empty exception.

## Remaining argument and evidence

The held links are (25)-(32), the entropy input (34)-(35), and the
exact repeated-word term (36)-(37), all at author standing. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/first_difference_phase|first-disagreement
phase test]] attempts a correlation inequality after retaining both
conductor components. Its near-zero negative-dependence assertion is
false. Neither that test nor the reduction supplies (33).

A useful analytic contribution must bound (29) at its literal offset,
including the graph (36), or give a proved separate treatment of every
exception it removes. Uniform tail entropy alone supplies no such
treatment. The next missing estimate is still signed and located at
zero; no inverse-theorem structured alternative is contradicted here.

The route's
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/evidence/_index|finite
evidence]] checks the crossing criterion for every cut of every binary
word through length twelve, the exact product law and count inequalities,
the entropy inequalities on a stated finite range, and (36) directly.
The general assertions rest on the proofs above.
