---
name: theory/models_computation/source_elimination/L12446_coupled_wait_geometry/_proof
title: "Proof of L12446"
desc: "Exact two-wait admission, valuation matching, safe clock bounds and a joint exponent graph preserve the ordinary selection gap."
tags: []
sources: []
created: 2026-10-30T02:00:00Z
updated: 2026-10-30T02:00:00Z
---

# Proof of L12446

***

## Native admission and valuation matching

Applying the letters gives

    h2=2^u(2^r X+1)/3^u,
    Q0=2^v[2^(s+u)(2^r X+1)-3^u(2^s-1)]/3^(u+v).

Final divisibility forces the first division modulo 3^u, and then the
whole second division. No earlier invalid division can become integral
under later letters: its numerator stays a 3-adic unit after subtracting
an integer or multiplying by 2. Native states starting at H>=2 stay >=2.

If h2>=R and s>=v, then

    Q0 >= (4/3)^v(R-1)+(2/3)^v > R,

where the last inequality holds at v=1 for R>=3 and increases with v.
Thus s<v. For e=v3(2^s-1), e>=v would imply
s>=2*3^(v-1)>=v, impossible. In F the second summand has valuation
u+e<u+v; cancellation therefore forces v3(L)=u+e.

For lambda>=1, let r_lambda be the least admitted first wait modulo
2*3^(lambda-1), and take 0<=e<lambda and u=lambda-e. Along that
first-wait class, the difference of the middle
values at k,k' has valuation e+v3(k-k'), by
v3(4^m-1)=1+v3(m). Consequently a fixed second guard determines one
quotient class k modulo 3^(v-e). Varying the guard remains free: this is
a graph, not a nonexistence theorem.

## Safe finite clocks

If R<2^N, the positive integer endpoint is divisible by 2^v, so v<N.
Because E^s(h2)>=h2,

    2^u <= h2 < (3/2)^v R < 3^N < 2^(2N),

and u<2N. Also X>=R-1>=R/2 and E^s(h2)>2^(s-1)h2 imply

    Q0 > 2^(r+s-2)*(2/3)^(u+v)*R.

Hence r+s<u+v+2<3N+2 and the full word length is below 7N+2.
The sharper proposed r<N bound is not established by these inequalities.

## Joint total-wait coordinate

With T=r+s,

    F=2^(T+u)X+(2^u-3^u)2^s+3^u.

The coefficient 2^u-3^u is a unit modulo 3, proving the stated exponent
lift. An admitted word requires 3-free X; otherwise its first O fails.
For 3-free X the exponent target is also a unit, so its lift is unique. At any precision q whose period 2*3^(q-1)>T, at most its least
positive representative can lie in 1<=s<=T. With C=2^u-3^u,

    2^r(T)=-C*2^T/(2^(T+u)X+3^u).

For T,T' of the same parity the ratio of these expressions minus one is

    3^u*(2^(T-T')-1)/(2^(T+u)X+3^u).

The denominator is a unit and r(T)-r(T') is even. The binomial lifting
identity proves the difference valuation in the statement. At finite
precision this equality is read strictly below q-1. It makes no assertion
about real order of the least exponent representatives.

For the counterexample, let qdagger(T) be the least q with
5*2^(T+q)<3^q. At X=7381 and u=1, T=1 has qdagger=6 and least s=22.
At T=2 it has qdagger=8 and least s=1. Here r=u=s=1,
F=8*7381+1=3^10 and v=9. The inverse word E O E O^9 sends 7382 to
512, with middle state 9842>7382. Forward, the native word O^9 E O E
sends 511 to 7381. Both ranks are even and 3-free. A failed total-wait
lift cannot terminate a search over changing T.

## Scope and controls

These are integer admission and price statements. The complete 3x-1 and
5x+1 control cycles remain cycles. The contraction 2/3 and the bound s<v
do not transfer unchanged to 5x+1. For the packet, the original-price
necessary condition is proved separately by L12447. No fixed ordinary
source is selected by the graph alone.
