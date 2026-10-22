---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/ideal_relation/integer_valued_carrier
title: "Division on the full carrier and on its marked integral lift"
desc: |
  Full-carrier integer-valued polynomials have an exact first-denominator
  degree above the carrier rank. Divided differences repair quotient
  transfer at a further degree cost. Marked division can be cheaper but
  still loses transfer; a global characteristic-polynomial certificate
  retains the entire conductor charge.
tags: []
sources: []
created: 2026-10-21T04:40:00Z
updated: 2026-10-21T04:40:00Z
---

# Division on the full carrier and on its marked integral lift

***

**Standing and purpose.** These are author-recorded arguments by Plasma AI
for the [whole-conductor extraction attempt](_index.md). The proposed
operation was to divide polynomial values at the integral witness,
preserve the original quotient, and obtain conductor multiplicity at
less than its height cost. Three choices are examined below: a uniform
calculus, a polynomial chosen for the particular witness, and a
globally integral characteristic-polynomial construction. Their exact
degree, transfer and height calculations do not give the required
conductor estimate. No integral survivor is excluded.

Use the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/torsion_carrier/_index|complete
carrier and its original quotient]], with
\[
 \mathcal O/(h,\beta)=\mathbb Z/g\mathbb Z,\qquad
 g=\gcd(\Delta,\rho),\qquad
 \gamma=h^{-1}\beta,\qquad q_w=|\Delta|/g.
\]
On the positive integral target \(q_w=1\), \(\gamma\in\mathcal O\),
and \(J=(h,\beta)=(h)\). No field or integral-closure hypothesis is
imposed on \(\mathcal O\). Its rank is \(K\).

## The full algebra at an odd prime

For every odd prime \(p\), the carrier's basis-transversal formula
shows that
\[
 \mathcal O_{(p)}
   =\mathbb Z_{(p)}[\eta]
   \simeq \mathbb Z_{(p)}[Y]/(Y^K-2^A).                       \tag{1}
\]
Indeed \(1,\eta,\ldots,\eta^{K-1}\) differ from its integral basis
by a permutation and powers of 2, which are units at \(p\).
Thus (1) keeps every torsion component.

Call \(f\in\mathbb Q[X]\) integer-valued on \(\mathcal O\) if
\(f(a)\in\mathcal O\) for every \(a\in\mathcal O\).
If a coefficient denominator contains \(p\), choose the largest
denominator valuation \(r\ge1\) and set \(F=p^r f\).
Its reduction \(\overline F\) is nonzero and vanishes at every
element of \(\mathcal O/p\mathcal O\).
Evaluation at \(\eta\) rules this out when \(\deg f<K\).
When \(\deg f=K\), that evaluation forces
\(\overline F=c(X^K-2^A)\); evaluation at 0 then forces \(c=0\).
Consequently
\[
 \deg f\le K,\ f(\mathcal O)\subseteq\mathcal O
       \quad\Longrightarrow\quad f\in\mathbb Z[1/2][X].       \tag{2}
\]
This is a necessary condition, not a characterization at 2.
For \(K\ge2\), \(K<A<2K\) implies
\(\lceil\sqrt A\rceil\le K\). In the proposed low-degree range
there is therefore no odd scalar coefficient denominator to remove.
Powers of 2 are units modulo the original \(g\).

At a prime \(p\mid g\), the exact first degree is available. Put
\[
 e=p^{v_p(K)},\qquad \kappa=K/e,\qquad
 f=\operatorname{ord}_{\kappa}(p),\qquad Q=p^f,               \tag{3}
\]
using \(f=1\) when \(\kappa=1\). Since \(2^A=3^K\bmod p\),
scaling \(\eta=3Y\) gives
\[
 R_p=\mathcal O/p\mathcal O
       \simeq\mathbb F_p[Y]/((Y^\kappa-1)^e).                 \tag{4}
\]
The irreducible factors of \(Y^\kappa-1\) have degrees dividing
\(f\), and some factor has degree \(f\): take a primitive
\(\kappa\)-th root in an algebraic closure and its Frobenius orbit.
For \(\kappa=1\) the factor is \(Y-1\).

By the Chinese remainder theorem, (4) is a product of algebras
\(\mathbb F_{p^{f_i}}[\epsilon]/(\epsilon^e)\), with \(f_i\mid f\)
and at least one \(f_i=f\). This description also follows directly
in a factor \(\mathbb F_p[Y]/P(Y)^e\): separability makes \(P'\)
a unit, so successive Newton corrections lift the residue of \(Y\)
to a root \(\theta\) of \(P\). Then \(Y-\theta\) generates the
nilpotent ideal, and dimension \(ef_i\) gives the displayed algebra.
This uses a finite nilpotent lifting argument, not an integral-closure
assumption on the characteristic-zero carrier.

Write \(U(X)=X^Q-X\). The ideal of polynomials in \(\mathbb F_p[X]\)
vanishing on every element of \(R_p\) is exactly
\[
                             (U^e).                         \tag{5}
\]
For sufficiency, \(U(a)\) lies in the nilradical, whose \(e\)-th
power is zero. For necessity, pass to a factor
\(\mathbb F_Q[\epsilon]/(\epsilon^e)\).
For every \(a\in\mathbb F_Q\), expansion of \(F(a+\epsilon)\)
forces its Hasse coefficients of orders \(0,\ldots,e-1\) to
vanish. Thus \((X-a)^e\mid F\) for every \(a\), proving (5).

It follows that the least possible degree of an integer-valued
scalar polynomial with a \(p\)-denominator is
\[
                             N_p=eQ.                        \tag{6}
\]
The lower bound applies to any coefficient denominator valuation
by the primitive reduction preceding (2). It is attained by
\(U^e/p\), since \(U^e(\mathcal O)\subseteq p\mathcal O\).
Because \(\kappa\mid Q-1\), including the convention at
\(\kappa=1\),
\[
                         eQ\ge K+e>K.                       \tag{7}
\]
Primes dividing \(K\) are included, not removed as exceptions.

## A genuine quotient-preserving repair

Integer-valuedness alone does not define a function on \(\mathcal O/J\).
When \(e=1\), the polynomial \(U/p\) is integer-valued on the full
carrier, but the equal-quotient elements 0 and \(g\) give
\[
 \frac{U(g)}p=\frac gp(g^{Q-1}-1),\qquad
 v_p\!\left(\frac{U(g)}p\right)=v_p(g)-1.                    \tag{8}
\]
Thus it loses one layer of the original prime-power conductor.

A sufficient repair is to require the polynomial divided difference
\[
       \partial f(X,Y)=\frac{f(X)-f(Y)}{X-Y}
\]
to be integer-valued on every pair in \(\mathcal O\), including
the diagonal, where it equals \(f'\).
Then for every ideal \(I\) and \(a-b\in I\),
\[
             f(a)-f(b)=(a-b)\partial f(a,b)\in I.             \tag{9}
\]
This gives the exact transfer to the original \(J\), without
projecting to a factor or dropping a prime-power layer.

For this stronger class the least first-\(p\)-denominator degree is
exactly
\[
                            M_p=(e+1)Q.                    \tag{10}
\]
Here is its proof. The scalar polynomials \(V\) over \(\mathbb F_p\)
for which both \(V\) and \(\partial V\) vanish on \(R_p\) and
\(R_p^2\), respectively, form the ideal \((U^{e+1})\).
Necessity follows by evaluating \(V(a)\) and
\(\partial V(a+\epsilon,a)\) in the maximal-degree factor.
The latter expansion detects Hasse orders \(1,\ldots,e\), so
each \(a\in\mathbb F_Q\) has multiplicity at least \(e+1\).
This argument includes \(e=1\), when the divided difference is
evaluated on the diagonal.

For sufficiency, \(U(a)\) and \(U(b)\) belong to the same
nilradical \(N\), and \(N^e=0\). The identity
\[
 \partial(U^{e+1})(a,b)
  =\partial U(a,b)\sum_{j=0}^{e}U(a)^{e-j}U(b)^j
\]
therefore vanishes. Multiplication by any polynomial preserves
the two vanishing properties. Primitive reduction now proves
the degree lower bound, and the polynomial
\[
                         \Phi_p(X)=\frac{U(X)^{e+1}}p        \tag{11}
\]
attains it over \(\mathcal O\), including (9).

This is a successful transfer repair, but not a quantitative extractor.
Its scalar degree exceeds \(K\); the divided difference has total
degree \(M_p-1\). The numerator coefficient sum is at most
\(2^{e+1}\), and that of its divided difference is at most
\(M_p2^{e+1}\).
For an element \(\alpha\) whose \(K\) complex embeddings have
absolute value at most \(H_\alpha\ge1\),
\[
 |\sigma(\Phi_p(\alpha))|
    \le \frac{2^{e+1}H_\alpha^{M_p}}p.                      \tag{12}
\]
The multiplication norm has the corresponding \(K\)-th power
upper bound and may be zero. These costs do not provide a nonzero
certificate with the required height. For the normalized integral
witness, the balanced-basis bound gives the explicit available estimate
\[
 H_{\gamma_*}<\frac43 K^2 H\,2^W,\qquad H=2^A/\Delta,
\]
on positive cells. Each balanced basis monomial has embedding
absolute value below 2. The spread \(W\) remains unbounded.

## Division chosen for the marked witness

For a particular \(\alpha\in\mathcal O\), the first
\(p\)-denominator degree can be smaller. Let \(\mu_{\alpha,p}\)
be its monic minimal polynomial in the finite algebra \(R_p\).
The least possible degree of a rational polynomial with a
\(p\)-denominator whose value at \(\alpha\) is integral is
\(\deg\mu_{\alpha,p}\le K\).
Primitive reduction proves necessity; any integer coefficient lift
\(\widetilde\mu\) gives the integral value
\(\widetilde\mu(\alpha)/p\), proving attainability.
The same statement over \(\mathcal O_{(p)}\) requires only local
integrality and concludes only local integrality.

This replacement still fails quotient transfer. Suppose \(p\mid g\)
and \(p\nmid K\). Then \(R_p\) is a product of fields, so
\(\mu_{\alpha,p}\) is squarefree. Its image
\(\lambda=\alpha\bmod(p,h)\in\mathbb F_p\) is a root, and
\(\mu'_{\alpha,p}(\lambda)\ne0\).
Both values at \(\alpha\) and \(\alpha+g\) are integral. Let
\(s=v_p(g)\), let \(\pi_p:\mathcal O\to\mathbb Z/p^s\mathbb Z\)
be the original quotient followed by its primary projection, and
choose an integer representative \(\lambda_g\) of \(\pi_p(\alpha)\).
Taylor expansion gives
\[
 \pi_p\!\left(
  \frac{\widetilde\mu(\alpha+g)-\widetilde\mu(\alpha)}p\right)
  =\frac gp\,\widetilde\mu'(\lambda_g)\pmod{p^s}.
                                                               \tag{13}
\]
All terms of order at least two contain \(g^2/p\).
The displayed difference has valuation \(v_p(g)-1\), so the two
equal-quotient lifts have different images after division.

For a concrete full-rank control, use
\((1,1,1,2,1,1,4)\), with \(\Delta=-139\), \(\rho=2363\)
and \(g=139\). In the complete power basis, the reduction of
\(\gamma=h^{-1}\beta\) is
\[
          (111,12,61,23,9,50,17)\pmod{139}.
\]
The determinant of the columns \(1,\gamma,\ldots,\gamma^6\)
is \(129\bmod139\), and its monic minimal polynomial is
\[
 X^7+57X^6+50X^5+38X^4+7X^3+83X^2+81X+77.                  \tag{14}
\]
Its quotient value is \(\lambda=40\). Thus denominator one and
the exact primitive unit itinerary do not, without the positive
target sign, supply degree below \(K\) or a divided-quotient map.
This attained minus control is not a positive integral survivor.

## A global certificate and its exact height charge

The failure of local division does not remove global integrality
from the target. A concrete global replacement is as follows.
For any \(\alpha\in\mathcal O\), let \(\chi_\alpha\in\mathbb Z[X]\)
be the characteristic polynomial of multiplication by \(\alpha\).
Reduce its coefficients modulo the original \(g>1\), keeping
the leading coefficient 1, to a monic polynomial \(P\) with
coefficient height \(B\le g/2\). The oddness of \(g\) removes
rounding ties. Write
\[
              \chi_\alpha=P+gC,\qquad P(\alpha)=-gC(\alpha).
                                                               \tag{15}
\]
The latter equality is Cayley--Hamilton applied to multiplication,
then to the element 1. Therefore
\[
 \frac{P(\alpha)^2}{g}\in g\mathcal O,\qquad
 D=N\!\left(\frac{P(\alpha)^2}{g}\right)
     =g^K N(C(\alpha))^2.                                    \tag{16}
\]
This uses actual global integrality, retains the original whole \(g\),
and supplies a nonlinear integer certificate when the norm is nonzero.
Its polynomial degree is \(2K\), its rank is \(K\), and its
guaranteed conductor multiplicity is \(K\), not quadratic in a
small auxiliary degree.

The canonical choice has paid the whole conductor charge. If
\(|\sigma(\alpha)|\le H_\alpha\), the direct size comparison gives
\[
 |D|\le
 \left(\frac{B^2(K+1)^2H_\alpha^{2K}}g\right)^K.
\]
Nonvanishing and \(g^K\mid D\) would imply only
\[
                         g\le B(K+1)H_\alpha^K.              \tag{17}
\]
With the available \(B\le g/2\), this supplies no upper bound
independent of \(g\). More precisely, (16) displays the full
factor \(g^K\) explicitly; the remaining norm is an integer.
A useful size saving would need a new estimate forcing that integer
to vanish, together with a proved useful alternative for vanishing.
Neither follows from coefficient reduction.

At the attained minus control the certificate in (16) is nonzero;
its divisibility is genuine and its height is compatible with (17).
For \((2)^5\), \(\gamma\) has zero components and the certificate
vanishes. A zero norm is not a short binomial. The rational controls
do not meet the global-integrality premise. No polynomial selected
in this construction has the degree, nonvanishing and height
properties required by the original sufficient certificate.

## The positive integral height does not rescue the degree cost

The available height can be sharpened on the actual target before
assessing (16). This is a height check on that construction, not a
replacement of global integrality by bounded size.
In the existing balanced basis put \(f_q=\lfloor Aq/K\rfloor\).
The cyclic differences of the normalized coefficient exponents are
\[
 c_{q+1}-c_q=f_{q+1}-f_q-e_{K-2-q\bmod K}.
\]
The wrap uses \(f_K=A\) and \(c_K=c_0\).
Each difference is at most 1, and can be positive only at one of
the \(A-K\) positions with \(f_{q+1}-f_q=2\).
A cyclic range is at most the sum of the positive increments. Hence
\[
                              W\le A-K.                    \tag{18}
\]
No bounded-spread or bounded-run restriction has been assumed.

For a nontrivial positive integral word, the integer-entrance argument
gives odd integer states. None is 1: its next state would again be 1
with exponent 2, and primitivity would give the excluded word \((2)\).
Thus all states are at least 3. Multiplying the exact unit equations
and using \((10/3)^4<2^7\) gives
\[
       2^A=\prod_i(3+1/x_i)\le(10/3)^K<2^{7K/4}.
\]
Use the qualified
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 width input]]
\(H<1024K^{14}\), retaining its tier-1 derivation and Rhin
source-proof and computation qualifications. The available coordinate
bound and the embedding sizes of the balanced monomials then give
\[
 \max_\sigma|\sigma(\gamma_*)|
     <\frac43 K^2H2^W
     <2^{A-K+11}K^{16},\qquad
 \log_2g>A-10-14\log_2K.
\]
Here \(g=\Delta\) uses global denominator one.
Consequently, for \(K\ge32768\),
\[
                 \max_\sigma|\sigma(\gamma_*)|<g^{7/16}.
                                                               \tag{19}
\]
Indeed the difference between the upper logarithm and
\((7/16)\log_2g\) is less than
\[
 -K/64+123/8+(177/8)\log_2K.
\]
For \(2^j\le K<2^{j+1}\), \(j\ge15\), negativity follows
from \(8\,2^{j-6}>123+177(j+1)\). At \(j=15\) the two
sides are 4096 and 2955. Doubling the right side exceeds its
next value by \(123+177j>0\), proving the induction.
The same bound holds for the absolute values of the integer
coordinates, using the stronger coordinate estimate directly.
The range \(K<32768\) is not addressed by (19); no new finite
exclusion is claimed.

This gives a concrete conditional test for a polynomial in the
integer coordinates. If \(F\) has integer coefficients, degree at
most \(D\), coefficient sum at most \(B_F\), and
\(g^M\mid F(\gamma_*)\ne0\), then
\[
                   M\le 7D/16+\frac{\log B_F}{\log g}.       \tag{20}
\]
A minor of degree \(D=m(m+1)\) with the intended multiplicity
\(M=D/2\) and \(B_F<g^{D/16}\) would therefore vanish.
It must instead come with a nonvanishing proof or a useful
binomial alternative to that vanishing. Equation (20) constructs
neither expression nor divisibility.

For the canonical characteristic polynomial, even this stronger
height does not repair the cost: \(N(P(\gamma_*))\) has degree
\(K^2\) in the marked coordinates before its coefficient costs,
whereas its guaranteed conductor multiplicity is only \(K\).
Moreover the reduced coefficients can already have height \(g/2\).
The exact identity (16) remains the controlling obstruction.
The [selected tensor minors](selected_tensor_minors.md) have the
more favorable degree shape, but their original-gcd divisibility
fails on the stated integral control. Better positive height alone
does not supply the missing arithmetic transfer. The bound (19)
and consumer (20) leave the quantitative extraction link open.

## Controls, post-mortem and remaining implication

The mandatory original \((g,q_w)\) pairs remain
\((5,59),(1,26207),(139,1),(1,1),(781,1)\).
The full determinant at \((6,10)\) is still \(-295\).
At \(g=1\) there is no conductor prime. For the noncoprime
control, the uniform degrees in (6) and (10) are 25 and 50;
at the minus control they are 19321 and 38642.
For the repeated trivial word, they are 11 and 22 at prime 11,
and 71 and 142 at prime 71.
The first marked-witness degrees at these four nontrivial prime
instances are respectively \(3,7,2,2\).
The repeated word is nonprimitive and lies on \(A=2K\).

Ramification has an explicit control too: \((2)^{20}\) has
\(5^3\mid g\), \(e=5,\kappa=4,Q=5\). The null degree is 25
and the divided-difference degree is 30. In
\(\mathbb F_5[\epsilon]/(\epsilon^5)\), dropping the nilpotent
power makes \(X^5-X\) nonzero at \(\epsilon\); keeping only
the first null power leaves divided difference
\(-\epsilon^4\ne0\) at \((\epsilon,0)\).

**Post-mortem.** The uniform calculus fails the degree requirement,
although divided differences do repair its transfer. The marked
calculus lowers degree but still loses a conductor layer on equal
quotient lifts. Global characteristic reduction finally keeps
integrality and whole-conductor divisibility, but (16) charges that
divisibility in full and has no nonvanishing alternative.
These are failures of the stated constructions, not of all
polynomial methods.

The [coprime-denominator family](conductor_local_integrality.md)
also shows why replacing global integrality by integrality at all
original-conductor primes would lose the target condition, even
at arbitrarily high precision. A replacement must exploit the
globally integral marked lift before taking that localization.
For an auxiliary polynomial it still owes a construction with
small coefficients and degree, a nonzero certificate or a genuine
binomial alternative, all-component divisibility, and a saving
after every height and sign cost. No such supplier is selected
by these calculations; the hardest quantitative link is unchanged.

The [evidence description](evidence/_index.md) specifies the exact
finite controls and their coverage. The general degree and transfer
statements rest on the proofs above, not on a finite census.
