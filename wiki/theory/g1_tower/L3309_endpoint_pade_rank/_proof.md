---
name: theory/g1_tower/L3309_endpoint_pade_rank/_proof
desc: Consecutive formal convergents supply the endpoint monomial determinant and span the bounded-degree module.
created: 2026-10-27T20:02:51Z
updated: 2026-10-27T20:02:51Z
---

# theory/g1_tower/L3309_endpoint_pade_rank/_proof

Let f(X)=Phi(1/X) in Q((X^(-1))). Apply the ordinary formal continued
fraction algorithm at infinity. Its first polynomial part is constant;
every subsequent polynomial part has positive degree. The algorithm
cannot terminate, since termination expresses f as a rational function.
Write its convergents p_n/q_n and d_n=deg q_n. The elementary recurrences
give strictly increasing d_n tending to infinity and

$$
 p_nq_{n-1}-p_{n-1}q_n=(-1)^{n-1}.
$$

The numerator degrees are at most the denominator degrees, because
f is bounded at infinity. Let f_(n+1) be the next complete quotient.
Its degree is d_(n+1)-d_n, and substitution in the recurrences gives

$$
 f=\frac{p_nf_{n+1}+p_{n-1}}{q_nf_{n+1}+q_{n-1}},
 \qquad
 \operatorname{ord}_{X^{-1}}(f-p_n/q_n)=d_n+d_{n+1}.
$$

For the order calculation, the numerator of the difference is a
nonzero constant. The denominator degrees are d_n and d_(n+1);
there is no leading cancellation in q_n f_(n+1)+q_(n-1), since
d_(n+1)>d_(n-1).

Define A_n(Z)=Z^d_n p_n(1/Z), B_n(Z)=Z^d_n q_n(1/Z).
They have degree at most d_n and B_n(0) is nonzero. At D=d_n the pairs

$$
 (A_n,B_n),\qquad
 Z^{d_n-d_{n-1}}(A_{n-1},B_{n-1})
$$

have contact at least 2D. For the second pair the predecessor contact
d_(n-1)+d_n gains d_n-d_(n-1) from the extra power of Z. Their
determinant is exactly plus or minus Z^(2D). Rational denominator
clearing preserves a nonzero scalar multiple of this monomial and
produces integral source rows. At every nonzero rational evaluation
point their images are independent.

The full contact-2D module over Q[Z] has basis
(Z^(2D),0),(Phi mod Z^(2D),1) and determinant Z^(2D). The displayed
pair has that determinant up to a rational unit, so it is also a module
basis. Its two leading coefficient vectors are independent: their
determinant has degree 2D. Consequently a polynomial combination with
maximum coefficient degree t has degree D+t. A source pair of degree
at most D is therefore a constant linear combination of these two.
This proves dimension two for the full rational bounded-degree source.

The integral clearing need not be saturated. Full integral source
reconstruction and every coefficient denominator still have to be
handled when estimating height. An invertible fixed prefix map merely
preserves evaluation rank; it does not preserve price.

For a literal series with arbitrarily long zero blocks and infinitely
many nonzero coefficients, nonrationality follows directly. Rationality
would give an eventual recurrence of fixed order; a sufficiently long
late zero block would propagate to an identically zero tail. This is
the nonrationality input supplied for fixed H1 tails in the held source
transfer. It gives no quantitative bound on d_n and no statement about
every prescribed cut. The plateau example in the linked research
construction explicitly has image rank one at one such cut.
