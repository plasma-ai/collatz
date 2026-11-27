---
name: theory/models_computation/fixed_source_rigidity/L11326_augmented_quotient_transport/_proof
title: "Proof of L11326"
desc: "Splitting and concatenating every old and boundary coefficient gives the exact infimal transport and its associative grouped form."
tags: []
sources: []
created: 2026-10-30T06:10:00Z
updated: 2026-10-30T06:10:00Z
---

# Proof of L11326

***

Use the definitions of [[theory/models_computation/fixed_source_rigidity/L11326_augmented_quotient_transport/_index|L11326]]. Split a new coefficient vector as (lambda,z), with lambda on rows 0,...,R and z on the b added rows. Its contact equation is

    G^t lambda=-J^t z.

The slope on old rows is multiplied by q^b, while the normalized value and old price are multiplied by q^(-d). Consequently the two new image equations are exactly

    Fold(lambda)=((u-U_b z)/q^b, q^d(v-V_b z)).

The full new bill is q^(-d)*wold(lambda)+sum_boundary wnew_j*|z_j|. Minimizing first over the indicated old fiber, then over z, gives a lower bound for the new quotient. Conversely every feasible pair of an old fiber row and z concatenates to a new exact contact with that image and bill. This gives the reverse inequality and proves equality. Coercivity and rational linear programming justify attained rational minima whenever a fiber is nonempty.

Grouping several transitions is associative when every residual needed by the final window is retained before any elimination: both orders minimize the same positive weighted absolute bill over the same full contact and image equations. Keeping only an intermediate two-coordinate quotient need not preserve these future equations.

## Full original content

Set K=(R+k)*log2(q)+v2(h). For a rational contact with image (u,v), its full original affine pair is

    (u, 2^K*v-n*u).

For odd coprime integers u,v this pair is primitive. If D is the least positive integer clearing all coefficients, the cleared affine pair is D times this pair, and its entire gcd is D. Its actual primitive value is 2^K*v. The guaranteed valuation from the ambient contact and the content refund is only K-v2(D); actual valuation K follows from the numerator computation. The price Q is normalized by the actual conductor K in this odd-image case. Thus transport of images must keep clearing, content and the actual value distinct.

For the same physical pair, moving from K to Kprime changes the normalized coordinates as (u,v) to (u,2^(K-Kprime)*v). It does not produce an odd new v or extra precision. At the new normalized price scale the old unit body is transformed by diag(2^(Kprime-K),1).

## Source-zero residual law

Let zeta(X) be an old contact with both original images zero. Its slope zero gives zeta=(qX-p)M over Q[X]. Put g_i=sum_j M_j*e_(j+i). The value identity Phi(zeta)=(p-q)*g_0 and the digit contacts q*g_(i+1)-p*g_i=0 imply g_0=...=g_k=0. For the future residuals delta_t,

    delta_t=q*g_(k+t+1)-p*g_(k+t),
    g_(k+t+1)=q^(-t-1)*sum_(i=0)^t p^(t-i)*delta_i.

The map on d future g coordinates is triangular with determinant q^d. This does not bound the norm of a coefficient preimage M. The valid price estimate is

    W(zeta)<=sum_j |M_j|*(q*y_(j+1)+p*y_j)
            =sum_j |M_j|*(2p*y_j+(p-q)*e_j).

The [[research/models_computation/source_arithmetic_tools/rigidity/quotient_transport/_index|source-conditioned repair]] still needs a bound on this full preimage bill or on a directly selected useful augmented fiber.
