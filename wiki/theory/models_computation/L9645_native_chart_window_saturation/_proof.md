---
name: theory/models_computation/L9645_native_chart_window_saturation/_proof
desc: "Exact argument, coefficient costs, scope and controls."
tags: []
sources: []
created: 2026-10-28T08:02:56Z
updated: 2026-10-28T11:01:12Z
---

# theory/models_computation/L9645_native_chart_window_saturation/_proof

***

For a nonempty exponent word W, use the native affine map
f_W(x)=(3^{|W|}x+B_W)/2^{sum W}. Its numerator is defined by
B_empty=0 and B_(W,e)=3B_W+2^{sum W}. Write T_W=2^{sum W},
Q_W=3^{|W|} and D_W=T_W-Q_W. A complete source of positive
conductor D has rotations x_i=rho_i/D with the original, unreduced D.

Use the native chart definitions and homogeneous edge of [[theory/models_computation/L9644_short_square_native_nonvanishing/_index|L9644]].

The weighted native chart maps have the form

    z_{s+1}=mu_s z_s+nu_s, nu_s=h_{s+1} beta_s,
    p_s=nu_s/(1-mu_s), alpha_s=(1+mu_s)/(1-mu_s).

They obey the same exact cyclic energy identity as the unweighted construction:

    sum_s [alpha_s d_s^2-2(p_s-center)d_s]=0.         (P6.1)

Indeed the affine recurrence gives
z_s=p_s-d_s/(1-mu_s), hence z_s+z_(s+1)=2p_s-alpha_s d_s.
Multiplying by d_s and telescoping squares proves (P6.1), since
the complete cyclic differences also sum to zero.

For a source-derived class d_s=c_s (mod M_s), let n_s^+ be its least
positive member and n_s^- its greatest negative member, omitting zero.
The strict interval

    p_s-alpha_s n_s^+/2 < center
                         < p_s-alpha_s n_s^-/2      (P6.2)

makes every nonzero admissible difference contribute positively to
(P6.1). Zero contributes zero. A common strict intersection, together
with L9644's homogeneous-edge nonvanishing, would contradict an ordinary source.

Relative classes come from the actual arc followed by actual source
lookahead, and from the same lookahead at the next cut. If these two
odd source cylinders are specified to depths b_0 and b_1, applying
native charts of denominator 2^{a_0} and 2^{a_1} gives a valid class
modulo 2^{min(b_0-a_0,b_1-a_1)}. Lookahead must contain the chart
prefix before this subtraction of depths. The implementation checks
that these native chart classes are integral and even. It never
combines freely chosen CRT residues from different source words.

The absolute repair uses both native coordinates, not only their
relative 2-adic cylinder. Clear denominators in an edge map to write

    N c_{s+1}=M c_s+L, N,M>0.

Let g=gcd(N,M). Existence of an ordinary even pair requires 2g|L.
Divide by g and write the resulting coprime coefficients as N',M'
and the even offset as L'. Choose a Bezout solution

    N' t_1-M' t_0=L'/2.

Every even pair then has the form

    c_s=2(t_0+N' k), c_{s+1}=2(t_1+M' k).

At weights h,h' the difference therefore obeys the exact class

    d = 2(h' t_1-h t_0)
                 mod 2(N' h-M' h').                (P6.3)

Its modulus is positive in the contraction cone. Join this with the
relative power-of-two class using the general CRT compatibility
condition, including any common divisor of the two moduli. Every
class is derived from one actual native path. This repairs lost
integer-pair information but does not by itself prove (P6.2) has a
common center.

The finite tests retained nine complete positive sources: (1,2,2),
(1,1,3), a Christoffel (41,65) source, and random thin sources of
lengths 17,29,41,53,80,120. Six passed the first relative-window search,
with selected prefixes and odd weights as follows:

| Source | U | Weights |
| --- | --- | --- |
| Christoffel (41,65) | (2) | (55,73,67) |
| random length 17 | (1) | (65,43,5) |
| random length 29 | (1) | (35,23,121) |
| random length 41 | (1) | (89,59,109) |
| random length 53 | (1) | (9,5,3) |
| random length 120 | (1) | (125,83,1) |

The length-80 source had no tested contraction tuple at the initial
selected cuts and bound 127. Searching further cuts and odd weights
up to 255 supplied (93,61,1) with U=(1) and one-block lookahead.

The two length-three calibration words failed the relative search
through weights 127 with one-block and two-block lookahead; the initial
search encountered 628 and 250 contraction tuples respectively. Adding
(P6.3) at one-block lookahead did not fix them. At four-block lookahead
the joint construction did: (1,2,2) uses U=(2), weights (9,11,7), and
(1,1,3) uses U=(1), weights (23,15,7). These are exact finite search
failures and repairs, not counterexamples to all weights or all depths.
All nine retained sources therefore have checked certificates after
these repairs, with the original D and literal residual vector recorded.

The finite compiler uses the existing unit consumer only after the
certificate proves nonintegrality: choose the nearest odd r to x_0
and substitute an actual exponent-one identity for 1 in x_0-r. The
sum of coefficients is even, support at most three and mass at most
1+5|r|, before cancellation, with height at most 1+3|r|; the original
numerator satisfies
0<|N|<D_full. Positive sources in these tests have an exponent-one
edge. More generally a hypothetical nonterminal ordinary source has
one by 4A<7K. This compiler is not used as a premise for the certificate.
Many of the weighted native differences themselves are large; no
claim that the sharpened certificate directly makes an observed d_s
smaller than two is intended.

**Exact remaining open statement:** select a proper square, a third cut,
positive odd contraction weights and quantitatively controlled native
lookahead such that the joint windows (P6.2)--(P6.3) have a strict common
intersection for every hypothetical ordinary nonterminal 3x+1 source.
Neither a lookahead rule justified on every hypothetical ordinary source nor
a universal bound on the required weight height has been proved. The
[[theory/models_computation/L9647_quantitative_native_window_depth/_index|conditional fixed-center depth bound]]
assumes source nonintegrality and cannot supply this input. The explicit cone weights in
L9644 prove only contraction; the tested smaller weights prove only
finite examples. Searching without a proof of termination does not
supply the missing input. In particular, unrestricted lookahead is
not being promoted past the unweighted construction's saturation warning.

In fact that warning has an exact counterpart here. Fix the cuts and
contracting weights, and fix an energy center. Each edge has only
finitely many nonzero integer differences that fail its strict energy
inequality: they lie between zero and 2(p_s-center)/alpha_s. Membership
in the absolute class (P6.3) assigns each such d a unique even integer
pair (c_s,c_{s+1}), since h-ell_s h' is nonzero. Each of the three edges
has an endpoint among the first two U charts, whose |D_U| is one.
At that endpoint an even integer chart value makes the original
rotation the integer T_U c-epsilon_U B_U. If the actual complete source
is nonintegral, none of these finitely many pairs equals its actual
pair: integrality at one rotation propagates around a native word
with odd conductor coprime to three. The rational identity

    d=h' beta_s-(h-ell_s h')c_s

then makes each candidate's difference from the actual d a nonzero
rational with a finite 2-adic valuation. As actual source lookahead
grows, the relative class depth grows without bound, eventually
excluding every candidate. All three windows consequently contain
the chosen center. This proves eventual joint-window saturation
conditional on nonintegrality. L9647 makes its finite-candidate depth
explicit, retaining that condition and the dependence on the chosen center.
Conversely an ordinary source with the nonzero homogeneous edge
cannot have a strict common interval, by (P6.1).

Thus independent removal of the all-zero vector does not turn unlimited
lookahead into an ordinary-source exclusion proof. The finite candidate
argument specifies what the next theorem must improve: a bound or
selection rule justified from source structure before nonintegrality is
known. The lookahead repairs above test this saturation mechanism, but
do not establish such an ordinary-source rule.

A separate author check reconstructed all nine retained certificates
from their exact source words, verified the explicit cone weights and
literal support/mass/height bounds, and recomputed both native 5x+1
coordinate triples. At center zero it enumerated the actual bad even
pairs for the two three-letter calibrations. For the rotated (2,2,1)
source the three edges had 0,3,2 bad pairs, all removed at respective
lookahead lengths 1,2,4 (relative depths 1,3,6). For (1,1,3) they had
0,0,6 bad pairs, removed at lengths 1,1,3 (depths 1,1,5). This gives
an exact finite test of the finite-candidate saturation proof as well
as checking the corrected coefficient-height costs. It is an author
check, not an independent tier-1 examination.

The unrestricted supplier together with its consumer remains target-equivalent
by the same vacuity issue for the ordinary-source formulation. No claim of a strictly weaker
keystone is made. A useful next attack is a source-dependent bound for
these three joint windows, retaining the homogeneous edge and the two
unit-conductor charts. It must use more than positivity of d_0 and
generic contraction: the controls below satisfy those generic features.

## Native controls

The 5x+1 cycle on 13,33,83 with repeated exponent word (1,1,5)^2
has a genuine homogeneous native-chart edge. With charts (1), cuts
0,1,3 and weights (23,9,23), the actual scaled coordinates are
(460,450,460), so d=(-10,10,0). Nevertheless the strict common-window
intersection is empty: its endpoints are (455,455).

The other 5x+1 cycle on 17,43,27, rotated to exponent word (3,3,1)^2,
has the same test with chart (3) and weights (7,11,7). Its scaled
coordinates are (112,110,112), so d=(-2,2,0), and its common-window
endpoints are (111,111). These tests refute an inference from a
positive native coordinate and a homogeneous contracting edge alone
to a strict common center. They do not refute the specifically 3x+1
source-dependent interval question.

Both complete positive native 3x-1 cycles have D<0, so the product of
their chart slopes exceeds one and no all-contracting weight cone
exists. Terminal 3x+1 repetitions (2)^3 and (2)^5 have native chart
c_2=0 throughout; they retain the exact zero fibre and L9644's nonvanishing premise correctly
fails. The all-four-native shared-prefix tests for L9641 preserve all zero
collisions and exclude every nonzero even image below two.

For L9644 and this consumer, the single-positive-integer hypothesis enters at x_i>=3,
the product bound and positive native heights, the fact that native
differences are even integers, and the joint integer-pair class.
All rotations and endpoints come from one complete native word;
none is a freely chosen rational or 2-adic sample. The finite rational
examples test proposed certificate mechanics and literal compilation,
not a universal ordinary-cycle premise. The family results L9641--L9643
construct rational nonintegrality explicitly and retain their exact
coverage restrictions.
