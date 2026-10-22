---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/structured_window_transfer/arguments
title: Whole-conductor windows and the integer-path boundary
desc: |
  Author proofs of the ceiling consumer, charged rank-partition estimate, unbounded integer-path complexity, aligned-gap equivalence and full excursion interface.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T00:00:00Z
---

# Whole-conductor windows and the integer-path boundary

**Standing.** Author-recorded arguments by Plasma AI for the
[structured-window route](_index.md). The analytic propositions below
are not inferred from finite sampling. The optional width corollary uses
qualified L328 with its source-proof/computation limitation; no external
floor is consumed. [Exact finite evidence](evidence/coverage.md) checks
the retained controls and does not award an independent tier.

## Original-conductor consumer and its sharper pigeonhole form

Let \(w=(e_i)_{i<K}\) be primitive, with positive integer letters and

\[
 A=\sum_i e_i,\qquad D=2^A-3^K>0,\qquad
 r_i=\rho(e_i,\ldots,e_{i+K-1}),\quad x_i=r_i/D,
 \quad g=\gcd(D,r_0).
\]

The numerator convention is

\[
 \rho(v)=\sum_{j<|v|}3^{|v|-1-j}2^{\sum_{a<j}v_a}.
\]

The exact recurrence is \(2^{e_i}r_{i+1}=3r_i+D\). Each \(r_i\) is
odd, \(D\) is prime to six, and rotation preserves the gcd with \(D\).
The states have common reduced denominator \(q=D/g\) and odd reduced
numerators. In particular \(v_2(3x_i+1)=e_i\). Equal states would have
identical future exponent itineraries, contradicting primitivity.

If a proper nonempty factor \(R\), of length \(h\) and sum \(a\), occurs
at distinct positions \(i,j\), subtract its complete affine equations:

\[
 2^a(r_{i+h}-r_{j+h})=3^h(r_i-r_j).
\]

Both differences are even. Thus

\[
 T=\frac{r_i-r_j}{2^{a+1}}
   =\frac{r_{i+h}-r_{j+h}}{2\,3^h}
   \in\mathbb Z\setminus\{0\},\qquad g\mid T. \tag{1}
\]

No component of the original gcd is lost in these divisions. This is the
held selector, with its nonvanishing argument checked at the rational
level before imposing integrality.

Put \(p=p_w(h)<K\), and let a largest factor class have \(m\) occurrences.
Then \(m\ge\lceil K/p\rceil\ge2\). Its endpoint states are distinct.
In their increasing order, one adjacent gap is at most \(S/(m-1)\), where

\[
 S=\max_i x_i-\min_i x_i.
\]

Consequently that pair obeys

\[
 0<\frac{|T|}{D}\le
 \frac{S}{2\,3^h(m-1)}\le
 \frac{S}{2\,3^h(\lceil K/p\rceil-1)}. \tag{2}
\]

The continuous bound replaces the ceiling by \(K/p\), making
its sufficient condition stronger. Keeping the ceiling is a valid repair;
using the actual endpoint gaps is stronger again. Neither is a uniform
supplier. On \(q=1\), any strict upper bound below one in (2) contradicts
\(g=D\), without L328 or a period floor.

## A rank-partition estimate with every piece charged

This elementary lemma applies to any permutation \(\pi\) of the cyclically
ordered set \(\mathbb Z/K\mathbb Z\), with labels \(e(j)\). Its words are
read along \(\pi\), rather than along numerical rank. Write

\[
 B_e=\{j:e(j+1)\ne e(j)\},\qquad
 B_\pi=\{j:\pi(j+1)\ne\pi(j)+1\pmod K\}.
\]

For every \(h\ge1\), the number of distinct length-\(h\) itinerary words
satisfies

\[
 p(h)\le\min\{K,\max(1,h|B_e|+(h-1)|B_\pi|)\}. \tag{3}
\]

To prove this, compare neighboring starting ranks \(j,j+1\). As long as
their images remain neighboring and avoid \(B_e\), their labels agree.
A first disagreement before time \(h\) therefore has either a preimage
of \(B_e\) at a time \(0\le t<h\), or a preimage of \(B_\pi\) at a time
\(0\le t<h-1\). The set of rank edges at which the length-\(h\) label
changes is contained in the union of these preimages. A permutation
preserves each set's size. The number of distinct labels is at most the
number of nonempty constant arcs, which is the number of boundary edges,
or one when there are none. This proves (3). It does not assume an
interval-exchange theorem or a fixed number of pieces.

For the actual normalized cycle, use \(e(j)=e_i\) at source rank \(j\).
The permutation is the actual temporal rank permutation, including its
carry-order permutation. Put \(R=|B_e|+|B_\pi|\). A sufficient condition is

\[
 1\le h<K,\qquad Rh<K,\qquad S<2\,3^h. \tag{4}
\]

Indeed, (3) gives \(p(h)<K\), and (2) gives a strict certificate with at
least two occurrences. The simpler rotation case only sets \(B_\pi\)
empty; it does not bound \(B_e\). A bounded number of distinct height
values likewise does not bound their number of changes in rank order.

Here is an explicit height charge. With \(M\le\min x_i<2M\) dyadic and
\(x_i=2^{b_i}z_i\), \(M\le z_i<2M\), put \(H=\max b_i\). Then

\[
 S<(2^{H+1}-1)M. \tag{5}
\]

For the following corollary assume \(K>1\) and a nonconstant word, as
holds for an integral cycle in the positive integral target domain: a one-letter
positive integral cycle has \(e=2\) and \(x=1\), which is excluded.
On such a cycle the qualified L328 width bound gives
\(D/2^A>1/(1024K^{14})\). The unit equations and positivity give, for
\(m=\min x_i\),

\[
 \frac{D}{2^A}<\log(2^A/3^K)
   =\sum_i\log(1+1/(3x_i))<\frac K{3m}.
\]

Thus \(M\le m<(1024/3)K^{15}\). Let

\[
 h_*=H+10+15\lceil\log_2K\rceil.
\]

Since \(3^{h_*}>2^{h_*}\), (5) gives \(S<2\,3^{h_*}\).
Therefore \(Rh_*<K\) is a completely explicit sufficient condition on
the same qualified width input; it also ensures \(h_*<K\), since a
primitive nonconstant word has \(R\ge2\). There is no period-floor
remainder in this conditional implication. There is also no proof of
\(Rh_*<K\) on the integral residual. This formula prices a proposed
partition; it is not an easier replacement for the hardest supplier.

## Actual integer paths can have exponential single-word complexity

The following construction refutes deriving a uniform linear window bound
from local odd-integer spacing, exact unit forcing and two-band order.
It deliberately does not assert cyclic closure.

**Proposition.** For every \(m\ge1\), there is a primitive positive word
\(w\) of prime length \(K\), with \(D(w)>0\), realized by a distinct
positive odd integer path \(x_0,\ldots,x_K\) contained in two adjacent
dyadic bands. All its prescribed exponents are exact. For some
\(n\le\lceil(m+2)/(2-\alpha)\rceil+2\), where
\(\alpha=\log_2 3\), this one word has at least \(2^m\) distinct actual
nonwrapping length-\(n\) factors. It may be chosen with \(x_K\ne x_0\).
The normalized source-to-target rank map is a rotation between two
different point sets.

**Construction of the one word.** Put

\[
 C_i=\lceil i\alpha\rceil,\quad C_0=0,\qquad c_i=C_{i+1}-C_i.
\]

Since \(3/2<\alpha<2\), the letters are 1 or 2, and every 1 has a
preceding 2. Two consecutive 1's would contradict
\(C_{i+2}-C_i\ge\lfloor2\alpha\rfloor=3\).
Every length-\(n\) block has at least \((2-\alpha)n-1\) ones.
Choose a block \(P\), starting at a positive index, with \(m\) one-sites
whose preceding sites are also inside \(P\). The displayed bound on \(n\)
suffices.

This block occurs at arbitrarily large positions. For completeness, the
finite block is constant on a nonempty open interval of starting phases
for the rotation by \(\alpha\); no relevant endpoint is hit because
\(\alpha\) is irrational. The orbit of an irrational rotation is dense:
pigeonholing finitely many multiples gives a nonzero step modulo one of
absolute size less than any prescribed interval length, and successive
multiples of that small step form a mesh finer than the interval. The
same argument works after any starting time. Choose \(2^m\) disjoint
occurrences of \(P\), separated by a spare site.

At the chosen one-sites of occurrence \(v\in\{0,1\}^m\), assign
\(b_i=v_i\); put \(b_i=0\) elsewhere. Choose a prime \(K\) beyond all
these blocks, with \(b_0=b_K=0\), and set

\[
 e_i=c_i+b_i-b_{i+1},\qquad 0\le i<K. \tag{6}
\]

Each selected bit independently changes a disjoint pair 21 into 12.
Thus the letters remain 1 or 2, and
\(A=\sum e_i=C_K>\alpha K\). The word is nonconstant, so its prime
length makes it primitive. The \(2^m\) displayed factors are distinct:
equality of two decorated factors would make the difference of their
height vectors constant, and the fixed zero endpoint heights make it
zero. This is a construction of many factors of ONE word, not a count
of different words. In particular no universal bound \(p_w(n)\le Cn\)
can follow from the local path conditions, for any fixed \(C\).

**Exact integer realization and the band bound.** Every positive word
has the odd entrance cylinder

\[
 X\equiv r=(2^A-\rho(w))(3^K)^{-1}\pmod{2^{A+1}}. \tag{7}
\]

It makes the last affine state odd integral. A negative intermediate
2-adic valuation would strictly decrease under each later step and
could not reach that last integer. An even intermediate integer would
produce a negative valuation at the next step. Therefore every state
is odd integral and every exponent is exact. Positivity follows from
positive input and the affine maps themselves.

Put \(E_i=\sum_{t<i}e_t=C_i-b_i\). Write the actual path as
\(x_i=\lambda_iX+\eta_i\), with
\(\lambda_i=3^i/2^{E_i}\) and \(\eta_i\ge0\). For \(i>0\),
if \(b_i=0\), then \(1/2<\lambda_i<1\). If \(b_i=1\), the condition
\(c_i=1\) gives \(2^{C_i}>3^{i+1}/2\), hence
\(1<\lambda_i<4/3\). Also \(\lambda_0=1\). Thus

\[
                 1/2<\lambda_i<4/3\quad(i>0). \tag{8}
\]

Take \(X=2^{L+1}+r\), for integers \(L\ge A\) increasing as needed,
and set \(M=2^L\). Equation (7) persists. By (8), for sufficiently
large \(L\), every \(x_i\) lies in \((M,4M)\): the fixed
inhomogeneous terms and \(r\) are dominated by the strict multiplier
margins. Distinct indices have distinct multipliers, since
\(3^{i-j}\ne2^{E_i-E_j}\). Their affine states can coincide for at
most one \(X\) per pair. Avoid these finitely many values, including
the possible closing value \(X=\rho/D\). The resulting path is distinct
and nonclosing.

Normalize at this \(M\). Oddness gives distinct mantissas and the
endpoint bounds. If the larger mantissa has larger height, the height
gap is one, and its positive odd aligned difference \(Q\) gives
\(H_y-H_x=(3Q-1)/2^{b_y}>0\). The other height order is immediate.
The two branch images are disjoint and ordered. Therefore sorting the
source mantissas and sorting the target mantissas gives a rotation.
Identifying those two sets would be false; their different endpoint is
the missing closure condition. This completes the proposition.

The construction also forces unbounded exponent-label fragmentation in
the actual source rank order. Close the INDEX sequence artificially by
sending its last index to zero, and call the resulting permutation
\(\widehat\pi\). This does not assert the false last affine row.
The true source and target point sets differ by one point. Replacing the
new target point by the missing source point moves one element in their
circular orders, so the resulting rank correspondence has at most three
breaks. Composing it with the true source-to-target rotation still has
at most three breaks. Apply (3) to \(\widehat\pi\) and the cyclic word:

\[
 |B_e|\ge \frac{2^m-3(n-1)}{n}.
\]

This is unbounded with \(m\), while the integer paths remain in two bands.
Thus even a bound depending only on the number of bands cannot control
the rank-label cost from these local path hypotheses.

The retained instance has \(m=7,n=16,K=3271,A=5185\), with every
chosen occurrence and bit assignment specified in
`evidence/assets/integer_window_family.json`. Its single cyclic word has
\(p_w(16)=845>64\), \(p_w(38)=3269\), and \(p_w(39)=3271\).
Its actual nonwrapping factors also exceed 64. The integer path occupies
two bands, its source-rank exponent labels change 990 times and its
height labels change 496 times. These counts are actual costs, not
independent samples. Its large path spread is NOT the closed rational
spread \(S(w)=\max\rho_i/D-\min\rho_i/D\). The checker keeps these
objects distinct and checks the complete failed closing equation.

## Exact aligned spacing can already be the original denominator test

Let a closed rational unit-forcing word have common reduced denominator
\(q\), actual heights \(b_i\), and \(c_i=e_i+b_{i+1}-b_i\in\{1,2\}\).
Assume at least two heights occur. Then

\[
 \text{every }x_j-2^{b_j-b_i}x_i\text{ is integral whenever }b_j>b_i
 \quad\Longleftrightarrow\quad q=1. \tag{9}
\]

Write \(x_i=p_i/q\), with \(\gcd(p_i,q)=1\) and \(q\) odd. In
\(\mathbb Z/q\mathbb Z\), put \(u_i=2^{-b_i}p_i\). Every displayed
gap implies \(u_i=u_j\). The complete multipartite graph on the height
classes is connected, so all \(u_i\) equal one unit \(u\). The exact
unit rows, reduced modulo \(q\), give \(2^{c_i}u=3u\). Since
\(2^{c_i}-3\) is either \(-1\) or \(1\), this forces \(q=1\).
The converse is immediate; the original states are then odd, so these
aligned integer differences are odd as well.

This is stronger than the subset of positive upward-height gaps used
in the local order proof. That subset can be empty, or its graph can
be disconnected; its passing rows must not be called integral. Adding
all aligned gaps as a repair recovers the original global denominator
condition rather than a weaker compression hypothesis. A proof must
still extract a quantitative consequence of it. The constant-height
case is expressly excluded from (9); its gap test would be vacuous.

## Full excursions outside the local bands

For an actual cycle and a band \(B=[M,8M)\), list its visits to \(B\)
in temporal order. Each intervening word \(v\) carries its full label
\((k,a,r)=(|v|,\sum v_i,\rho(v))\). Ranking the visited normalized
points and ranking their actual return images constructs the return
permutation directly. It is a permutation of the same set only because
the original cycle closes. It need not be a circular rotation.

Each branch retains all of

\[
 F_v(x)=\frac{3^kx+r}{2^a},\qquad
 x\equiv(2^a-r)(3^k)^{-1}\pmod{2^{a+1}},\qquad
 F_u(x)\notin B\quad(\varnothing\ne u\lneq v),
\]

as well as its source and target band conditions. Its normalized map is

\[
 z'=\frac{3^kz+2^{-b}r}{2^{a+b'-b}},\qquad
 (k,a,r)_{uv}=(k_u+k_v,a_u+a_v,3^{k_v}r_u+2^{a_u}r_v). \tag{10}
\]

The retained integer paths from 23, 25 and 27 at \(M=4\) have labels
\((3,7,19),(1,2,1),(2,3,5)\), normalized denominator exponents
\(5,2,3\), and output rank sequence \((1,0,2)\). The source/target
sets here differ; they refute the universal order-preserving return
rule. The path from 11 has the same exponent-word \((1,2)\) entrance cylinder as 27
but returns earlier, at 17. A branch label and endpoint conditions
alone do not determine its first-return domain.

No cost is removed by drawing fewer arrows. All \(k,a,r\), the maximum
height, the discontinuities of the induced permutation, the height and
exponent label runs, and the expansion of induced factors back into
original letters must be paid. In particular (3) counts ORIGINAL
length-\(h\) factors; a short induced-factor count cannot replace it
without controlling the variable return lengths and their full labels.

The unbounded valuation control remains binding. For even \(N\ge4\),

\[
 x=(31\,2^N-1)/3,\quad y=8x+1,\quad M=16
\]

are odd integers. They have source height gap three, inversion carry
four, exponents \(N,2\), and targets \(31,31\,2^{N+1}-1\), whose
height gap is \(N+1\). Thus fixed local inversion cost does not bound
the transported height or valuation. The formulas prove this for all
even \(N\ge4\); the checker corroborates four retained parameters.
No cycle-specific amortization follows from the local calculation.
