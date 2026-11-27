---
name: theory/g1_tower/L3717_ordered_character_corrections/_proof
desc: Ordered-cone Jensen normalization, exact full-pair descent and positive-real energy, and finite weighted moment certificates.
tags: []
sources: []
created: 2026-10-27T13:06:00Z
updated: 2026-10-27T13:25:50Z
---

# theory/g1_tower/L3717_ordered_character_corrections/_proof

All assertions here are author-recorded. Integrals use probability Haar
measure on the time circle and the product of prime circles. Write
\(\chi(r)=\prod_p U_p^{v_p(r)}\) for a positive rational \(r\).
Every polynomial involves finitely many primes, while all prefixes can be
placed in this single common product space. Multiplication of monomials
\(s^t\chi(r)\) adds time and multiplies rational labels; no carry is reduced
modulo a prime or identified with a different character.

## The cone and its normalization

Let

$$
\mathcal C=\{(t,r):t>0\}\cup\{(0,r):r>1\}.
$$

It is closed under multiplication, contains exactly one of a nonidentity
character and its inverse, and no product of its elements is the identity.
Consequently powers of a polynomial supported in \(\mathcal C\) have zero
constant monomial.

If a finite polynomial \(f\) has constant monomial one and remaining
support in \(\mathcal C\), it has nonnegative time powers and

$$
\int\log|f_0(U)|\,dU\geq0.                         \tag{1}
$$

Indeed the exponent vectors \(v\) of its nonconstant zero-time monomials
satisfy \(\sum_p v_p\log p>0\). There is an integer vector \(b\) with
\(b\cdot v>0\) for all these finitely many vectors: approximate a large
positive multiple of \((\log p)_p\). For fixed \(U\), substitute
\(U_p z^{b_p}\) into \(f_0\). This is a polynomial in \(z\) with constant
one, so one-variable Jensen gives nonnegative circle logarithmic mean.
Integrate in \(U\), using Haar invariance under these rotations, to obtain
(1). The logarithm of a nonzero Laurent polynomial is integrable; this
also follows by iterating the one-variable polynomial logarithm formula.
Time Jensen gives \(\int\log|f|\geq\int\log|f_0|\).

This is the parameter-Hardy normalization. It does not make \(f\) a
polynomial at the origin of the original spatial bidisk, and \(f_0(U)\)
need not be identically one. Products preserve the cone and (1).

## Full weight and polynomial descent

Let \(g=qG\) and

$$
w=|q|^2+|g|^2=e+P+\overline P,\qquad e=\int w>0,
\quad \operatorname{supp}P\subset\mathcal C.       \tag{2}
$$

This decomposition retains all nonconstant zero-time coefficients, as
well as every positive time coefficient of both products. Set
\(B=\|P\|_2^2\) and \(C=\int w|P|^2\). For \(P\ne0\), \(C>0\), and

$$
E\bigl(q(1-(B/C)P)\bigr)=e-B^2/C.                \tag{3}
$$

Here \(E(h)=\|h\|_2^2+\|hG\|_2^2\). To verify (3), use
\(\int wP=B\) and expand the complete square. If
\(\mu_j=\int w^j\), vanishing of \(\int P^k\), \(k\geq1\), gives

$$
B=(\mu_2-e^2)/2,\qquad
C=(2\mu_3-3e\mu_2+e^3)/6.                        \tag{4}
$$

One may repeat (3) on its full new pair. Each nonconstant weight gives a
strict decrease; this statement includes no rate as the source cut grows.
In a larger finite span with directions \(D_j\) supported in the cone,
the complete Gram matrix is
\(A_{ij}=\langle qD_i,qD_j\rangle+\langle gD_i,gD_j\rangle\).
The same expansion gives \(e-b^*A^{-1}b\), with
\(b_i=\langle qD_i,q\rangle+\langle gD_i,g\rangle\), on independent
columns. Thus mixed products of directions remain fully charged.

## Positive-real correction and its mean

Put \(H=e/(e+P)\). On the boundary,
\(\operatorname{Re}(e+P)=(e+w)/2\geq e/2\). The same lower bound
holds in the time disk by the harmonic minimum principle, so \(H\) is
time analytic and \(|H|\leq2\).

The global constant coefficient of \(H\) and both logarithmic means need
justification, since its time-zero row is not constant. Let

$$
L=e+\|P\|_1,\quad D=2L^2/e,\quad
Z=1-(e+P)/D,\quad r=1-e/D,\quad
\eta^2=1-e^2/(4L^2)<1.
$$

Then \(|Z|\leq\eta\), and every nonconstant monomial of \(Z\) lies in
the cone. The global constant coefficient of \(Z^j\) is \(r^j\).
The uniformly convergent geometric series yields

$$
H=(e/D)\sum_{j\geq0}Z^j,\qquad \int H=1.
$$

The uniformly convergent logarithm series gives constant coefficient
\(\log D+\log(1-r)=\log e\) for \(\log(e+P)\). Thus
\(\int\log|H|^2=0\). The argument applies to the time-zero row also:
\(\operatorname{Re}(e+P_0)\geq e/2\), and its nonconstant character
support still lies in the cone. Therefore \(\int\log|H_0|^2=0\).

Since \(PH=e(1-H)\), (2) gives the pointwise identity

$$
w|H|^2=e(2\operatorname{Re}H-|H|^2).
$$

Using \(\int H=1\) and \(\|H-1\|_2^2=\|H\|_2^2-1\), it follows that

$$
E(qH)=e(2-\|H\|_2^2)=e(1-I),\qquad
I=\int\frac{|P|^2}{|e+P|^2}.                       \tag{5}
$$

In particular \(I<1\); the weight is positive almost everywhere and
\(H\) is nonzero. The separate bound
\(\|qH\|_2^2\leq4\|q\|_2^2\) does not pay the product term in (5).

## Explicit normalized polynomial approximants

For \(k\geq0\) set \(\beta_k=1-r^{k+1}\) and

$$
H_k=\frac{e}{D\beta_k}\sum_{j=0}^k Z^j.
$$

Its constant monomial equals one and all other support lies in the cone.
The geometric tail, \(|H|\leq2\), and \(0\leq r\leq\eta<1\) give

$$
\|H_k-H\|_\infty\leq\frac{4\eta^{k+1}}{\beta_k},\qquad
\sqrt{E(qH_k)}\leq\sqrt{E(qH)}+
\sqrt e\,\frac{4\eta^{k+1}}{\beta_k}.              \tag{6}
$$

Every \(qH_k\) obeys (1), because its constant monomial is one and its
other support lies in the cone. Formula (6) controls both norms and every
terminal coefficient. It is an explicit finite construction, without a
claim that the required degree is uniformly small.

## Weighted moment certificate

Let \(Y=|e+P|^2\geq e^2/4\), and
\(\nu_j=\int|P|^2Y^j=\|P(e+P)^j\|_2^2\). For any real polynomial
\(A\),

$$
I-\left(2\int|P|^2 A(Y)-\int|P|^2Y A(Y)^2\right)
=\int\frac{|P|^2}{Y}(1-YA(Y))^2\geq0.             \tag{7}
$$

Restrict \(\deg A<k\). Completing the square gives
\(D_k=b_k^TM_k^{-1}b_k\), with
\((M_k)_{ij}=\nu_{i+j+1}\), \((b_k)_i=\nu_i\).
For a singular matrix take the supremum in (7), equivalently discard
dependent functions in \(L^2(|P|^2Y)\). For \(P=0\), set \(D_k=I=0\).
Nested polynomial spaces give increasing \(D_k\leq I\).
Since \(Y\) is bounded above and away from zero, polynomials approximate
\(1/Y\) uniformly (for example its geometric series about any larger
constant). Equation (7) then gives \(D_k\uparrow I\).
Combining this with (5) proves

$$
E(qH)\leq e(1-D_k).                                \tag{8}
$$

All moments in this certificate are norms of complete signed polynomials.
Its convergence holds for each fixed pair. A cofinal H1 source estimate
on the joint growth of the cut and level is an additional, open input.
