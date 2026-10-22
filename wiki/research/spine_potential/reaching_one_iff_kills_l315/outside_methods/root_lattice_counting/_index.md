---
name: research/spine_potential/reaching_one_iff_kills_l315/outside_methods/root_lattice_counting
desc: |
  Counting auxiliary pairs outside their natural-root lattice retains a
  compulsory volume/minimum cost. The proposed restricted-minimum bound
  exceeds the integer contradiction budget for every admissible body.
  Exact counting and recurrence stabilization still need whole-H1 input.
tags: []
sources: []
created: 2026-10-21T07:37:30Z
updated: 2026-10-21T07:37:30Z
---

# research/spine_potential/reaching_one_iff_kills_l315/outside_methods/root_lattice_counting

[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/_index|..]]

[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/root_lattice_counting/restriction_cost|restriction_cost]]: An elementary layer-spacing, section-volume and packing inequality
forces the first term of the proposed restricted-minimum bound above
its integer-value budget. The comparison keeps the exact value image
and works for every origin-symmetric convex body in rank at least two.

***

This is an author-recorded source application and failed construction by
Plasma AI. Its consumer is step 3 of the
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/_index|positive-natural H1 exclusion sketch]].
The proposed operation counts small integer auxiliaries outside the
hyperplane on which their value at the natural seed vanishes. The
source hypotheses fit, but its quantitative inputs have a compulsory
joint cost. No H1 exclusion link is proved.

## Target, lattice and exact budget

Assume one fixed positive natural seed \(n\) satisfies the full positional
H1 condition. Put \(a=n+1\), \(q=2/3\), and retain the literal zero series
and positive integral quotient from the
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/auxiliary_series|zero-series construction]]:

\[
F(X)=\sum_{j\geq0}3^jX^{k_j},\qquad
G(X)=\frac{F(X)+a}{2-3X}\in\mathbb Z[\![X]\!].
\tag{1}
\]

Here \(k_j\) enumerate the actual zero positions. Natural realization
gives \(F(q)=-a\) in \(\mathbb Q_2\), not in the real field. The literal
\(+1\) is retained in \(a\) and in the integral quotient. The cited
argument proves that natural H1 supplies infinitely many odd leading
Hankel orders \(r\), without a bound on their spacing.

At such an order let \(D=r\), \(M=2r-1\), and define the **full** lattice

\[
\Lambda=\{(P,Q)\in\mathbb Z[X]^2:
 \deg P,\deg Q\leq D,\quad QF-P\in X^M\mathbb Z[\![X]\!]\}.
\tag{2}
\]

Coefficient vectors include all coefficients through degree \(D\).
Let \(V=\operatorname{span}_{\mathbb R}\Lambda\), and put

\[
\ell(P,Q)=3^D\bigl(P(q)+aQ(q)\bigr),\qquad
\Gamma=\Lambda\cap\ker\ell,\qquad
K=\{z\in V:\|z\|_\infty\leq1\}.
\tag{3}
\]

The rank of \(\Lambda\) is exactly three. For \(r\geq2\), the first
\(r+1\) contact equations determine \(P\); the remaining \(r-2\)
equations are independent because their rows on the variables
\(Q_1,\ldots,Q_r\) are a subset of the invertible reversed order-\(r\)
Hankel matrix. For \(r=1\), one independent equation acts on four
coefficients, again giving rank three. The lattice is saturated in its
integer coefficient space because it is the kernel of integer equations.

The [[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/companion_pairs|exact-error companion]]
lies in (2) and has a nonzero value of exact binary valuation \(M\).
Thus \(\ell|_V\ne0\), and \(\Gamma\) is a saturated rank-two
sublattice. For every \(z\in\Lambda\), binary evaluation of the
contact equation gives

\[
2^M\mid\ell(z),\qquad
|\ell(z)|\leq C_D(n)\|z\|_\infty,\qquad
C_D(n)=(n+2)(3^{D+1}-2^{D+1}).
\tag{4}
\]

These are raw values. Removing even evaluated content would reduce the
binary exponent and is not licensed by (4).

Write \(h\) for the smallest coefficient norm of a point of
\(\Lambda\setminus\Gamma\). A sufficient contradiction would be

\[
h<\tau,\qquad \tau=\frac{2^M}{C_D(n)}.
\tag{5}
\]

Obtaining such a contradiction at some H1-forced order for every fixed
\(n\) would exclude all positive natural H1 seeds. The keyhole export
keeps the two bridge directions distinct: H1 plus EZ gives a natural
seed by the author-recorded (S) consolidation; export from a proved
G1-K uses the (T) per-rung lock and the L601/L687 tape interface.
Both signs of the keyhole conductor, the permanent \(\{0,1\}\)
collision, NatKR/EZ versus L568 Read, and the unbounded tail quantifier
remain as stated in the owning sketch. No finite example below is a
natural H1 example.

## The source specialization and its compulsory cost

Henk--Thiel, *Restricted Successive Minima*,
[arXiv:1302.1407v2](https://arxiv.org/abs/1302.1407v2), Theorem 1.1,
page 3, concerns lower-dimensional forbidden sublattices. This differs
from the full-rank Corollary 1.3 extracted on the
[[../library/henk_thiel_2014_restricted_successive_minima/_index|held source card]].
Its hypotheses fit (2)--(3): work intrinsically in \(V\), with a compact
origin-symmetric convex body having nonempty relative interior, one
full-rank ambient lattice and one rank-two forbidden sublattice.

Put \(\lambda=\lambda_1(K,\Lambda)\),
\(\sigma=\lambda_1(K,\Gamma)\), \(v=\operatorname{vol}_V(K)\),
and \(\operatorname{cov}=\det_V\Lambda\). The proposed source bound is

\[
h<U,\qquad
U=\frac{36\operatorname{cov}}{\lambda v\sigma}
  +\left(\frac{8\operatorname{cov}}v\right)^{1/3}.
\tag{6}
\]

It suggested seeking \(U\leq\tau\) by proving a large forbidden
minimum. The [[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/root_lattice_counting/restriction_cost|layer and section calculation]]
instead proves, without using the source theorem,

\[
\frac{36\operatorname{cov}}{\lambda v\sigma}
 \geq\frac98\frac{m}{W}\frac{\sigma}{\lambda}
 \geq\frac98\tau,
\qquad
\ell(\Lambda)=m\mathbb Z,\quad W=\max_{z\in K}|\ell(z)|.
\tag{7}
\]

Here \(m\geq2^M\) and \(W\leq C_D(n)\). The first term of
(6) already exceeds the required budget. A larger \(\sigma\) cannot be
inserted while holding the volume ratio independently fixed: packing
inside the root hyperplane forces that ratio to grow as well. This
decides the displayed source test before any expensive minimum or
section-volume calculation. The same argument applies after changing
the convex body; its exact width \(W\) must be paid.

The definition, theorem and proof on pages 1--5 of the selected version
were inspected, with the theorem checked on the page image. Its external
counting inputs are not independently verified here. No new source
theorem is imported as an accepted premise: (7), which decides this
application, has its own elementary proof.

## The root relations and the stabilization test

The exact root presentation in the cited zero-series construction is

\[
(P,Q)\in\Gamma
\quad\Longleftrightarrow\quad
P+aQ=(2-3X)S,\quad S\in\mathbb Z[X],\quad\deg S\leq D-1,
\quad QG-S\in X^M\mathbb Z[\![X]\!].
\tag{8}
\]

Gauss's lemma gives integral \(S\); the nonzero constant term of
\(2-3X\) preserves formal order. This is an integral presentation of
the exact forbidden lattice, not an enlargement by arbitrary quotient
relations.

Its metric costs are also explicit. If \(H=(2-3X)S\), the descending
coefficient recurrence \(S_{j-1}=(2S_j-H_j)/3\), with \(S_D=0\),
gives \(\|S\|_\infty\leq\|H\|_\infty\). Consequently

\[
\|(S,Q)\|_\infty\leq(a+1)\|(P,Q)\|_\infty,
\qquad
\|(P,Q)\|_\infty\leq(a+5)\|(S,Q)\|_\infty.
\tag{9}
\]

These constants use the fixed seed. They are not determinant
identities and cannot transfer covolumes without another calculation.

The attempted repair was to force short root relations to represent
one common finite recurrence. For two quotient pairs in (8), their
cross-determinant is divisible by \(X^M\). Its degree is at most
\(2r-1=M\), however, so the exact conclusion is only

\[
S_1Q_2-S_2Q_1=cX^{2r-1},\qquad c\in\mathbb Z.
\tag{10}
\]

The coefficient need not vanish. The usual degree-versus-contact
argument would require contact **strictly greater** than that degree.

The terminating natural seed \(72\) supplies an exact control. Its
shortcut trajectory is

\[
72,36,18,9,14,7,11,17,26,13,20,10,5,8,4,2,1,2,1,\ldots .
\]

The final two-cycle gives arbitrarily late pd positions of depth one,
so this control fails H1. Its first zero-series coefficients are
\((1,3,9,0,27)\), with Hankel determinant
\(-729\). At \(D=3,M=5,a=73\), two root pairs and their quotients are

\[
\begin{aligned}
P_1&=1+4X+10X^2,& Q_1&=1+X-2X^2-3X^3,
&S_1&=37+94X+73X^2,\\
P_2&=3X+14X^2+27X^3,& Q_2&=3X+5X^2-15X^3,
&S_2&=111X+356X^2.
\end{aligned}
\tag{11}
\]

Direct multiplication gives contact five, both factorizations (8),
and

\[
S_1Q_2-S_2Q_1=-27X^5.
\tag{12}
\]

They are in fact a basis of the full root lattice. All contact pairs
are, in increasing coefficient order,

\[
\begin{aligned}
P&=(s,3s+t,9s+3t+u,9(t-s)),\\
Q&=(s,t,u,-9s-3u),\\
\ell(P,Q)&=288(-11s+5t-3u).
\end{aligned}
\tag{13}
\]

The root condition is \(t=s+3w, u=-2s+5w\), and (11) is the
basis corresponding to \((s,w)=(1,0),(0,1)\). If \(w\ne0\),
\(P_3=27w\); if \(w=0\), the norm is \(10|s|\). Thus
\(\sigma=10\). The ambient and escaping minima are both three:
norm below three forces \(t=s, u=-3s\), then \(s=0\), whereas
\((s,t,u)=(0,0,1)\) has norm three and nonzero value. Here
\(m=288\) and \(\tau=16/2405\), so there is no small-vector budget.
These short exposed equations verify the finite control without an
infinite-orbit computation. They refute the unpriced inference from
contact to a common recurrence, not stabilization from additional
whole-H1 information.

## Post-mortem and remaining argument

The attempted improvement separated quantities that are constrained by
one lattice. The root minimum, its section volume, and the ambient
covolume already pay the spacing of the integer value layers. Ordinary
coefficient integrality, or a more accurate computation of those same
quantities, cannot make (6) cross (5). The count source therefore supplies
no additional small nonzero auxiliary by this test.

Exact counting remains a distinct arithmetic possibility, with a precise
unpaid premise. For every \(t<\tau\), the known divisibility already
gives

\[
tK\cap\Lambda=tK\cap\Gamma.
\tag{14}
\]

A whole-H1 argument forcing a contrary count would be new mathematics;
it is not delivered by the source estimate. Likewise, an H1-specific
estimate violating (7) would itself contradict natural realization,
without needing (6). The failure of (6) is not a theorem against every
lattice or counting proof of G1-K.

The recurrence alternative lacks a proved overlap margin after degree
growth and common-factor cancellation. Equation (12) shows that the
missing margin cannot be waived even on a literal positive natural
prefix with an odd Hankel order. It gives no counterexample to H1 or to
a genuinely global stabilization theorem.

The next useful norm construction must bound the same nonzero signed
integer auxiliary using the literal units and one orbit's entire H1
future, or prove such a new overlap/count estimate. The independent
smaller-join route must still produce a seed below the original least
positive H1 seed. No new estimate establishing either obligation is held
here. The present result decides against substituting the restricted-minimum
bound for that arithmetic work; it leaves the hardest exclusion
link open at its prior standing.
