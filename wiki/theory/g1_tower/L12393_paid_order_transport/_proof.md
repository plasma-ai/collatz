---
name: theory/g1_tower/L12393_paid_order_transport/_proof
desc: Full odd-dual order restriction and explicitly paid metric transport.
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# theory/g1_tower/L12393_paid_order_transport/_proof

***

## Class conventions

For an integral formal source F, put
K(n,N)={(Q,R) in Z[z]^2: deg Q<=n, deg R<n, QF-R=0 mod z^N}.
At common grade G>=n and weight wc>0 embed it as
J_G(U)=(wc coeff_G(U),I_G(U)), I_G=3^G(Q(2/3),R(2/3)).
For a fixed integer C and absolute t, the difference lattice has
f_G=aC+b divisible by2^(t+1); the odd class has f_G=2^t mod2^(t+1).
All duals are intrinsic to the corresponding real span. The same finite
class algebra works for a fixed two-adic C using the stated congruences.

Let lambda be the entire primal minimum and mu the minimum of
{v in Gamma*: <v,tau> in Z+1/2}. Then every primal/odd-dual pairing
has absolute value at least1/2, so lambda*mu>=1/2. These are the same
full classes whose grade inclusions are organized by
[[theory/g1_tower/L12392_nested_value_class_duality/_index|L12392's common-metric extension formula]].
No subset of integral directions is substituted for either minimum.

## Metric and complete-prefix transport

If a linear injection T maps the entire old class into the new class,
maps its difference lattice into the new difference lattice, and has
operator norm at most L, then lambda_new<=L lambda_old. For every new
odd dual v, T*v belongs to the old odd dual. Hence mu_old<=L||v||,
and mu_new>=mu_old/L.

For z^s transport the coefficient map is a padded shift times wc'/wc,
and the image map is multiplication by2^s*3^(G'-G-s). Thus

    L=max(wc'/wc,2^s*3^(G'-G-s)), t'=t+s.

Every coefficient layout is assumed to fit its stated grade. If the
power of3 is negative, the exact integral images have the required
divisibility; multiplication by an odd rational unit preserves the binary
character. In particular G'=G+s,wc'=wc gives L=2^s; taking
wc'=2^s wc makes the norm scale exactly by2^s. The potential
Theta=2^(t+1)mu cannot decrease in either case. The guaranteed margin
t-bit_length(floor(sqrt(2)*lambda)) loses at most b-s whenever L<=2^b
with integer b>=0. Primitive original-image direction is unchanged.
Multiplication of a whole class by2^q pays a norm factor2^q and
valuation increase q; it also cannot decrease Theta or the guaranteed
margin. These are paid comparisons, not strict gain assertions.

The ambient coefficient/joint norm conversion is

    wc ||v||_2 <= ||J_G(v)||_2 <= B_G ||v||_2,
    B_G^2=wc^2+(9^(G+1)-4^(G+1))/5.

The two evaluation rows have disjoint supports; the longer row has
squared norm sum_(i=0..G)4^i9^(G-i). Consequently the corresponding
dual minima obey mu_coeff/B_G<=mu_joint<=mu_coeff/wc. A theorem in an
unweighted coefficient metric cannot be applied without this conversion
or a proved sharper bound on the contact subspace.

For a complete bank change F_orig=P+2^E z^a F_local, deg P<a, let
H=3^a P(2/3), so 3^a C_orig+H=2^(a+E) C_local. The exact lift is

    (Q,R) -> (Q,QP+2^E z^a R),
    (A,B) -> (3^a A,H A+2^(a+E) B).

Grades and contact orders increase by a, and the value order by a+E.
A safe norm debit is

    max((wc_orig/wc_local)(1+||P||_1+2^E),
        ||[[3^a,0],[H,2^(a+E)]]||_op).

The first term follows from the convolution l1/l2 bound, the second
from the exact image map. The final image gcd is
gcd(3^a A,H A+2^(a+E)B), never a presumed local divisor. This proves
the complete-prefix variant of the injection bounds.

## Entire order restriction and reverse Schur formula

Keep n,G,wc,t fixed. An extra contact row is r(U)=[QF]_N. Put
W=span(Gamma) intersect ker r and Gamma'=Gamma intersect W.
Assume the odd class meets W and choose tau' in that intersection.
The new full odd dual is exactly the orthogonal projection of the old
one onto W. To prove surjectivity, extend any integral functional on
the primitive sublattice Gamma' over an integer basis of Gamma. It
pairs half-integrally with tau', hence with tau since tau'-tau is in
Gamma. Restriction gives the converse inclusion.

Extend a basis of Gamma' by a quotient basis. Let the full Gram matrix
have block rows (A,B) and (B',D), put S=D-B'A^(-1)B, and express tau' in child-basis
coordinates alpha. The block inverse identity gives exactly

    mu_new^2=min_(m integral, m.alpha in Z+1/2) m'A^(-1)m,
    mu_old^2=min_(same m, j integral)
       [m'A^(-1)m+(j-B'A^(-1)m)'S^(-1)(j-B'A^(-1)m)].

This includes every old head and every integral extension. For one
row the nearest integer j costs at most1/(4S), proving
max(0,mu_old^2-1/(4S))<=mu_new^2<=mu_old^2.
If r(Gamma)=gZ and h is the Riesz vector of r on the old real span,
the quotient generator has perpendicular length g/||h||, so
S=g^2/||h||^2. Class survival is exactly g dividing r(tau); when it
fails, first choose a surviving valuation and pay that change.
A dependent row removes no direction.

For several independent rows the extension term is distance to the
complete quotient dual lattice, whose Gram is S^(-1). Its covering
radius rho therefore gives mu_new^2>=mu_old^2-rho^2. For any lattice
basis, nearest-plane rounding bounds rho^2 by one quarter of the sum
of the Gram-Schmidt squared lengths; a unimodular basis reduction
preserves this valid bound. None of these uniform bounds is assumed
useful under H1.

## Literal zero walls and resets

Write F=A0+z^e B0. At n<=e all contact rows below e use QA0 and the
complete head is R=[QA0]_<n. Once contact through order e is imposed,
QA0-R=z^e S0. The next row is [QA0]_N for N<e and, for N>=e,

    [QF]_N=[QB0]_(N-e)+(S0)_(N-e).

If n>e the same second identity uses the FULL R=[QF]_<n; its head
must not be replaced by [QA0]_<n. The polynomial S0 and the positive
Gram complement S are distinct objects. Evaluating this row on every
old basis vector, every extension vector and the offset gives precisely
the integral quotient used above. At a grade extension the quotient is
(q_(n+1),[QF]_n), retaining the relaxed head row. A zero newest source
coefficient does not delete earlier convolution entries.

## Verification record and limits

Author-recorded complete algebraic proof. The orthogonal and coupled
controls give respectively equal minima and sharp loss1/4. Exact matched
source and whole-block tests are in
[[research/spine_potential/g1_tower_kill_l527/direct_confluence/complete_classes/finite_tests|the finite transport account]].
They do not prove or refute an eventual H1-conditioned gain.
