---
name: theory/g2_divergence/L9439_binary_integer_multiset_separation/_proof
title: "Proof: Finite-budget separation on an integer binary orbit"
desc: "An infinite integral binary recurrence separates every k-multiset of states for k below its denominator, yielding a finite lower bound on the original source."
tags: []
sources: []
created: 2026-10-28T06:16:58Z
updated: 2026-10-28T06:16:58Z
---

# Proof: Finite-budget separation on an integer binary orbit

***

## Integral propagation

For an integral finite filter gamma and integer t, put

    N_r=sum_i gamma_i y_(i+r)-t,
    X_r=sum_i gamma_i s_(i+r)-t.

The recurrence gives Q N_(r+1)=P N_r-D X_r. Since gcd(D,Q)=1,
N_r=0 implies Q divides X_r. If every future |X_r|<Q, induction
forces all N_r and X_r to vanish.

Writing k_plus=sum max(gamma_i,0) and k_minus=sum max(-gamma_i,0),
the exact range of a binary defect is [-k_minus-t,k_plus-t].
Thus k_plus-t<Q and k_minus+t<Q are sufficient. Neither a bound
on each coefficient nor nonvanishing of the source polynomial is
a substitute for this total defect bound.

## Separation

Suppose two k-multisets have the same sum. Their multiplicity
difference gamma has sum zero and equal positive and negative
mass at most k<Q. With t=0 the propagation argument gives N_r=0
at every future shift.

Iteration, with the whole deposit retained, gives

    lambda^(-n)y_n
      = y_0-D sum_(j<n) s_j Q^j/P^(j+1) -> c,
    c>=y_0-1>0.

Divide N_r=0 by lambda^r and let r tend to infinity. Then
c gamma(lambda)=0. A nonzero integer polynomial vanishing at the
reduced rational P/Q must have leading coefficient divisible by Q.
Here every coefficient has absolute value at most k<Q. Thus
gamma is zero, proving the two multisets agree.

This uses one infinite ordinary integer orbit twice: N_r is integral
at every shift, and its normalized real limit has the same positive
source c. Refreshed finite lifts do not supply these infinite premises.

## Counting and its limit

All y_n have the same residue modulo D: reduce the recurrence modulo D
and cancel Q. They are strictly increasing, since
y_(n+1)-y_n=D(y_n-s_n)/Q>0. Thus k-multiset sums lie in one residue
class between k y_0 and k y_T. There are binom(T+k,k) such sums.
The counting inequality follows, using y_T<=lambda^T y_0. In particular,

    y_0 >= D (binom(T+k,k)-1) Q^T / (k(P^T-Q^T)).

At (P,Q,k,T)=(243,128,127,141) this exact rational is strictly between
8095283448019367955201255018460398806790 and the next integer.
The evidence checks both strict inequalities without floating arithmetic.

For fixed k the right side tends to zero as T tends to infinity.
Its supremum is finite. Shifting to a later source only makes this
fixed exclusion easier to satisfy. No arbitrary-H2 extraction is
proved here.

At (P,Q,k,T)=(3125,128,127,5) the bound has floor 841, which does not
exclude the quinary original class 881 modulo 2997. At P=3,Q=2
the everywhere-defined integer map F(2a+s)=3a+s has infinite
positive orbits; the finite bound does not contradict them.
