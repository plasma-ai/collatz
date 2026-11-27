---
name: theory/g0_cycles/L2616_profile_prefix_capacity/_proof
desc: Shared-vertex exponent-prefix packing bounds every feasible coarse-cost circulation by o(d).
tags: []
sources: []
created: 2026-10-28T02:23:43Z
updated: 2026-10-28T02:23:43Z
---

# theory/g0_cycles/L2616_profile_prefix_capacity/_proof

***

## Exact prefix count

Use [[theory/g0_cycles/L2614_literal_unit_profile_dual/_index|L2614's graph, coarse weight and capacity convention]].
Fix a positive n-letter word with exponent sum s<t. Composing its
congruent rows gives 2^s*h_n=3^n*h_0+B_word modulo 2^t.
The last h_n is odd, and s+1<=t, so h_0 is forced into the class

    h_0=(2^s-B_word)*3^(-n) mod 2^(s+1).

There are binom(s-1,n-1) such words and at most
floor(L/2^(s+1))+1 possible initial vertices for each. This is an
upper bound even if some starts have multiple admissible paths.

## Use conservation without independence

If T=0 the conclusion holds. Otherwise normalize the flow to its stationary
Markov path law: vertex mass is f_h/T, and the transition from h to v
has probability f_(h,v)/f_h when f_h>0. Equality of incoming and outgoing
mass at each shared vertex proves stationarity. Multiplying by T gives
an n-step path measure of total mass T. From any fixed initial vertex,
the mass of paths with a specified word is at most f_h<=1. The total
mass G of paths with exponent sum<=m is therefore at most B(L;n,m).
This is a proof device for a fixed circulation, not a probabilistic orbit
assumption or a claim of independence of exponents.

Every path outside this event has sum at least m+1. Stationarity and the
coarse cost hypothesis give

    (m+1)(T-G) <= n*sum f*ell
               <= (8/5)n*T + n*sum_h f_h/(2h).

Ignoring parity and nonmultiples of three only increases the last sum.
Cover 7<=h<M<2^(t+2) by the t dyadic blocks with indices 2,...,t+1.
In each block the sum of 1/(2h) is at most 1/2. Thus the sum is
at most t/2. Substitute G<=B and rearrange by the strictly positive
denominator to prove the stated inequality.

## A uniform explicit envelope

Let j=floor((t-1)/8)>=1, n=5j, m=8j, and r=65536/84375<1.
The generating function for the weighted word counts is
(z/(2-z))^(5j). For z=3/4, terms with s<=8j satisfy z^s>=z^(8j),
and hence

    sum_(s=5j)^(8j) binom(s-1,5j-1)*2^(-s) <= r^j.

The single binomial probability with success probability 5/8 gives
binom(8j,5j)<=(256r)^j. Summing the constant terms of B uses
sum_(s=5j)^(8j)binom(s-1,5j-1)=binom(8j,5j).
Since L<12d and d>=2^(8j-1),

    B/d <= 6r^j + (256r)^j/d <= 8r^j.

Here m+1-(8/5)n=1, so

    T/d <= 8(8j+1)r^j + 5jt/(2d) = o(1).                  (ENVELOPE)

The bound is O(d^alpha log d), where alpha is the binary entropy
H_2(5/8)<1: 8+log_2(r)=8*alpha. The evidence checks the entirely
rational envelope at j=48 is less than 1/50, using the largest value
of t/2^(t-2) over the block, attained at t=8j+1. Its first term
decreases for j>=4 because (41/33)r<1 and the ratio decreases.
The second term decreases thereafter because its quadratic numerator
is divided by 2^(8j-1). Thus d>=2^383 implies T<d/50.
An eligible source with L>=(101/25)d requires
K>=ceil((L-4d+1)/2)>=d/50, a contradiction.

The short evidence checks all initial residues for 118 words in the
graphs d=16,128,256. They test the prefix construction; the displayed
argument supplies the unbounded quantifiers. The theorem retains actual
integer starts, both flow incidences, and capacity one. For other
multipliers or offsets the residue word and cost premise change; the
ordinary control cycles are not counterexamples to this conditional bound.
The bound leaves the range L<=4d+o(d) open, including L<4d.
