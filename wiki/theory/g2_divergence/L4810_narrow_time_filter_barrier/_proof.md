---
name: theory/g2_divergence/L4810_narrow_time_filter_barrier/_proof
title: "Sublogarithmic time width loses the resolvent gain \u2014 proof"
desc: "Distinct actual histories have bounded same-lag multiplicities; even arbitrary spatial coefficients cannot rescue a filter whose time width satisfies 2^H/N tending to zero."
tags: []
sources: []
created: 2026-10-27T11:50:00Z
updated: 2026-10-27T11:50:00Z
---

# Sublogarithmic time width loses the resolvent gain — proof

This proves [[theory/g2_divergence/L4810_narrow_time_filter_barrier/_index|L4810]]. All torus measures are normalized. The proof is author-recorded; no independent review is claimed.

## Lag injectivity and the conditional Gram bound

Let a>=3 be odd, c=1 or -1, and let x_t be a positive integer orbit of T_a,c with distinct first N states. All filters below have finite weighted energy. The width of an integer interval is its maximum minus its minimum. The conclusion concerns this restricted trial class, not the growing supports of L4807.

For 1<=h<N let A_h(u)=sum_(t<N-h)u^(x_(t+h)-x_t). For a fixed length-h parity word w,

    x_(t+h)-x_t=((a^o(w)-2^h)x_t+B_w)/2^h.

For h>=1 and odd a, a^o(w)-2^h is nonzero. Within a word the difference is
therefore injective in the starting state. If the first N actual states
are distinct, any lag-h difference occurs at most 2^h times. Consequently

    ||A_h||_2^2 <= 2^h(N-h).                                (P15)

Now allow every filter with time frequencies in a consecutive interval of
width H containing zero, and completely arbitrary measurable spatial
coefficients. Conditional on u, its weighted Gram matrix is I+lambda T(u),
where T has diagonal N and off-diagonal entries A_h(u). Write T=N I+B.
Then

    E_u ||B||_F^2
       <=2N sum_(h=1)^H (H+1-h)2^h <2^(H+3)N.

Except on a spatial set of measure at most 2^(H+5)/N, the operator norm of
B is at most N/2. On that complement, T>=N I/2. Everywhere T>=0. Even the
best resolvent gain in this enlarged trial class is therefore at most

    2^(H+5)/N +1/(1+lambda*N/2).                            (P16)

If 2^H/N tends to zero, this gain tends to zero for fixed lambda>0, so its
best loss tends to one. This includes fixed time width and, more generally,
width below log_2 N by an unbounded amount. A bounded time window cannot be
saved merely by allowing arbitrary spatial degree.

The source-distinctness assumption is essential; periodic controls do not
satisfy it. The argument works for other odd multipliers too and gives no
ternary gain. The candidate S_(N,r) uses an increasing time span, on both
sides of zero, and is outside the excluded range. Exact lag tests on source
27's distinct prefix and on the finite quinary history check the underlying
word-injectivity and collision bounds. This is the reason for enlarging the
trial family, not a reason to end the line.

A stronger relaxed attempt fails even with unrestricted H: shallow depth
and a ternary height majorant alone cannot prove the uniform bound in L4812. For the retained
non-orbit x_t=4(t+5)^2+1,

    x_(t+h)-x_t=8ht+4h^2+40h

is strictly increasing in t for every h>0. Thus S_(N,r)={(0,0)} for every
span, and b_(N,r)=N*lambda_r/(1+N*lambda_r). At N=4^r this equals 1/2,
so the uniform bound in L4812 would require C>=sqrt(N)/2. This tape has full depth-one pd and
the retained height margin but violates the original successor equation.
It is a counterexample only to deleting that equation from the supplier.

Complete powers of two have the same collision-free behavior during their
pure halving prefixes. Taking a prefix length N=4^r and the complete source
2^N forces C(n,V)>=sqrt(N)/2 for this trial family. The source constant
cannot be seed-uniform. For n_j=(4^j-1)/3 before its cycle, differences
starting at its first odd state have odd parity while the internal halving
differences are even, so the extra first state creates no repeated lag
frequency in those prefixes. These complete controls likewise require an
initial source charge; they do not refute a fixed-source estimate.
