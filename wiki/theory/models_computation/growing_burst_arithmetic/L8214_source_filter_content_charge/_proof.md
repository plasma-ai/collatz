---
name: theory/models_computation/growing_burst_arithmetic/L8214_source_filter_content_charge/_proof
title: "The exact content charge for shortening a primitive source filter"
desc: "Complete argument at the stated finite scope."
tags: []
sources: []
created: "2026-10-28T23:15:00Z"
updated: 2026-10-28T23:26:11Z
---

# The exact content charge for shortening a primitive source filter

***

Put P=qX-p. Since w-Mv/G is orthogonal to Lambda, it is in the
rational window space V. Thus for some rational H with deg H<L,

    w=Mv/G+H(S)d,
    P(S)w=C_0(S)d,
    C_0=MR/G+PH,   C_0(p/q)=MR/G != 0.

The second relation holds on 1<=j<=N. Apply P to B(S)w=C(S)d and B
to this native relation. Both are defined on 1<=j<=N-r, so

    [PC-BC_0](S)d=0

there. The polynomial has degree at most L+r. Independence of the
displayed extended windows gives PC=BC_0 as a polynomial identity.
Evaluating at p/q shows B(p/q)=0. The polynomial P is primitive, so
Gauss's lemma gives B=PD with D in Z[X]. Cancellation gives C=DC_0.
In particular C is nonzero.

Write D=aD_prim with a>0 its coefficient content. Since D_prim is
primitive and divides the integer polynomial C over Q, the quotient

    E=C/D_prim=aC_0

is integral. Put e=deg E=h-d_D>=0. The integer q^e E(p/q) equals
aMR q^e/G. Therefore G divides aMR q^e, which is equivalent to

    G/gcd(G,Rq^e) divides aM.

This keeps every prime of G. Coordinate content and the original conductor
are distinct quantities throughout.

## Primitive dual lifts and specializations

Lambda is saturated. Every integral functional on Lambda extends to the
ambient integer lattice, so pi(v)/G has an integer lift. Its pairings have
image Z; hence any integral dual vector in its real line has an integer
multiplier M. This justifies the normalization without discarding an
integer price.

For a positive binary chart qy'=py+(p-q)epsilon, with p>q>=2 coprime,
the L zero digit windows imply q^L divides G. Since gcd(q,p-q)=1, the
conclusion includes

    q^max(L+d_D-h,0) divides aM.

For the native source update 2Y'=mY+c d, use q=2,R=c. For the native
multiplier update g'=mg-(m-1)d, use q=1,R=-(m-1); the conclusion is
G_g/gcd(G_g,m-1) divides aM, independently of h.

These are charges for shortening the filter of a primitive dual class.
They do not put a denominator surcharge on the homogeneous primal ratio
B_Y/(2^L|Gamma|). The integer and rational optima for that different
objective coincide. A rank failure among the extended windows is a finite
recurrence alternative, not permission to omit this hypothesis.
