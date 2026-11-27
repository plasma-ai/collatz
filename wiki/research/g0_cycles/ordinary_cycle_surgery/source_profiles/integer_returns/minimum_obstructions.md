---
name: research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/minimum_obstructions
desc: "An all-period native density obstruction, a whole positive-pole family and affine-power rigidity separate several proposed minimum suppliers."
tags: []
sources: []
created: 2026-10-29T03:56:00Z
updated: 2026-10-29T03:56:00Z
---

# research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/minimum_obstructions

***

The least-minimum consumer is already part of the enclosing surgery
sketch. A smaller nontrivial ordinary target may have any period; keeping
the source density is a restriction on a construction, not on that
consumer. Several proposed restrictions fail exactly.

## Same density, arbitrary period

The [[theory/g0_cycles/L10819_native_fixed_density_minimum_supplier/_index|native
cycle through 187]] has forcing 5, K=17,A=27 and unit rational minimum
187/5>33. Every one of the 93 smaller positive odd native seeds reaches
a retained exact terminal cycle. No smaller cycle has density 27/17,
at any period. The normalized minimum and density guards therefore do
not rescue the forcing-uniform density-preserving supplier.

The native cycle (19,31,49), word (1,1,3), is a smaller target wholly
above 5 when density is allowed to change. Conversely this 19 cycle
itself has no smaller native cycle wholly above 5 at any period: the
nine odd seeds below 19 reach the fixed points 1 or 5 or the cycle
through 19. Its normalized minimum is below 33, so this terminal example
does not refute a guarded all-density supplier.

## The entire scalar positive-pole family

For a binary source define its periodic carry by r_next=r+1 at a one
and r_next=r/2 at a two. For a real parameter lambda put

    P_i=(lambda-4)+(lambda-2)r_i,
    U_i=2(lambda-3)x_i-c(lambda-2)(1+r_i).

Substitution gives L_e U=cP. All P_i are positive if and only if
lambda>lambda_0=2+2/(1+min r). Use the primitive binary source 1^7 2^10,
whose D=5077565,G=71,c=71515 and native minimum m=3496357 satisfy
m/c>48. Here min r=7/1023 and lambda_0=2053/515. With N_i=U_i-mP_i,
exact rational evaluation gives

    min_i N_i(lambda_0)=141993918/103>0,
    min_i N_i'(lambda)=316239842/93>0,
    N_i'(lambda)=2x_i-(m+c)(1+r_i).

Since N_i is affine in lambda, every positive scalar pole has
U_i/P_i>m at every phase. Nonnegative sums and common positive cyclic
smoothing preserve this sign. They cannot supply a negative minimum
moment on this source. This statement does not exclude a smaller
component hidden in a positive average; it defeats the proposed
sufficient negative-moment certificate, not every decomposition.

## Two-power affine forcing

Put U_i=a*x_i+b*c. On source letters 1 and 2 its forcing is a-b and
a+b, respectively. If these are powers 2^h1 and 2^h2, legality at both
12 and 21 transitions forces

    0<=h2-h1<=1.

Difference zero gives a scaled copy of the source. Difference one gives
a=(3/2)2^h1, b=(1/2)2^h1 and y_i=(3x_i+c)/2^e_i=x_(i+1), exactly
the next source state. Neither lowers the minimum. The tempting
U=3x-c has forcing powers (4,2) but gives exponent zero at a 12
transition. It also violates the averaged necessary facet P_next>=P
on any source-one edge. The replay checks every h1,h2 in {0,...,6}
on a mixed binary control, but the transition argument proves the
all-height assertion.

## A strict vertex is not strict recurrence

For the native 122 cycle, c=5 and minimum m=23, the seed U=3m-c=64
has odd part 1. That native fixed point has exponent 3, so on the source
clock its height gains 4 per lap and escapes every finite height cap.
The ordinary local row 43->65 similarly gives U=128 and odd part 1;
it is not a closed ordinary countercycle.

For the complete fixed-clock 113 graph at c=5,H=2 there are 263 vertices
and 20 vertices with odd part below 19. The exact nonnegative escape
potential has maximum 3 and satisfies Phi(v)-Phi(Fv)=1_(oddpart(v)<19)
at every vertex, with exit potential zero. Thus many strict vertices can
all be transient. The
[[research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/reset_graphs|reset
repair]] keeps this dual and explicitly guards against the base basin.
