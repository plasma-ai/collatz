---
name: theory/models_computation/burst_compression/L12748_interior_weighted_covolume/_proof
title: "Interior covolume proof"
desc: "Boundary corrections, complete image content and exact tropical cancellation."
tags: []
sources: []
created: 2026-10-30T06:30:00Z
updated: 2026-10-30T06:30:00Z
---

# Interior covolume proof

***

For support delta,...,2n-delta with 0<=delta<=floor((n-2)/2), write Q(X)=X^delta Q1(X) and P(X)=X^delta P1(X). The vanished coefficient rectangle has M1=8n-delta and d1=2n-2delta>=n+2. L9978 gives kernel rank n+1-2delta and complete original rank two. Multiplication by z^delta preserves rank. In particular delta=1 gives the stated interior ranks.

Use M=8n, q=8/9, columns J0={1,...,2n-1}, o_k, s_k and w_k from the complete profile conventions.
Define the actual interior extrema

    m_i^int=min_(k in J0)(o_k+Phi(i-k)),
    g_i^int=max_(k in J0)(s_k+Phi(i-k)),
    A^int_(i,k)=8^(o_k+Phi(i-k)-m_i^int)
                  9^(g_i^int-s_k-Phi(i-k)),
    B^int_(i,k)=q^(o_k+Phi(i-k)-m_i^int).

All exponents of A^int are nonnegative integers. Thus this is a complete
integer system, not a rational chart with omitted congruences. Let I_int be
the gcd of all its n by n minors, equivalently the index of its full column
image in Z^n. Cauchy--Binet for complementary primitive minors gives exactly

    Delta^2=9^(2sigma_int) det(B^int (B^int)^T)/I_int^2,
    sigma_int=sum_i(g_i^int-m_i^int)-sum_(k in J0)w_k.

The extrema of the full profile occur at k=2i for the lower profile and
k=2(n-i) for the upper profile (L12739). Deleting the endpoints changes
only the last row's extrema. The exact differences are

    (o_(2n-1)+Phi(1-n))-(o_(2n)+Phi(-n))=epsilon_(7n),
    (s_0+Phi(n))-(s_1+Phi(n-1))=epsilon_(9n-1).

Therefore m_n^int=m_n+epsilon_(7n), g_n^int=g_n-epsilon_(9n-1), and all
other extrema are unchanged. The deleted weights w_0,w_(2n) are zero.
This proves sigma_int=sigma-epsilon_(7n)-epsilon_(9n-1).

The full B rows have norm at most C_q by L12739. Restricting columns can
only decrease row norms. Renormalizing the last row multiplies it by
q^(-epsilon_(7n)), so Hadamard gives

    Delta <= q^(-epsilon_(7n)) C_q^n 9^sigma_int/I_int.

Since I_int>=g and sigma<=floor((n+2)^2/4), the stated uniform bound follows.
It retains all prime-power content; dropping I_int/g merely weakens it.
There is no assumption that the image is primitive or that a small index
bounds a last minimum.

A separate check on the geometry: the two endpoint coordinates are integral
on L because their weights are zero. Their map has rank two, and its real
Jacobian on span L is at most one. The coarea formula gives

    covol(L_int)=covol(L)*Jac(endpoint map)/[Z^2:endpoint image]
               <=covol(L).

This proves an ordinary volume bound immediately from L12739. The normalized
interior formula above is stronger for the proposed content-weighted route,
because it retains the interior index rather than substituting the full one.

## Tropical expression

For an n-set J={j_1<...<j_n} in J0, let K=J0\J and

    m_J=sum_i Phi(i-j_i),  M_J=sum_i Phi(i-j_(n+1-i)),
    alpha=max_J(o_K-m_J), beta=max_J(M_J-s_K).

The sorted minimum and reversed maximum follow from convexity, regardless of
ties. Independent row extrema give bounds on both maxima, and the two explicit
sets {2,4,...,2n-2,2n-1} and {1,2,4,...,2n-2} attain them. Hence

    alpha=sum_(k in J0)o_k-sum_i m_i-epsilon_(7n),
    beta=sum_i g_i-sum_(k in J0)s_k-epsilon_(9n-1),
    alpha+beta=sigma_int.

For D_J=det[q^Phi(i-j)] we have v2(D_J)>=3m_J,
v3(D_J)>=-2M_J and |D_J|<=n! q^m_J. The exact real local factor is
sqrt(sum_J |D_J|^2 q^(-2o_K)). The product of its tropical upper bound
and the two finite-place factors is at most

    n! sqrt(binomial(2n-1,n)) q^(-alpha) 2^(3alpha) 3^(2beta)
      =n! sqrt(binomial(2n-1,n)) 9^sigma_int.

Thus the cubic cancellation is an identity, not a numerical trend.
