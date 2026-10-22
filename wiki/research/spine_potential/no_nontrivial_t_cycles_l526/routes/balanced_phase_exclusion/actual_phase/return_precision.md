---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/actual_phase/return_precision
desc: |
  Return-time probabilities cannot pay an exponential refinement
  cost on their own. Actual unit rotations instead give a proved
  low-bit precision credit; its folded-address correlation still
  needs a quantitative bound, including every repeated word.
tags: []
sources: []
created: 2026-10-21T02:00:45Z
updated: 2026-10-21T02:00:45Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/actual_phase/return_precision

***

**Standing.** Author arguments and finite checks by Plasma AI, tier 0.
This tests the adaptive replacement proposed in the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/actual_phase/crossing_flux|crossing
transport argument]]. The return-time-only budget is disproved by
an infinite family. The unit-rotation and divisibility statements
below are proved, but they do not bound the multiplicity of zero.
The hard actual-phase estimate remains open.

## What precision a return can consume

Keep the actual up and down addresses of the crossing page, modulo
`D=abs(2^A-3^K)>1`. Their signed integer difference is `d=x-y`;
it represents `S(w)/2` modulo `D`, at either orientation. If the
next opposite crossing removes a prefix of length `r` and weight `h`,
and its difference is `d'`, the literal rotation identity gives

\[
 2^r d'-3^h d\in D\mathbb Z.                            \tag{1}
\]

Suppose the two pairs lie respectively in common integer intervals
of widths at most `w,w'`. The sufficient no-wrap condition

\[
 2^r(w'-1)+3^h(w-1)<D                                  \tag{2}
\]

forces equality to zero in (1). It follows that `2^r` divides `d`.
For a chain of such certified edges with total removed length `R`,

\[
 2^R d_{\rm last}=3^{H}d_{\rm first},
 \qquad 2^R\mid d_{\rm first}.                          \tag{3}
\]

The proof multiplies the equalities in succession and uses coprimality
of two and three. If `2^R>w-1`, a surviving initial difference in
`[-(w-1),w-1]` must be zero. More generally there are at most
`2 floor((w-1)/2^R)+1` possible initial differences. This is a
proved reduction of the **error alphabet**. The multiplicity of each
error, particularly zero, is not bounded by it.

For equal widths, (2) is ensured by a conductor partition fine enough
that `2^s>=2^r+3^h`: each interval with boundaries
`floor(iD/2^s)` has diameter strictly less than `D/2^s`.
This suggested paying the refinement by the original distribution
of return lengths. Condition (2) is sufficient, not necessary;
its cost is the one tested here, not a lower bound for all possible
certificates.

## The return-time-only budget fails exponentially

For the even-weight crossing slice put `A=2m`, `K=2k`,
`w=0u1v`, with independent tails of lengths `m-2,m` and weights
`k-1,k`. Let `r` be the first opposite-crossing length and `h`
its removed-prefix weight. The exact result in
[[theory/g0_cycles/L900_crossing_return_precision_tail/_index|L900]] is

\[
 \Pr(r=m-2,h=k-2)
 =\frac{k(k-1)}{m(m-1)(m-2)},\qquad
  m\ge3,\quad 2\le k\le m-1.                           \tag{4}
\]

Its proof counts two ordered prefix paths by a first-crossing
reflection, retaining the remaining two suffixes and their exact
binomial weights. No closure conditioning occurs. In particular,
for `(A,K)=(24n,14n)`, every `n>=1` is in the positive deep strip,
and

\[
 \mathbb E[2^r]\ge \frac7{48A}\,2^{A/2}.                 \tag{5}
\]

Thus a proposed bound `E[2^r]<=C A^d 2^(eta A)` with fixed
constants and `eta<1/100` is false. Even `eta<1/2` is impossible.
The common-width precision cost `2^s>=2^r+3^h` has at least
this expectation. Treating the long-return class as an exponentially
small remainder is equally unjustified: its original mass is of
order `1/A`.

**Post-mortem.** A fixed level of the sliding-window walk has long
excursions. There are many words with a long first return; a typical
run-length estimate for the original bits is not an estimate for
these excursions. The failed implication was that return-time
probabilities alone would make the spatial-refinement charge summable.
This rules out that supplier. It neither lower-bounds the overlap
mass of these words nor refutes the aggregate located inequality
(13) of the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/actual_phase/regular_tree_interface|two-grid
interface]]. The actual addresses must remain in the charge.

For scale, a complete actual-address join at `(24,14)` has 5292
words in the class `(r,h)=(10,5)`. At conductor scale `s=12`,
exactly two of them have an initial coarse coincidence and none
also has a coincidence at the next crossing. At `(48,28)`, the
class `(22,12)` contains 14620666060 words; at `s=24`, 911 have
an initial coincidence and none passes the next crossing. The
normalizations `2^s` times these initial probabilities are respectively

\[
 \frac{512}{10395},\qquad
 \frac{477626368}{30486498735}.                          \tag{6}
\]

These finite counts keep both literal crossing dilations and the
offset `c`. They distinguish the disproved unconditioned moment
from the joint located budget. They prove no all-cell discrepancy
estimate and exclude no family beyond their finite domains.

## Inserting unit rotations avoids the long-return precision cost

There is an exact alternative to waiting for the next opposite
crossing. For any cut `A=a+(A-a)`, write the current rotated word
as `uv`, put `j=|u|_1`, and use the original-carry coordinates

\[
 X=3^{K-j}S(u)\pmod D,\qquad
 Y=-2^aS(v)\pmod D.                                    \tag{7}
\]

Represent them in `[0,D)`. Their equality is precisely the actual
closing event. This is the same balanced convolution as in the
common route, in the `S` coordinate; both dilations remain.
The centered coordinates on the packet page are obtained by the
same affine change on both addresses in each fiber, because the
two local conductors combine to the global conductor. No local
conductor term is dropped separately.

Let `b=u_0`, `c=v_0` and `j'=j-b+c`. After one rotation, both
addresses undergo the **same** affine transformation:

\[
 \begin{aligned}
 \phi_{j,b,c}(z)
  &=2^{-1}\left(3^b z+c2^a3^{K-j+b-c}-b3^K\right)
       \pmod D,\\
 X'&=\phi_{j,b,c}(X),\qquad
 Y'=\phi_{j,b,c}(Y).                                   \tag{8}
 \end{aligned}
\]

Here `2^{-1}` is the inverse modulo the full odd conductor.
For the left address, substitute
`S(u)=b3^(j-b)+2S(u_1...)` and append `c` to the shortened
left word. For the right address the constant is initially
`-b2^A`, which agrees with `-b3^K` modulo `D`. This proves
(8), including its literal offsets. The formula holds for both
signs of the original conductor.

For the crossing law `0u1v`, its initial length-`m` left word is
`P=0u1`. Thus (7) starts from twice each of the crossing page's
addresses modulo `D`. This common dilation preserves equality,
but its coarse cells are different; the finite counts below use
the explicitly defined coordinates (7).

Fix a common interval partition of width at most `w` with
`5(w-1)<D`. If the addresses coincide coarsely at every one of
the first `t+1` unit rotations, their signed differences satisfy

\[
 2d_{i+1}=3^{b_i}d_i,\qquad
 d_t=3^{b_0+\cdots+b_{t-1}}d_0/2^t.                    \tag{9}
\]

Indeed the left side minus the right is a multiple of `D` and has
absolute value at most `5(w-1)<D`. Consequently `2^t|d_0`.
On the positive deep strip, a dyadic partition of `[0,2^A)`
into `2^s` intervals satisfies the width condition whenever
`s>=4`. Each step costs one bit of required divisibility, with
no exponentially long return edge. The literal common translation
in (8) still affects which intervals survive.

For any original product law or the complete balanced mixture,
let `J_(s,t)` count words passing those actual unit-rotation tests.
Let `B_(s,t)` count words whose initial addresses lie in the same
dyadic width-`w=2^(A-s)` cell and are congruent modulo `2^t`.
Then for `0<=t<=A-s`,

\[
 H\le J_{s,t}\le B_{s,t},\qquad
 J_{s,A-s}=B_{s,A-s}=H.                                \tag{10}
\]

Counts and normalizations are taken in the original sample space.
For the crossing slice this is `H_+` and `N_a`; for the full
balanced law it is `H_all` and `binom(A,K)`, with every
hypergeometric fiber. Later rotations of a filtered crossing law
are correlated: they are not resampled as independent products.
Repeated words satisfy the same statements and remain included.

The terminal equality in (10) is not a new phase bound. It says
exactly where a temporal test has spent all the remaining address
bits. A useful estimate must control a proper intermediate stage
or its signed increments without testing terminal equality.

## The arithmetic supplier is a folded parity correlation

For the positive conductor `D=2^A-3^K`, at an initial balanced
cut put `q=2^a`, `alpha=3^(K-j)` and
write the actual folds in (7) as

\[
 L(u)=\left\lfloor\frac{\alpha S(u)}D\right\rfloor,
 \qquad M(v)=\left\lceil\frac{qS(v)}D\right\rceil,
 \qquad X=\alpha S(u)-D L(u),\quad Y=D M(v)-qS(v).
\]

For `t<=a`, the low-bit matching predicate becomes

\[
 X\equiv Y\pmod{2^t}
 \quad\Longleftrightarrow\quad
 M(v)\equiv -3^{-j}S(u)-L(u)\pmod{2^t}.                \tag{11}
\]

This follows from `D=2^A-3^K=-3^K mod 2^t` and the unit
`alpha`. The term `-3^{-j}S(u)` is the starting parity residue
for the literal half-word. The fold `L(u)` cannot be erased.
Both folds depend on the full conductor, rather than a chosen
prime factor or a translated target. This is an address interface
inside the signed convolution, not a new integer-start census.

At a fixed common coarse interval `I`, retain the left and right
conditional masses in each residue class from (11). If a class
at depth `t` has child masses `f_0,f_1` and `g_0,g_1`, its exact
signed contribution to the change of the normalized overlap is

\[
 \frac{D2^t}{w}(f_0-f_1)(g_0-g_1).                    \tag{12}
\]

These are masses in the original conditional product law; they
are not renormalized within `I` or the parent residue class.
Sum this over the actual intervals, classes and component weights;
include the hypergeometric weights when using the full mixture.
Formula (12) has a proved quadratic or maximum-mass bound by the
packet argument. Its sign is not automatic. It makes a specific
additional supplier available: control the paired conditional
discrepancy of the two **folded parity addresses**, with the coarse
locations and all masses retained. Source branching counts in just
the original spatial grid do not supply that information.

The simplest unproved extension, that each next low-bit test keeps
at most half of the candidates, is already false. At `(24,14)`,
in the crossing product space, using (7), `s=12` and `w=4096`,
the complete counts are

| `t` | 0 | 1 | 2 | 3 | 4 | 5 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `B_(12,t)` | 61 | 29 | 19 | 9 | 3 | 0 |
| `J_(12,t)` | 61 | 24 | 16 | 6 | 1 | 0 |

All later counts are zero. In particular `19>29/2` and
`16>24/2`. The divisibility credit in (9) is deterministic;
it is not a fair-bit probability statement after conditioning.
The unit transport really prunes more than the low-bit majorant
in this finite case, but supplies no uniform decay rate.

**Post-mortem and revised bet.** Inserting unit observations repairs
the exponential cost of a long unobserved return. Replacing their
joint survival by independent fair bits would introduce a different
false premise. The remaining task is an aggregate, signed bound
on (12), or a located conditional-flatness bound with an explicit
exception charge. A construction can now expose ordinary word
prefixes and the two integer folds in (11), instead of guessing
independence of return phases. Its first discriminating question
is whether conditioning on those prefixes and folds gives useful
control of the positive increments before all address bits have
been resolved. No such estimate is proved here.

The [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/actual_phase/mixed_unit_precision|two-sided
unit refinement]] also observes past rotations. A past suffix with
`h` ones supplies the coprime credit `3^h|d_0`; together with
`t` forward observations this gives `2^t3^h|d_0`. The corresponding
ternary label depends on the right suffix and the same conductor
folds. It prunes a retained binary plateau and specifies the unproved
mixed block bound with its propagated losses. Automatically choosing a
favorable single radix is false too. The revised bet is an aggregate
block estimate retaining both sets of labels, not an assumed fair-bit
or fair-trit law.

The source interface must retain each original word label, its
mass, conductor fold and both grid translations. A decomposition
can therefore carry (8) and (11) through its components. It cannot
silently realign its source grids, discard the repeated graph, or
replace the conditional discrepancy by marginal branch counts.
The claims-checked, proof-unverified Shmerkin theorem used in the
regular-tree page supplies neither this discrepancy nor its full
cover. The proposed conditional-flattening contribution may supply
the complete weighted pieces and their translations; the new
arithmetic charge remains an additional obligation.

Any resulting estimate must still enter (13)-(15) of the two-grid
page with all later multipliers. A source endpoint of width `w_0`
costs `4w_0` under that page's mass-comparability assumption,
and the crossing consumer multiplies the final product-law bound
once by `A p_a`. Neither (3), (10) nor the finite table changes
those constants. The existing total-count consumer, including
repetitions, remains the target; no primitive-only substitute is used.
