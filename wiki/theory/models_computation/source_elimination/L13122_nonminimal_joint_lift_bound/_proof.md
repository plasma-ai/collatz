---
name: theory/models_computation/source_elimination/L13122_nonminimal_joint_lift_bound/_proof
title: "Proof of the nonminimal joint-lift bound"
desc: "The exact lift isometry and a positive-integer price envelope give a complete first-block cutoff."
tags: []
sources: []
created: "2026-10-30T11:19:32Z"
updated: "2026-10-30T11:19:32Z"
---

# Proof of the nonminimal joint-lift bound

***

The explicit source is

    P=243*2^3940, H=2^3501,
    u=3^2479*((3^P-1)/2^3942) mod H,
    r=(-3+2^3500)*u^(-1) mod H, 0<=r<H,
    t=r+H*((8-r)*H^(-1) mod9),
    N=527+P*t, X=2^N, n=(512X-1129)/729,
    y=(16384X-29567)/3^8.

L13113 gives the positive ordinary input and its native least-entry
connection. In particular y=4 modulo27, y>2^(N+1), 1<n<2^N and N>=3.
The elementary source formula also checks these conditions directly.

## The unpaid first stage

For a native E^a O^v from y, a positive payer z<n requires a<v<N.
The case a>=v expands beyond y, and z+1 is a positive multiple of2^v,
so v>=N cannot pay. The zero wait has no O because y=1 mod3. Least
positive roots a_v are nondecreasing with v; higher representatives only
increase z at fixed v. The exact checker lifts the same source until
v=4702, where a_v>=N, and checks the final modular guard directly.
For every v<4702 the only least root with a_v<v is (a_v,v)=(1,2).
It gives

    z=(131072X-269341)/3^10,
    z-n=(89600X-177892)/3^10>0.

Thus no first stage pays. This is a complete root-cutoff argument, not
an exhausted length cap. The helper one_block_closure.py reconstructs
every needed root and the sole candidate. The bound z>=n is now available
for every admitted first stage in the two-wait proof.

## Complete lift coordinate and original-price bound
For unshifted inverses E(x)=2x and O(x)=(2x-1)/3, consider

    y --E^a O^v--> z --E^b O^w--> q, a,b,v,w>=1.

Exactly,

    z+1=2^v(2^a*y+1)/3^v,
    q+1=2^w(2^b*z+1)/3^w.                         (1)

Each denominator is mandatory. Equivalently, put

    F=2^(a+b+v)*y+2^(b+v)-(2^b-1)*3^v.

Then3^v divides2^a*y+1 and3^(v+w) dividesF, and
q+1=2^w F/3^(v+w). With y represented affinely, both undivided numerator
checks retain its entire6561 denominator. A successful q would have full
source clock N+9 and donor clock N+14+a+v+b+w.

Since y is a ternary unit, let a_v be the least positive root of
2^a*y=-1 mod3^v and let P_v=2*3^(v-1). The identity
v3(4^m-1)=1+v3(m), together with the order2 of2 modulo3, proves that2
has order P_v modulo3^v. Its powers therefore exhaust all the units,
so this root exists and every first wait is uniquely

    a=a_v+P_v*k, k>=0, 1<=a_v<=P_v.

Write g_v=2^P_v and

    z_v(k)+1=(2^v/3^v)(2^a_v*y*g_v^k+1).           (2)

This includes every interruption of a longer first O run; v is not forced
to be maximal. For distinct nonnegative integers k,j, elementary ternary
lifting gives

    v3(g_v^(k-j)-1)=v+v3(k-j),
    v3(z_v(k)-z_v(j))=v3(k-j).                   (3)

For negative k-j, exchange k and j; factor out the ternary unit
g_v^min(k,j) from the difference. For positive differences the identity follows
by the binomial lift of g_v=1+3^v*u, 3 not dividing u. The other factors in
the subtraction of(2) are ternary units after cancelling3^v. Thus(3) is an
exact integer identity, not statistical mixing.

Consequently k -> z_v(k) is a well-defined injective map on each finite ring
Z/3^w Z, hence a permutation. For each fixed v,b,w there is one residue

    k=k_w(v,b) mod3^w, 0<=k_w(v,b)<3^w,
    z_v(k_w)=-2^(-b) mod3^w.                    (4)

This gives a triangular digit decoder for the entire two-wait guard. At
fixed v,b,w, all higher nonnegative representatives increase z and q strictly,
so the least representative can exclude them at that FIXED COMPLETE suffix.
This does not compare different b,w or discard states with different future
native languages. No pointwise fixed-residue dominance is used.

The exact finite panel has9289 explicit checks. It reconstructs all24 first
interruptions and256 maximal second endings in1<=a,b<=32, including21
nonminimal first interruptions. Every shorter second O run is also checked.
There is no payer in that bounded panel. Small literal positive unit sources
and modular specializations of the actual y check(3) and the finite
permutations independently of the full-price test.

## The global price envelope

Assume a genuine two-wait payer0<q<n. Since q+1<=n<2^N and q+1 is a positive
integer multiple of2^w, w<N. The held one-block exclusion gives z>=n.
If b>=w then

    q+1 >= (4/3)^w*z+(2/3)^w > z+1

for z>1, so q>z>=n, a contradiction. For example the strict inequality
follows termwise from(4/3)^w-1 >= w/3 and1-(2/3)^w <= w/3.
Thus1<=b<w<N. Reversing the second equation in(1) gives

    z=(3/2)^w*(q+1)/2^b-2^(-b)<3^N.

The first equation makes z+1 a positive integer multiple of2^v. For N>=3,

    2^v<=z+1<2*3^N<2^(2N),

so v<2N. Finally if a>=2N, y>2^(N+1) and v<2N imply

    z+1 > (2/3)^(2N)*2^(2N)*2^(N+1)
          =2*(32/9)^N >2*3^N,

contradicting the preceding bound. Therefore

    1<=a<2N, 1<=v<2N, 1<=b<w<N.                (5)

This uses ordinary positive admission integers and the actual original
price. Finite3-adic solvability alone gives none of(5).

The least roots a_v are nondecreasing in v. An exact full-source lift to
precision4800 reaches a_v>=2N for the first time at v=4703; its preceding
root is below2N. The last root's valuation guard is independently replayed
by modular exponentiation. Hence EVERY two-wait payer in this class must have

    1<=v<=4702,
    0<=k<(2N-a_v)/P_v.                           (6)

The two-wait threshold is2N; the one-block threshold isN. A precision cap without the threshold would not prove(6).
The v=4703 least exponent has7453 bits; the checker reconstructs the exact root and2N. The written proof, not the finite check alone, supplies
the all-v implication.

The literal envelope panel checks33501 two-wait endings. To ensure the test
also exercises a paying case with an unpaid first stage, it includes the
explicit independent fixture N=5, price30, y121:

    121 --E O^5-->31 --E O^2-->27<30.

It satisfies every inequality in(5). The source is a formula calibration,
not a substitute for the hard original. Together with the control checks,
this script records42 explicit assertions.


## Scope and controls

The source prefix and reference entry are the3x+1 native words supplied by
L13113. Their second and third letters, respectively, fail on the stated
3x-1 and5x+1 controls. The local isometry alone distinguishes neither
convergence nor divergence. Positive integer admission quantities, the full
actual divisor and the unchanged q<n are used in the price envelope. No
rational or adic representative pays this source. The proof does not assert
that any least root is affordable when b,w vary.

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/native_frontiers/joint_lifts|Moving-root examples and a unit-entry noncoverage fixture show why the missing height statement is additional]].
