---
name: theory/spine_potential/paid_excursion/L12976_endpoint_mass_bounded_consumer/_proof
title: "L12976: Endpoint mass and the bounded-offset consumer"
desc: "Author argument for the stated scope of L12976."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# L12976: Endpoint mass and the bounded-offset consumer

***

The complete cylinder is

    L_n=P_n=c_n/p_n,
    U_n=min_(0<=k<=n)(P_k+B/lambda_k).

The lower endpoint increases only at even steps. The original residue identity
gives x_n+1=lambda_n(m+1+P_n); also
x_n+1+beta_n=lambda_n(m+1+U_n). Subtract the two reciprocals to obtain
the stated formula for Z_n. Their denominators are positive for m>0.

The hypothetical even child exists exactly when beta_n>1. The odd child
always exists. If beta_n<=1 and B>=3/2, its upper cut is at
P_n+(2B/3)/lambda_n, which is at least U_n. Its lower endpoint is P_n.
Thus a forced choice changes neither endpoint and its reciprocal interval
loss is exactly zero. Local telescoping of these losses cannot pay a
positive amount per forced step.

For an actual bounded sequence, t_k=lambda_k(t_0-P_k), whence

    beta_n=t_n+min_(k<=n)(B-t_k)*lambda_n/lambda_k.

L12965 gives lambda_n/lambda_k>=C_M=(3/4)/(M+3/4). Hence
beta_n>=t_n+(B-M)C_M>1 under the stated strict bound on B. In particular
both parity children are possible at every time in this enlarged window.
Since 0<=L_n<U_n<=B,

    Z_n=2^n beta_n/[lambda_n(m+1+L_n)(m+1+U_n)]
       >(4/3)^n/(m+1+B)^2,

using p_n<=3^n. This diverges, contradicting any proposed fixed-source,
fixed-window finite upper bound. The conclusion excludes all bounded
offset classes conditionally; it does not require forced choices.

For a prefix with M_n=max_(k<=n)t_k, use
B_n=ceil(7M_n/3+2). If the exponential-window upper proposal holds on
coefficient-live prefixes, the same calculation yields

    n log_2(4/3)<4B_n+2 log_2(m+1+B_n).

For fixed m and M_n=o(n), the right side is o(n), a contradiction.
Linear or faster envelopes are not covered. No upper estimate is proved.

The argument uses a single positive source and its two endpoint distances.
Its algebraic identities alone do not distinguish integer sources from
positive rational sources; an upper supplier still owes that distinction.
Signed-three and negative rational controls can put the reciprocal pole
inside the cylinder, where the finite endpoint formula is not an integral
of a positive finite density. Native five changes the lower factor to 4/5.
