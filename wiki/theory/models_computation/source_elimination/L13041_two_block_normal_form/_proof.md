---
name: theory/models_computation/source_elimination/L13041_two_block_normal_form/_proof
title: "Complete inverse two-block reserve normal form: proof"
desc: "Whole ternary divisibility and the full original price reduce every inverse word with two even blocks to pre-crossing or post-crossing reserve equations."
tags: []
sources: []
created: "2026-10-29T22:45:00Z"
updated: 2026-10-29T22:47:47Z
---

# Complete inverse two-block reserve normal form: proof

***

[[theory/models_computation/source_elimination/L13041_two_block_normal_form/_index|The claim card fixes the exact statement and its dependency roles]].

This is an author-recorded all-parameter identity and reduction.
Use inverse E(x)=2x and inverse O(x)=(2x-1)/3, the latter only when
it is a positive integer. Words below are applied backwards from
their stated endpoint, left to right.

Fix N>=1, 0<=m<=N and z_m=3^m*2^(N-m)-1. In shifted coordinates
a=x+1 the operations are E:a->2a-1 and O:a->2a/3. For r,s>=1 and
u,v>=0, set R=2^r-1, S=2^s-1 and

    H=3^m*2^(N-m+r)-R,
    K=2^(s+u)*R+3^u*S,
    L=3^m*2^(N-m+r+s+u)-K.

The first O block in E^r O^u E^s O^v is native exactly when 3^u|H.
The second is native exactly when

    3^v | 2^(s+u)*H/3^u-S.

These are equivalent to the one guard 3^(u+v)|L: reduction modulo 3^u
recovers the first guard, and division then gives the second. All
intermediates are positive integers, since both legal inverse maps
preserve that domain. The final donor is exactly

    q+1=2^v*L/3^(u+v).                                 (1)

Suppose its original price is q<n, where n is positive and n+1<2^N.
If k=u+v<=m, expansion of (1) yields

    q+1=2^(r+s)*(3/2)^(m-k)*2^N
        -(2/3)^k*2^s*R-(2/3)^v*S
       >=2^(r+s)*(2^N-1)+1>n+1,

a contradiction. Thus k>m. The leading term of L has ternary
valuation m, so divisibility by 3^k forces m=v3(K). Put
C=K/3^m and w=k-m>=1. The residual conditions become

    3^w | 2^(N-m+r+s+u)-C,
    q+1=[2^(N+r+s+w)-2^v*C]/3^w.                       (2)

The exact comparison in (2), not merely its leading coefficient,
must be made against n+1.

Write a=v3(R). Before the first reserve crossing, u<=m, its native
guard is 3^u|R, hence0<=u<=a. Define

    B=2^(s+u)*R/3^u+S,
    d=v3(B), C=B/3^d.

Then K=3^u B, so payment requires m=u+d, v=d+w, w>=1, m<=N, and

    3^w | 2^(N-d+r+s)-C,
    q+1=[2^(N+r+s+w)-2^(d+w)*C]/3^w.                  (3)

Conversely these guards and q<n give a native payer. The first guard
is automatic and the second follows from (3). In this regime the
actual intermediate and its shadow can also be written

    Q=1+2^u*R/3^u,
    B=2^s*Q-1,
    y_d=3^d*2^(N+r-d)-Q.                              (4)

After the first reserve crossing, u>m. The two terms of H can cancel
to a valuation greater than m only if a=m. Let

    A=R/3^a,
    z=v3(2^(N-a+r)-A),
    u=a+e, 1<=e<=z,
    T=(2^(N-a+r)-A)/3^e.

Then v3(K)=m automatically, and the remaining conditions are

    3^v | 2^(a+e+s)*T-S,
    q+1=(2/3)^v*[2^(a+e+s)*T-S].                      (5)

This includes interrupted first odd runs e<z. For fixed r,s the
two regimes list every eligible m,u without searching a reserve cap:
u=0,...,a in (3), or u=a+1,...,a+z in (5), with m<=N. The remaining
v can be taken maximal for a fixed intermediate, because each further
legal inverse O strictly decreases it. No payer is lost by that choice.

The zero-run edges are important. If u=0, the E blocks merge into
one block of length r+s. If v=0 pays, its intermediate y already
obeys y<2^s y=q<n, so an earlier one-block payer exists. Neither
edge is an unproved exclusion of one-block words.

For actual source cuts X_ell=3^(ell+1)*2^(N-ell-1)-1 with
0<=ell<=N-1, an initial inverse O^j has m=ell+1-j,
0<=j<=ell+1. Thus the same reduction covers every such source cut
and every native initial odd run. It makes no assertion that these
cuts occur for an arbitrary original n; that connection must be
established in the application.

The `normal` evidence group replays the formulas literally on small
ordinary sources and computes the complete r+s<=64 panel at the
specified large original. That finite panel has 1,447 eligible
two-block candidates, no smaller payer, and minimum n. Its scope
is a total E budget, while the identities above have no such bound.
