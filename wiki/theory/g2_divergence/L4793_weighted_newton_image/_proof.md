---
name: theory/g2_divergence/L4793_weighted_newton_image/_proof
desc: "Complete author proof with its exact hypotheses and limitations."
tags: []
sources: []
created: 2026-10-28T17:07:03Z
updated: 2026-10-28T17:07:03Z
---

# theory/g2_divergence/L4793_weighted_newton_image/_proof

[[theory/g2_divergence/L4793_weighted_newton_image/_index|..]]

***

Write delta_i(S)=sum_(j in S) ell_ij for a selected set S. Binary first
differences are +1 or -1, so F_i-F_j is X^ell_ij times a unit in Z⟦X⟧.
At the k-th selection define

    N_k(X,Y)=product_(j in S)(Y-F_j(X)),
    G_k=X^mu_k N_k.

For an earlier selected index, G_k(X,F_i)=0. At every remaining index,
its order is mu_k+delta_i(S)>=m_i by the maximizing rule. Thus each G_k
belongs to the required module.

The N_k are monic of successive Y-degrees. They form a basis of all
polynomials of Y-degree at most K over Z⟦X⟧, so write P=sum c_k N_k.
Evaluate at the k-th selected tail. Later terms vanish, and induction
has already shown that earlier c_j N_j satisfy the required orders.
The remaining N_k(F_(sigma_k)) has order delta_(sigma_k)(S) and unit
leading coefficient. Therefore the condition is exactly X^mu_k dividing
c_k (with no condition when mu_k=0). This proves the asserted module basis.

At X=b/a the series converge in Z_2. Their first differing binary
coefficient gives

    v_2(theta_i-theta_j)=t ell_ij.

Repeat the same monic Newton expansion over Z_2. The conditions on the
Newton coordinates are divisibility by b^mu_k; the remaining factors
are units. The triangular monic change of basis has determinant 1.
Consequently the congruence lattice has index b^sum(mu_k).

For a degree-L integer lift, truncate every coefficient of G_k modulo
X^L and also include X^L Y^j for 0<=j<=K. Truncation preserves all target
orders, since each m_i<=L. When mu_k=L the corresponding row may be
taken as X^L Y^k: lower-Y coefficients of the same X-degree are absorbed
by the additional coordinate rows. All these polynomials have X-degree
at most L. Their evaluations Phi_L modulo b^L are the Newton generators
over Z_2, each multiplied by an odd unit. Their span has the same
2-adic completion as Lambda. It also contains b^L Z^(K+1), so its
integer quotient has no odd torsion. Hence this integer span is Lambda.
Every formal polynomial evaluates into Lambda, proving equality of images.

For d>L, use the degree-L generators, whose evaluations are multiplied
by a^(d-L), together with X^d Y^j, whose evaluations are b^d times the
coordinate vectors. The span again has the same 2-adic completion as
Lambda, since a is odd, and no odd quotient, since it contains b^d
Z^(K+1). This proves equality for all d>=L.

If an actual ordinary source supplies theta_i=-A_i/M with M odd, the
conditions are equivalently

    sum_j p_j (-A_i)^j M^(K-j) = 0 modulo b^m_i.

This specialization retains every source congruence and adds no extra
index merely through full-degree interpolation. No bound on the size of
an integer lift is claimed. At d<L its image may have smaller rank or
larger index, and the theorem makes no equality assertion there.

The algebra also applies to complete-digit controls and to compatible
2-adic data. Ordinary integrality must enter a separate exclusion consumer;
the image identity alone does not distinguish positive Collatz sources.
