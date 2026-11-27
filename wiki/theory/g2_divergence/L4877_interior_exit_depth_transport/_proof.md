---
name: theory/g2_divergence/L4877_interior_exit_depth_transport/_proof
title: "Interior exits and complete depth transport — proof"
desc: "Last-interruption charging, exact all-sign entry and exit maps, and the limits of a valuation-only supplier."
tags: []
sources: []
created: 2026-10-27T23:20:00Z
updated: 2026-10-27T23:20:00Z
---

# Interior exits and complete depth transport — proof

***

## The last interruption

Write d_z(s)=v2(T^s(z)+1). At an ordinary positive integer x, the
number of consecutive shortcut odd steps is exactly v2(x+1).
Consider a remaining Y-odd run of length d starting at s>=t0.
An input-even state within this run is an interruption. There are
m<=J interruptions. Each is preceded, since the previous interruption
or the start of the run, by a common odd segment of length at most H:
that segment ends strictly inside the Y-run. A segment can have length
zero when two interruptions are consecutive.

Let delta be one plus the offset of the last interruption, or zero
if there is none. Then

    delta <= m(H+1) <= J(H+1).

If delta<d, the remaining d-delta letters are common odd, so
d_n(s+delta+1)>=d-delta. For s=t+u this gives

    3d-2u <= D_n(t+1)+5delta.

If delta=d, then 3d-2u<=3J(H+1), while D_n(t+1)>=0. Even Y
states have d=0 and cause no difficulty. Taking the supremum over
every u>=0 proves the claimed complete-envelope inequality. No future
window is truncated.

For the last clause let a_t=s_n(t+1)-s_h(t), where s counts odd
steps before the indicated clock. During a Y-odd run a never increases,
and decreases by one at precisely the input-even steps. If a lies in
[A,B] on the tail, there can be at most B-A such steps in a run.

## All-sign carry entries

Put p=3^max(a,0), q=3^max(-a,0), b=qX-pY and
c=b+q-p=q(X+1)-p(Y+1). Initially (a,b,c)=(1,2,0).
For actual parities f=X mod 2, e=Y mod 2, set

    a'=a+f-e,    k=f+min(a,0)-min(a',0).

Direct substitution of the shortcut map gives k in {0,1} and

    2c'=3^k c+q'(1-f)-p'(1-e).

For a step other than a common odd step, write this as
2c'=3^k(c-kappa). The complete table is:

| (f,e) | Lag condition | kappa |
| --- | --- | --- |
| (0,0) | any a | p-q |
| (1,0) | a>=0 | p |
| (1,0) | a<0 | 1 |
| (0,1) | a>0 | -1 |
| (0,1) | a<=0 | -q |

When c' is nonzero, v2(c')=v2(c-kappa)-1. Thus bounded lag leaves
only finitely many entry centers kappa. It does not leave finitely many
values of c-kappa or finitely many odd units.

## Exact interior exit

Suppose c is nonzero and Y is odd. Set j=v2(c), R=v2(Y+1).
If j<R, then v2(X+1)=j, because p,q are odd. The next j steps
are common odd, leaving the same a and carry 3^j u, where
c=2^j u and u is odd. The next input is even and the output is odd.
After that interruption,

    a_new=a-1,
    c_new=(3^j u+1)/2                    if a>0,
    c_new=3(3^j u+3^(-a))/2             if a<=0.

The full original powers P=3^s_n(t+1), Q=3^s_h(t) become
3^j P and 3^(j+1)Q. These multipliers are part of the same
actual history; they cannot be discarded when comparing different exits.
If j>=R, the common odd run covers the entire remaining Y-run and
needs no bound for the last-interruption argument. If c=0 it also
covers that run, directly from q(X+1)=p(Y+1).

A price bound at the instant just before each interruption is enough
to bound the preceding common segment. In particular, if

    |c_exit| < (n+1)3^K,

then 3^j<=3^j|u|=|c_exit| and j<K+log_3(n+1). The
[[theory/g2_divergence/L4874_half_source_normalized_price/_index|open normalized price]]
would imply this inequality when |a|<=K; it is not used as an
established premise here. Different exits need not have the same u,
so this observation is not increasing ternary divisibility of one fixed
rational defect.

## Height variation and its missing input

For comparison, let E=c/q=(X+1)-3^a(Y+1) and Z=X+1.
The exact recurrences, including negative lag, are

    E'=(3^f/2)E+g,
    g=((1-f)-3^a'(1-e))/2,
    Z'=(3^f/2)Z+(1-f)/2.

If |a|<=K, then |g|<=(1+3^K)/2=:G. Positivity of Z gives
the variation-of-constants estimate, for t>=s on that tail,

    |c_t| <= 3^K Z_t [|E_s|/Z_s+G sum_(j=s+1..t) 1/Z_j].

Indeed the homogeneous product from j to t is at most Z_t/Z_j.
This estimate supplies no uniform carry bound without further original
arithmetic. The integer c itself does not use the homogeneous factor
3^f/2 across a change of negative lag. On the actual source n=167,
clock 28 has (X,Y,a,c)=(122,377,-1,-9); the next carry is -9,
with k=1 although f=0.

## Integrality and controls

The fixed ordinary source supplies both positive histories and their
full original prefixes. The transport argument is a conditional charging
lemma; it does not create an occurrence or distinguish arbitrary formal
words without the stated bounds. Exact carry entries likewise do not
bound their real odd units. For example, the positive free endpoints

    Y+1=2^(j+1)(u+1),    X+1=3(Y+1)-2^j u

have c=-2^j u and an interior run of length j for every positive odd u.
This is a free-endpoint control, not half-source provenance.

The signed shadow cycle -9,-4,-6 repeats under one input zero and
two common odd steps. Under V->1-V it is the positive 3x-1 cycle
10,5,7. Its repetitions have bounded common segments and unbounded
interruption count: an output run 1^(3q+2) can have input
(011)^q01, so J=q+1 and the last interruption delay is 3q+1.
A bound on H alone cannot replace J. No positive 3x-1 cycle is
excluded by this conditional comparison. The last-interruption argument
also has conditional analogues for other multipliers; no unconditional
5x+1 convergence statement follows.
