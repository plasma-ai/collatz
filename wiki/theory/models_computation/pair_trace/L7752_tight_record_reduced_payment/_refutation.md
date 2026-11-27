---
name: theory/models_computation/pair_trace/L7752_tight_record_reduced_payment/_refutation
desc: "A single length-eleven parity cylinder gives an infinite family of rising payments at consecutive tight records."
tags: []
sources: []
created: 2026-10-27T08:41:12Z
updated: 2026-10-27T08:41:12Z
---

# theory/models_computation/pair_trace/L7752_tight_record_reduced_payment/_refutation

***

This is an author-recorded refutation. The orbit from 1087 begins

$$
1087,1631,2447,3671,5507,8261,12392,6196,3098,1549,2324,1162.
$$

Its first eleven input parities are $11111100010$. All starts
$m=1087+2048k$, $k\ge0$, have these same eleven parities: along each
length-$u$ prefix their endpoints differ by $3^{o_u}2^{11-u}k$,
which is even for $u<11$. The coefficient numerators and denominators
at the two relevant times are

| $u$ | $P_u$ | $Q_u$ | $B_u$ | $\gcd(P_u-Q_u,B_u)$ |
| --- | --- | --- | --- | --- |
| 9 | 729 | 512 | 665 | 7 |
| 11 | 2187 | 2048 | 2507 | 1 |

The strict record coefficients through time eleven occur exactly at
$1,9,11$: after the initial $3/2$, the values at 9 and 11 are
$729/512$ and $2187/2048$; all intervening coefficients exceed the
preceding record. Both records exceed one.

Their actual endpoints are $1549+2916k$ and $1162+2187k$. Thus

$$
R_9=\frac{462+868k}{7}=66+124k,\qquad
R_{11}=75+139k.
$$

Their difference is $9+15k>0$, while the second endpoint is smaller.
This supplies counterexamples satisfying every stated hypothesis.

For comparison, the positive rational center magnitude
$B_u/(P_u-Q_u)=c_u/(1-1/\lambda_u)$ increases between strict record
times, since $c_u=B_u/P_u$ increases and $\lambda_u$ decreases.
It does not control reduction by the varying gcd. Exactly,

$$
\log R_v-\log R_u
=\log(x_v-m)-\log(x_u-m)-\log g_v+\log g_u.
$$

Adding the gcd correction therefore leaves an endpoint-height estimate
to prove; it does not restore the asserted monotonicity.
