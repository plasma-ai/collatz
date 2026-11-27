---
name: theory/models_computation/burst_compression/L12749_interior_edge_replacements/_proof
title: "Interior boundary replacements"
desc: "Explicit integral native spans with their full profile prices."
tags: []
sources: []
created: 2026-10-30T06:30:00Z
updated: 2026-10-30T06:30:00Z
---

# Interior boundary replacements

***

These formulas explain fixtures in the proposed structural attack. They
supply full rational spans with integral vectors, not necessarily integral
bases. They overlap existing constant-block source classes and add no new
ordinary-source exclusion.

Write h=9 or 25, q=8/h, N=n(n-1)/2,
G_(a,l)=h^(l(a-l))[a,l]_q and d_(j,l)=floor((l-j)^2/4). Define the zero-word
Gaussian row B^j on k=j+l by

    B^j_(j+l)=(-1)^(n-l)(8h)^d_(j,l) G_(n,l),
    F(B^j)<=2^n h^(-j(n-j)).

Also define V^j_(j+l)=(-1)^(n-1-l)(8h)^d_(j,l) h^l G_(n-1,l), l=0,...,n-1.
It is integral and F(V^j)<=2^(n-1)h^(-j(n-j)). As in L12745 these correspond,
under the exact profile normalization, to T^j f(T) and T^j h^n g(T), where
f=product_(i=1)^n(8^i T-h^i), g=product_(i=1)^(n-1)(8^i T-h^i).

### Right edge

Put ones only at local positions M+n-2,M+n-1. On the interior columns the
second bit is invisible and only entry (i=n,k=1) changes, by a factor q.
Let D=product_(i=1)^(n-1)(h^i-8^i),

    beta=hD+(-1)^n(h-8)8^N, eta=(-1)^n(h-8)8^N,
    R=beta B^1+eta V^1.

The polynomial is T(beta f+eta h^n g); at T=q^-n the same terminal identity
as L12745 gives p(q^-n)+(q-1)p_1 q^-n=0. All other rows vanish. Its first
supported coefficient is nonzero. Therefore
R,B^2,...,B^(n-1) are n-1 independent interior vectors, and

    F(R)<=2^(n+2) h^(N+1-(n-1)).

The unchanged Gaussian directions also have F<=2^n.

### Left edge

Use a local word 00 followed by ones (zeros at 6n+1,6n+2). Relative to the
all-ones baseline only interior entry (i=1,k=2n-1) changes, by q. The all-ones
nodes in the same polynomial normalization are q^(-2),...,q^(-(n+1)); the
opposite shift would be wrong. Define

    W^j_(j+l)=8^l h^(n-l) B^j_(j+l),
    J^j_(j+l)=(-1)^(n-1-l)(8h)^d_(j,l) 8^(2l) h^(n-1-l) G_(n-1,l),
    eta_left=(-1)^(n-1)(h-8)8^N,
    R_left=D W^(n-1)+eta_left J^(n-1).

Here F(W^j)<=2^n h^(n-j(n-j)) and
F(J^j)<=2^(n-1)h^(n-1-j(n-j)). The W polynomial is T^j f1(T),
f1=product_(i=2)^(n+1)(8^i T-h^i). Removing its root q^-2 gives g1 with
indices 3,...,n+1, and J corresponds to h T^j g1 under the same normalization.
At T=q^-2,

    g1(q^-2)=(-1)^(n-1)h^(2n-2)D,
    leading(f1)*(q^-2)^n=8^N h^(2n).

These identities prove the changed first equation. The other equations vanish,
and the nonzero last coordinate gives independence from W^1,...,W^(n-2).
The complete span satisfies

    F(R_left)<=2^(n+2)h^(N+1),
    F(W^j)<=2^n h  for 1<=j<=n-2.
