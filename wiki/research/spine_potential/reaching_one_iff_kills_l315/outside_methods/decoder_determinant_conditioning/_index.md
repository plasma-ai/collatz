---
name: research/spine_potential/reaching_one_iff_kills_l315/outside_methods/decoder_determinant_conditioning
desc: |
  A one-short-column determinant test for positive-natural H1 exclusion.
  Positivity forces a reciprocal-tail conditioning cost for two proper
  contact columns, excluding the strict test on equal tails. A positive
  truncation escapes that cost but never has the strict integer height.
tags: []
sources: []
created: 2026-10-21T22:20:00Z
updated: 2026-10-21T22:27:50Z
---

# research/spine_potential/reaching_one_iff_kills_l315/outside_methods/decoder_determinant_conditioning

[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/_index|..]]

[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/decoder_determinant_conditioning/evidence/_index|evidence/]]: Exact Schur parameters, full polynomial contact and primitive values
for a 24-position changed-carrier control and a 16-position literal
analytic control. Infinite assertions rest on the owning proofs.

[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/decoder_determinant_conditioning/positive_schur|positive_schur]]: Positive Schur transforms of the literal decoder give nonzero rational
approximants with binary contact. Their primitive numerator height is
unpaid; an explicit infinite changed-carrier model prevents a height
theorem from the analytic and valuation conditions alone.

***

The attempted theorem is positive-natural H1 exclusion, step 3 of the
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/_index|G1-K sketch]].
The proposed construction needs one short integral approximation column
and a companion whose determinant controls the short column's real
cancellation. Its deciding test is whether the normalized product can
beat the same column's real tail. The intrinsic lower bound below rules
out the strict test whenever that tail is at least the companion's.
These are author-recorded arguments by Plasma AI.
No natural H1 orbit is excluded.

## Source and arithmetic operation

Fix one hypothetical positive natural H1 seed \(n\), and put
\[
a=n+1,\quad w_k=T^k(n)\bmod2,\quad
O_k=\sum_{j<k}w_j,\qquad
Z(X)=\sum_{k\geq0}(1-w_k)3^{-O_k}X^k.
\tag{1}
\]
The literal carrier is retained: \(Z_{\mathbb Q_2}(2)=-a\).
The [[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/real_tail_conditioning/_index|real-tail argument]]
uses the tier-0 natural-realizer implication of L601 and the tier-0
L683 floor import to give a different, positive real sum. Write
\[
L=a+Z_{\mathbb R}(2)>0,\qquad
\epsilon_s=\sum_{k\geq s}(1-w_k)3^{-O_k}2^k,
\qquad \tau_s=\epsilon_s/L\longrightarrow0.
\tag{2}
\]
Only this convergence is needed until the quantitative corollary below.
Arbitrary word-H1 is not being used to infer natural divergence.

At contact order \(R\), let integer polynomial columns
\(V=(Q,P)\), \(W=(S,U)\) satisfy
\[
QZ-P,\ SZ-U\in X^R\mathbb Q[\![X]\!],\qquad
\det(V,W)=c_RX^R,\quad c_R\ne0.
\tag{3}
\]
Define
\[
H_2(P)=\sum_j|P_j|2^j,\quad
h_a(Q,P)=aH_2(Q)+H_2(P),\qquad
J=\frac{h_a(V)h_a(W)}{a|c_R|2^R}.
\tag{4}
\]
Independent nonzero rational scales on the two columns do not change
\(J\). In particular, complete polynomial contents cancel from (4).
They still matter to the strict height of an integral column. A gcd of
the two evaluated values is not a polynomial content.

Suppose \(d=\max(\deg Q,\deg P)<R\), \(s=R-d\), and
\(h_a(V)<2^R\). Then
\[
\boxed{\tau_sJ\geq1.}                    \tag{5}
\]
Thus a construction giving the same column and contact with
\(h_a(V)<2^R\) and \(\tau_sJ<1\) would exclude the natural source.
There is no strict height requirement on the companion.

To prove (5), the integer \(I=P(2)+aQ(2)\) is divisible by \(2^R\):
every coefficient of \(Z\) has odd denominator, so the formal contact
can be evaluated in \(\mathbb Z_2\). The strict height gives \(I=0\).
The determinant at two becomes
\[
c_R2^R=Q(2)[U(2)+aS(2)],                 \tag{6}
\]
so \(Q(2)\ne0\). Because \(\deg P<R\), the real error has the exact
finite-convolution expression
\[
E_V=Q(2)Z_{\mathbb R}(2)-P(2)
   =\sum_jQ_j2^j\epsilon_{R-j}.
\tag{7}
\]
Here \(I=0\) gives \(E_V=LQ(2)\), and hence
\(|Q(2)|\leq\tau_sH_2(Q)\).
Apply this in (6), and use
\(|U(2)+aS(2)|\leq h_a(W)\) and \(aH_2(Q)\leq h_a(V)\).
This proves (5) without identifying the real and binary sums.

## An intrinsic conditioning cost

The proposed easy supplier was bounded \(J\), or a small product
\(\tau_sJ\) on balanced contact orders. Positivity rules out even
the strict finite target in the balanced case.

More generally, let both columns \(V_i=(Q_i,P_i)\) in (3) have
\(d_i=\max(\deg Q_i,\deg P_i)<R\), and put \(s_i=R-d_i\).
For any nonnegative rational series with a finite real value as in (2),
whether or not it has the binary value in (1),
\[
\boxed{J\max(\tau_{s_1},\tau_{s_2})\geq1.} \tag{8}
\]
For comparison, set \(I_i=P_i(2)+aQ_i(2)\) and
\(E_i=Q_i(2)Z_{\mathbb R}(2)-P_i(2)\). Direct expansion gives
\[
L\det(V_1(2),V_2(2))=E_1I_2-I_1E_2.
\tag{9}
\]
The contact identity (7) gives
\(|E_i|\leq\epsilon_{s_i}H_2(Q_i)
\leq\epsilon_{s_i}h_a(V_i)/a\), while \(|I_i|\leq h_a(V_i)\).
Taking absolute values in (9) gives the weaker two-tail bound
\(J(\tau_{s_1}+\tau_{s_2})\geq1\). The following positive-cone
argument removes that loss.

Write \(z=Z_{\mathbb R}(2)\),
\(\epsilon=\max(\epsilon_{s_1},\epsilon_{s_2})\),
\(b=z-\epsilon\), and \(c=z\). Thus \(0\leq b\leq c\).
For either column, (7) says
\[
(Q(2),P(2))
 =\sum_j Q_j2^j(1,z-\epsilon_{R-j}).
\]
Every second coordinate of these generating vectors lies in
\([b,c]\). If \(\epsilon=0\), all evaluated columns lie on one
line, contradicting the nonzero determinant. Otherwise each generating
vector is a convex combination of \((1,b)\) and \((1,c)\).
It follows that
\[
(Q(2),P(2))=\lambda(1,b)+\mu(1,c),\qquad
|\lambda|+|\mu|\leq H_2(Q).
\]
Consequently its height dominates the norm
\[
h_a(Q,P)\geq a(|\lambda|+|\mu|)+|b\lambda+c\mu|.
\]
The image in the \((Q(2),P(2))\)-plane of the unit ball of this
norm is the centrally symmetric polygon with vertices
\[
\pm\frac{(1,b)}{a+b},\qquad
\pm\frac{(1,c)}{a+c},\qquad
\pm\frac{(c-b,0)}{a(b+c)}.
\]
This follows by splitting the \((\lambda,\mu)\)-plane at
\(\lambda=0\), \(\mu=0\), and \(b\lambda+c\mu=0\); the
norm is linear in each resulting cone. If \(b=0\), the third pair
duplicates the first. Since \(c-b=\epsilon>0\), every denominator
is defined. The three absolute determinants between vertex types are
\[
\frac{\epsilon}{(a+b)(a+c)},\qquad
\frac{\epsilon c}{a(b+c)(a+c)},\qquad
\frac{\epsilon b}{a(b+c)(a+b)}.
\]
Each is at most \(\epsilon/[a(a+c)]\). For the last one the
needed inequality is
\(b(a+c)\leq(b+c)(a+b)\), whose difference is \(ac+b^2\).
Bilinearity and convexity therefore give
\[
|\det(V_1(2),V_2(2))|
 \leq\frac{\epsilon}{a(a+z)}h_a(V_1)h_a(V_2).
\]
Since \(a+z=L\), this is (8). The constant is sharp for this
class: at \(R=2\), take the finite series \(Z=X\), \(a=2\),
\(V_1=(1,X)\), \(V_2=(X,0)\). Both degrees are one,
\(\tau_1=1/2\), \(J=2\), and equality holds. This is a
nonnegative-series control, not an asserted natural H1 source.

Several precise consequences decide the next estimate to attempt.

- If both deficits \(s_i\) tend to infinity, \(J\) cannot stay bounded.
- If \(\tau_{s_1}\geq\tau_{s_2}\), then \(\tau_{s_1}J\geq1\).
  This excludes the strict finite test for equal degrees, and also for
  unequal degrees whose tails are equal across a coefficient gap.
- More generally, \(\tau_{s_2}/\tau_{s_1}\leq C\) gives
  \(\tau_{s_1}J\geq1/\max(1,C)\).
- A vanishing product for the selected column therefore requires
  \(\tau_{s_2}/\tau_{s_1}\to\infty\). In particular that column
  must eventually have smaller degree than its companion. Equal-degree
  columns with independent leading vectors keep their degrees under any
  invertible constant change of basis, so that operation cannot repair
  the balanced obstruction.

Thus a strict test on two proper columns requires the selected column's
tail to be **strictly smaller** than its companion's, not just a different
degree. These bounds do not cover a companion of degree \(R\).
A degree sum alone supplies neither a strict height nor a favorable
tail ratio.

There is a quantitative version, with an additional dependency. The
linked real-tail account uses its stated GT(6) composition to prove
\[
\tau_s\leq C(1+m(s))\rho^{-\delta m(s)},\qquad
\rho=\sqrt{32/27}>1,\quad C,\delta>0,
\tag{10}
\]
where \(m(s)\) is the minimum depth over **all** pd positions at or
after \(s\). Natural realizability makes that set recurrent; H1
makes its minimum tend to infinity. L683 alone does not supply (10).
If both deficits tend to infinity, put
\(m_* =\min(m(s_1),m(s_2))\). Since
\((1+u)\rho^{-\delta u}\) is eventually decreasing, (8) gives
\[
\log J\geq\delta\log(\rho)m_*
              -\log(1+m_*)-\log C.          \tag{11}
\]
Consequently the proposed estimate \(\log J=o(m(s_1))\) requires
\(m_*/m(s_1)\to0\). Comparable future depth floors rule it out.
This lower bound is not an estimate of the needed signed cancellation.

## An asymmetric repair that pays the wrong height

The strict asymmetric test is not empty as a real-series condition.
For \(Z=X/(3-X)\), \(a=2\), and \(R=5\), take
\[
V=(3-X,X),\qquad W=(X^4,0).
\]
Their determinant is \(-X^5\), both contacts are at least five,
and their heights are 12 and 32. Here \(L=4\), \(J=6\),
\(s_V=4\), \(s_W=1\), and
\[
\tau_4=4/27,\qquad \tau_1=1/2,\qquad \tau_4J=8/9<1.
\]
The selected column is strictly short. This rational series has binary
value \(+2\), not the required \(-2\); it is not a natural H1
example or a literal-word supplier. It shows why (8) must retain the
larger tail and cannot simply ban every asymmetric strict test.

There is a simple global pair with bounded \(J\). Let \(k<R\) be
the last zero position, set \(b=3^{O_k}\), and take
\[
V=(b,bZ_{<R}),\qquad W=(0,X^R).
\tag{12}
\]
Both columns have integral coefficients; \(V\) is primitive because
its coefficient of degree \(k\) in the second component is one.
Its determinant is \(bX^R\), its degree is \(k\), and
\[
J=\frac{a+Z_{<R}(2)}a\longrightarrow\frac La.
\tag{13}
\]
This evades (8) by giving the companion degree \(R\).
It does not supply the short column. Every coefficient of \(V\) is
nonnegative, so
\[
h_a(V)=b(a+Z_{<R}(2))=I_V>0.
\tag{14}
\]
For every actual natural prefix, \(2^R\mid I_V\), hence
\(h_a(V)\geq2^R\). This also follows with the states retained:
if \(\ell=R-k-1\), then the remaining steps are all ones and
\[
\frac{h_a(V)}{2^R}
 =\frac{y_R}{3^\ell}
 =\frac{y_{k+1}}{2^\ell}\in\mathbb Z_{>0},\qquad y_t=T^t(n)+1.
\tag{15}
\]
Before the first zero, \(V=(1,0)\) has the same obstruction,
because \(2^R\mid a\). More generally a nonzero contact column
with both polynomials coefficientwise nonnegative has positive
\(I_V=h_a(V)\), and cannot be strictly short for a natural source.
Adding a nonzero constant multiple of the companion in (12) raises
the degree to \(R\); it is not a repair preserving the deficit.

## Primitive order-basis interface

The
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/decoder_order_basis/construction|literal rational-input construction]]
supplies columns \(V_i=(Q_i,P_i)\) for the same \(Z\), with complete
integer contents removed, degrees \(d_i=\nu_i\),
\(\nu_1+\nu_2=R\), and determinant \(D_RX^R\), where \(D_R>0\).
Its basis assertion is over \(\mathbb Q[X]\), not a saturation
assertion over \(\mathbb Z[X]\). The original-source heights and
integers are exactly those in (4) and (6). Even if a removed content
is even, the resulting integral columns still give \(2^R\mid I_i\):
their formal contact and the odd denominators of the literal \(Z\),
rather than division of an old evaluated congruence, prove this.

Under the same qualified natural-H1 real convergence, if both basis
degrees are positive, they are both below \(R\), and (8) specializes to
\[
J_R=\frac{h_a(V_1)h_a(V_2)}{aD_R2^R},
\qquad
J_R\max(\tau_{\nu_1},\tau_{\nu_2})\geq1.
\]
Thus an equal-degree basis cannot meet the strict test (5), and unequal
degrees do not suffice when both tails are equal across a coefficient
gap. Complete contents cancel from \(J_R\), but not from either
primitive integer-height obligation. If one degree is zero, the other
is \(R\); this is outside the two-proper-column bound.

The basis has a separate two-short-column consumer: if both heights
were below \(2^R\), both integral values would vanish, contradicting
the nonzero determinant at two. That consumer does not use real
convergence. The one-short-column consumer (5) instead pays a real-tail
conditioning estimate for its companion. The construction supplies
neither pair of sufficient estimates.

Its
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/decoder_order_basis/_index|local and reset height tests]]
have different scopes. The local growth law fails on a family with
certified whole-future pd positions that subsequently reaches one;
these are not H1 seeds. The reset/lift failure holds at every natural
odd-run start \(t\). If \(T^t(n)+1=2^du\), with \(u\geq1\) odd, then at
\(R=t+d+1\) its two already primitive columns have
\[
h_a(V_1)=I_1=2^Ru,\qquad
h_a(V_2)=I_2=2^{R-1}(3^du+1).
\]
Neither is strictly short. These are positive original-prefix columns,
so they exhibit the same obstruction as (14); selection of arbitrarily
deep pd starts under H1 cannot change their height sign. No failure of
that reset construction rules out a different signed global reduction.
The combined missing implication is still a whole-H1 supplier at the
same original seed and contact, paying actual primitive heights and,
for the one-short-column route, genuine tail separation or a suitable
full-degree companion.

## Source boundary and remaining sketch

The [[../library/beckermann_labahn_2000_fraction_free_matrix_interpolants/_index|Beckermann--Labahn source]]
gives polynomial order bases over a field, with predictable degrees.
Definition 7.1, Table 2, and Theorems 7.2--7.3 on printed pages
132--136 were inspected for the specialization over \(\mathbb Q\).
Those statements construct the basis; they do not give the strict
weighted coefficient estimate in (5). Their input-size-dependent
complexity bounds are not such an estimate. No general proof from
that source is used in (5), (8), or (15), whose arguments are above.

The proof map is now explicit. Natural H1 supplies the literal binary
decoder and the qualified real convergence. A two-column construction
can supply contact and a nonzero determinant. To reach the G1 consumer
it must still select, on the **same** original-source order, a primitive
integral column with strict height and a companion with
\(\tau_sJ<1\). Every balanced strict estimate fails by (8);
positive original-prefix truncation fails by (14). Neither failure is a
counterexample to the desired implication or to an asymmetric signed
construction. No estimate achieving the latter has been obtained.

The [[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/decoder_determinant_conditioning/positive_schur|positive Schur alternative]]
tries a different exact operation. It supplies nonvanishing and binary
contact but leaves a primitive numerator height gap, with an infinite
changed-carrier control deciding against a supplier from its analytic
and valuation hypotheses alone.

The target has no known slack: positive-natural H1 exclusion is
equivalent-strength to L527 through the tier-0 L601/L687 interfaces.
No link of that exclusion is closed here. Retrying bounded conditioning
on two growing deficits, or constant reduction on balanced degrees,
cannot help. A credible continuation must exploit actual tail separation
and signed literal coefficients, use a full-degree companion with a
different short column, or supply a different arithmetic mechanism.
All still owe the original \(a=n+1\); reanchoring cannot replace it
without paying the transport.

The keyhole bridge keeps both signs of \(2^A-3^K\), the collision
\(\{0,1\}\), and NatKR/EZ distinct from L568 Read. The consolidation
direction (S) and per-rung export direction (T) are unchanged. Neither
L714 nor any of its conjuncts is used as a proved premise.
