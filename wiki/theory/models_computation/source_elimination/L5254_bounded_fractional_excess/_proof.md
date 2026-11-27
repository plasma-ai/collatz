---
name: theory/models_computation/source_elimination/L5254_bounded_fractional_excess/_proof
desc: A finite-shadow hypothesis excludes any bounded odd excess beyond the original reserve. The argument retains its exact scope.
tags: []
sources: []
created: '2026-10-26T20:00:00Z'
updated: '2026-10-26T20:00:00Z'
---

# theory/models_computation/source_elimination/L5254_bounded_fractional_excess/_proof

***

Author-recorded proof; no independent verification is claimed.

For the shortcut map T(n)=n/2 on even n and (3n+1)/2 on odd n,
write n+1=2^i3^s v for a positive odd integer, with gcd(v,6)=1, and put

    pi(n)=(i+s,v), Q(j,v)=pi(oddpart(3^j v-1)), rho(j,v)=2^j v.

The fiber of (j,v) is {2^i3^(j-i)v-1:1<=i<=j}, and rho is its least
positive representative plus one. Unless a paragraph states a weaker guard,
the packet input is ell>=3, d>=1, n=3^d u, gcd(u,6)=1,

    n+5=2^(3ell+1)C, C positive odd, U=9^ell C=31 mod32,
    t=3ell+2, q=2ell+1, Y=(3U-7)/2, Yprime=(3Y+1)/2.

The actual forward word w=(OOE)^ell OE sends n to Y. The original rank
is rho(pi(n))=n+1. Odd inverse letters always mean the literal map
(2m-1)/3 on positive integers m=2 mod3; E means m -> 2m.

For an
integer E>=1 put

    B_E=floor((5*3^E-1)/2^E).

Suppose each positive beta<=B_E reaches 1 with at most tau_E odd letters.
This is a finite hypothesis, verified by the retained exact shadow computations for E<=12. If

    d>tau_E,
    4^d*2^E > 2^(2*tau_E+1)*3^(d+E),                (2)

then no positive m<n reaches Y with at most d+q+E odd letters, regardless
of clock; replace q by q+1 for Y'.

Proof. [[theory/models_computation/source_elimination/L5253_packet_exit_inverse_reserve/_index|L5253 supplies the integer cuts and the pre-reserve exclusion]] handles paths ending before reserve exhaustion. On a longer
path, cut exactly when k=d+q. Relative to the integer cut at t let

    m_0=delta_0*n+beta_0,
    delta_0=2^h/3^d.

Here beta_0 is an integer >=1: the reserve-exhausting last O maps an
integer beta congruent to 2 modulo 3 to a positive integer, never to zero.
Also beta_0/delta_0<5. An inverse E sends m+1 to 2m+1>=m+1;
an inverse O multiplies m+1 by 2/3. At most E further odd letters and
m<n therefore imply

    n>=m+1 >=(2/3)^E(m_0+1) >(2/3)^E delta_0*n.

Thus delta_0<(3/2)^E and 1<=beta_0<=B_E.

At the integer cut let the odd count be k_0<=q, and put g=q-k_0>=0.
The beta_0 forward shadow reaches the cut shadow after h literal letters
with d+g odd letters. It reaches 1 after at most tau_E of those odd
letters. Since d>tau_E, the remaining at least d-tau_E odd letters
occur in the cycle 1,2. They require at least 2(d-tau_E)-1 total letters.
Hence

    delta_0 >=2^(-2*tau_E-1)(4/3)^d.

This contradicts (2). For Y' the same argument starts from its integer
cut at t+1 with q+1; the integral shadow and ratio bound are identical.
This proves the assertion. It does not assume that every positive shadow
terminates: only the displayed finite interval is used for a given E.

Exact finite shadow orbits and integer comparisons give:

| E | B_E | tau_E | sufficient d>= |
| --- | --- | --- | --- |
| 1 | 7 | 5 | 28 |
| 2 | 11 | 6 | 35 |
| 3 | 16 | 6 | 36 |
| 4 | 25 | 7 | 42 |
| 5 | 37 | 41 | 208 |
| 6 | 56 | 41 | 209 |
| 7 | 85 | 42 | 215 |
| 8 | 128 | 43 | 221 |
| 9 | 192 | 45 | 232 |
| 10 | 288 | 46 | 239 |
| 11 | 432 | 52 | 269 |
| 12 | 648 | 52 | 270 |

In particular the fixed packet inputs (ell,d,u)=(3,5643,1) and
(4,50443,1) admit no original-rank reduction at either first-exit member
through twelve additional canonical odd letters. An extra bounded odd
budget is therefore the wrong repair for those inputs. This result does
not rule out excess growing with d, different meetings, or an unbounded
fractional carry grammar.

The finite hypothesis concerns the positive-sign map on the displayed
interval, not all positive integers. For either native altered map the
corresponding interval can contain a nonabsorbing control cycle, so the
same finite termination hypothesis is unavailable. The control-cycle
potential imported from L5253 obstructs an incoming supplier; it is not a
convergence argument for that control. All clocks and valuations refer to
one fixed original n. A rational shadow after the reserve is not used as
an integer source.
