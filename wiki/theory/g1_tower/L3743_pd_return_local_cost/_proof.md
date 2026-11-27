---
name: theory/g1_tower/L3743_pd_return_local_cost/_proof
desc: A modular construction gives the two deep runs, a ternary envelope certifies their entire pd futures, and the first three complete causal rows force positive return mass.
tags: []
sources: []
created: 2026-10-28T07:45:00Z
updated: 2026-10-28T07:45:00Z
---

# theory/g1_tower/L3743_pd_return_local_cost/_proof

This is an author-recorded proof of the [claim](_index.md). A pd time
dominates its entire future in sigma_t=3v2(x_t+1)-2t, not just a
finite prefix. All cuts below keep one ordinary positive integer source.

## Two literal runs and their infinite future scope

For D>=2 take the positive odd residue

    m=(2^(D+1)-1)3^(-D) mod 2^(D+2),
    n=2^D m-1.

The first odd run has depth D, with x_j+1=3^j 2^(D-j)m for
0<=j<=D. Its exit is x_D=3^D m-1. The congruence gives
v2(x_D)=1 and v2(3^D m+1)=D+1. Thus the next odd state occurs
at D+1 and has depth D. Its gap is one and clearance 3D-2.
This construction alone makes no assertion of pd status for general D.

For D=16 the core is 149311 and n=9785245695. For D=64 the core
is 1540747984876453119 and
n=28421783759099645432693444557934690303. The evidence computes
their exact shortcut states through times 639 and 2175, respectively.
The maximum sigma over each prefix is 3D, attained at zero; the
maximum from time D+1 onward within the prefix is D-2, attained
at D+1. There are no other odd-run starts between the two displayed
starts. The depth and gap calculation is exact.

For every positive ternary source, x_t+1<=(3/2)^t(n+1), so

    2^sigma_t<= (n+1)^3 (27/32)^t.

At T=640 and 2176, respectively, the checker verifies in integers

    (n+1)^3 27^T <= 2^(D-2) 32^T.

Since 27/32<1, this bounds sigma_t by D-2 for every t>=T.
Together with the finite checks it proves global pd status for both
starts. The condition 0<3D-2<=5D also holds. This tail certification
does not assume convergence. The separate literal computations find
the first visits to 1 at times 268 and 1193.

## A complete return has positive intrinsic cost

Write W_N=1+|F_N|^2 and m_N(u)=integral_s log W_N. For fixed u,
the positive smooth weight has a time outer factor G with |G|^2=W_N
and G(0)=exp(m_N(u)/2). The multiplier G(0)/G has initial value
one and complete slice energy exp(m_N(u)). These facts also follow
directly from the Herglotz formula for log G; W_N>=1 makes the
factor and reciprocal bounded at a finite cut.

The initial three states of these runs have curvature

    k=x_2-2x_1+x_0=2^(D-2)m>0.

A unit-modulus factor and a time shear make their initial coefficients
1,1,z, where z=u^k. The first three multiplier and product rows of
any time-Hardy correction with initial value one contribute at least

    min_(b1,b2) [2+|b1|^2+|b1+1|^2
                       +|b2|^2+|b2+b1+z|^2]
        =3-(2/5)Re z.

The minimizers are b1=-(2+z)/5 and b2=(1-2z)/5. All later rows
are nonnegative; this is a lower bound, not deletion from an upper
construction. Apply it to G(0)/G and integrate the logarithm. Since
k is a nonzero integer, u^k is Haar distributed, and scalar Jensen
or the two-root factorization of 3-(2/5)cos theta yields

    M_N>=log((15+sqrt(221))/10),       N>=3.

The full first return includes all D odd steps, the one even step,
and the next odd state, so its cuts are 1 and D+2. Since M_1=log 2,

    M_(D+2)-M_1>=log((15+sqrt(221))/20)>1/3.

For the strict inequality, sqrt(221)>14 and
log x>=2(x-1)/(x+1) for x>=1 give a lower bound above 18/49>1/3.

## Scope and controls

The two finite pd and clearance conditions cannot imply nonpositive
local mass increments: these sources satisfy them and have the
strictly positive increments proved above. Neither source is divergent,
and no arbitrary-D global-pd family is asserted. An eventual statement
with source-dependent exceptions under the entire divergent H1
hypothesis, or a cumulative bound allowing local losses, remains open.

The mass lower-bound calculation applies to any integer graph with
nonzero initial curvature. The 27/32 estimate is used specifically
for ternary future domination, not to pay a mixed analytic norm. The
periodic controls for signed and quinary maps continue to admit their
ordinary time-period multipliers; no argument here excludes them.
