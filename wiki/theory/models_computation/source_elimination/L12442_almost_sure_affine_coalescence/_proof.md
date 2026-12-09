---
name: theory/models_computation/source_elimination/L12442_almost_sure_affine_coalescence/_proof
title: "Almost-sure affine coalescence of two Collatz tracks: argument"
desc: "A uniform exponent-return tail and stopped-noise moment yield affine absorption for a Haar base and fixed integer relation; ordinary exceptions remain."
tags: []
sources: []
created: 2026-10-29T22:55:00Z
updated: 2026-12-09T08:21:53Z
---

# Almost-sure affine coalescence of two Collatz tracks: argument

***

For T(x)=x/2 or (3x+1)/2 on Z_2, take X Haar and Y=3^d X+c,
with integers d>=0,c. Almost surely some common finite time has both
equal values and equal homogeneous coefficients. Equivalently the normalized
relation chain (d,c) reaches (0,0), allowing exchange of the tracks and
normalizing c>=0 at d=0. This proves no assertion for a prescribed integer.

## Native chain and holding times

Every length-t parity word specifies one residue modulo 2^t: its affine
map has odd numerator multiplier 3^a. Conditional on that residue, the
current iterate is Haar. The two tracks' words are both determined by
the same initial residue modulo 2^t, since the initial affine multiplier
is odd. (This is the classical parity-vector residue bijection of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]]; attribution only.) Thus their joint history reveals no additional future bits.
Exchanging the tracks also preserves this conditional Haar property.

At a state Y=3^d X+c the next bit of X is fresh and fair. If c is even,
both parities agree: c becomes c/2 or (3c+1-3^d)/2; d stays fixed.
If c is odd and d>0, the two choices give

    (d+1,(3c+1)/2), (d-1,(c-3^(d-1))/2).

At d=0 the latter choice exchanges the tracks and becomes
(1,(1-3c)/2). At d=0 replace c by |c|.

For d>0, the number L of subsequent matching letters is exactly
v2((3^d-1)X+c). Equal first L parity bits are equivalent to equal inputs
modulo 2^L: while the branches agree their difference is multiplied by
an odd unit and divided by 2 at each step. Put v=v2(3^d-1). If
v2(c)<v then L=v2(c); otherwise L=v+G with P(G>=r)=2^-r.
Thus each holding time before a mismatch is stochastically bounded by
3+log2(d+1)+G. Elementary factorization gives v=1 for odd d and
v=2+v2(d) for even d.

At a mismatch the upward/downward choice is fair given all the previous
information: c is already odd, while the next bit is unrevealed. Hence the
embedded d-chain before hitting 0 is a simple symmetric walk. It reaches
0 almost surely. Each holding time is finite almost surely; its sole infinite
exception is the one solution of (3^d-1)X+c=0 in Z_2, when a solution exists.

Starting from d=0,c odd, the first letter puts d=1. Let tau be the next
return to 0; from even c take tau=1. Uniformly in c,

    P(tau>t) <= C sqrt(log(t+2)/t),                  (1)

for an absolute finite constant C. To verify (1), let n be the integer part
of t/(8 log2(t+2)). Until its nth jump a walk started at 1 has d<=n+1;
its first n holding times are dominated by n copies of
3+log2(n+2)+G, with conditional geometric tails. Exponential Markov bounds
bound the probability that these take more than t by an exponential in
-t, after enlarging C for small t. The probability that the simple walk
has not returned by jump n is 2^(-n) binomial(n,floor(n/2)), by reflection,
and is O(n^-1/2). The elementary central-binomial bound follows by induction
on n/2 using the successive ratio (2m+1)/(2m+2). No independence between directions and
holding times is needed. In particular P(tau>t)<=C_0 t^(-2/5).

## Uniform noise at an exponent return

Keep the two physical labels fixed. Write their iterates as

    X_t=rho_X(t) X+B_X(t),
    Y_t=rho_Y(t) (X+c)+B_Y(t),

starting at d=0. B_X,B_Y start at 0 and follow B -> B/2 or (3B+1)/2.
Each track has marginal iid fair parity bits. For 0<q<1,

    r_q=(1+3^q)/2^(q+1)<1,
    sup_t E B_X(t)^q, sup_t E B_Y(t)^q <= 2^(-q-1)/(1-r_q).

This uses (u+v)^q<=u^q+v^q. At tau the homogeneous multipliers are equal
to rho=3^a/2^tau. rho_X(t)^p is a nonnegative supermartingale for
0<p<1; optional stopping at tau>=1, first at bounded times and then
by Fatou, gives E rho^p <= r_p<1.

The deterministic-time moment bound also controls the noise at tau.
Take q=1/2, p=1/10. On 2^n<=tau<2^(n+1), Holder's inequality and (1) give

    E[B_X(tau)^p; 2^n<=tau<2^(n+1)]
      <= (2^(n+1) M_q)^(p/q)
         (C_0 2^(-2n/5))^(1-p/q)
      <= C_1 2^(-3n/25).

The same holds for Y. Summation proves a finite bound C_2 independent
of c. This controls the noise at the return time, rather than only at
each fixed deterministic time.

At the return, c_new=|rho*c+B_Y(tau)-B_X(tau)|, so

    E[c_new^p | c] <= r_p c^p+C_3.                 (2)

Consequently the return chain hits a finite set {0,...,M} almost surely
from any c. Choose M so that (1-r_p)M^p>2C_3; outside it the stopped
process c^p has a fixed negative drift. Taking expectations at the
minimum of the hitting time and n gives a uniform bound on the expected
number of return steps before entry, then let n grow. It revisits a
finite set indefinitely unless absorbed.

## Every finite carry has an explicit absorption word

The driving bit always means the current smaller-coefficient track; label
exchanges are part of the normalized chain. From (0,c), c>=1:

* If c is even, bit 0 gives (0,c/2).
* If c=3 modulo 4, bits 01 give (0,(3c-1)/4)<(0,c).
* If c=1 modulo 4 and c>1, bits 11 give (0,(3c+1)/4)<(0,c).
* If c=1, bits 001 give (0,0).

Every displayed choice is an exact integer transition and strictly decreases
the nonnegative ordinary carry at its next return. Thus every finite state
in {0,...,M} has a finite absorption word. The finite maximum of their
lengths gives a common positive success probability. Repeated visits to
that set and the Markov property force absorption almost surely. The
initial d>0 case first returns to d=0 as above.

## Packet consequence and controls

For z=3^(A0+G j), G=4*3^22, and Haar j in Z_2, z is Haar on
9+16 Z_2: v2(3^G-1)=4 and exponent lifting gives a bijection of the
finite residue classes. Set X=z-10, Y=3z-1, so d=1,c=29. A full-Haar
almost-sure assertion remains true conditioned on z=9 modulo 16.
Thus for almost every 2-adic parameter j there is a finite i with

    T^i(3^A-10)=T^i(3^(A+1)-1), b_X=b_Y+1,

as a native affine identity on an open binary cylinder. Every ordinary
j>=0 in that cylinder has the actual cheaper canonical donor 2^(A+1)
and full clocks N+36+i, A+1+i. The theorem does not assert that a
prescribed ordinary j belongs to their union.

The paying ordinary parameters have natural density 1. Indeed the successful
set is a union of binary cylinders of Haar measure 1. For every epsilon a
finite union of those cylinders has measure greater than 1-epsilon and the
same natural density among j>=0. Every ordinary member of that finite union
has the literal merger and strict original price just described. Taking
the lower natural density and then letting epsilon decrease proves the
claim. This transfer supplies density 1, never coverage of every integer.

The proof of almost-sure absorption also works with odd affine constant -1;
it cannot exclude the exceptional integer cycles of 3x-1. For 5x+1,
r_q=(1+5^q)/2^(q+1)>1 for q>0, so the moment contraction fails.
Neither a stochastic hitting result nor an affine identity alone forces
any of the four retained control cycles to terminate.


## Joint filtration and the stopping-time use

A complete joint history is still a single initial residue modulo 2^t.
Writing that base as r+2^t U, either current physical track is an odd-unit
affine function of U. A label exchange determined by the history therefore
preserves the unrevealed Haar law. Applying this argument on each finite
stopping-time cylinder also justifies the strong-Markov use.

For the geometric holding variable,
E exp(theta G)=1/(2-exp(theta)). Take theta=log(4/3) and multiply the
conditional moment bounds successively; directions need not be independent
of waits. The first departure letter changes the clock bound by only one.
The bound on rho at a return starts after the first step and uses Fatou;
no independence of rho and the stopped noise is assumed.

The finite-set trials can be made disjoint. At entry run the chosen finite
absorption word; after failure, wait for the next exponent return and next
finite-set entry. Both waits are finite almost surely. Each trial has a
uniformly positive conditional probability of success.

The packet consequence consumes the actual prefix and price from
[[theory/models_computation/source_elimination/L12433_exit_coalescence_payer/_proof|L12433's packet construction]].
Here A0=121033243190. As another immediate application, Haar odd u in
(1+u,1+6561u) follows one E on both tracks, leaving a Haar base and
the relation Y=3^8 X-3280. The theorem applies to that pair as well.
It supplies no prescribed ordinary realization or exact tail exponent.

The evidence entry point checks finite transitions, holding-time identities
and explicit carry-decrease words. These are interface checks, not a finite
proof of almost-sure hitting. The full argument remains author-recorded.
