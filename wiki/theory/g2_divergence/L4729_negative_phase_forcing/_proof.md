---
name: theory/g2_divergence/L4729_negative_phase_forcing/_proof
title: Proof of the negative-phase forcing bound
desc: Exact difference transport and positive original forcing bound the length of a copied negative phase.
tags: []
sources: []
created: 2026-10-28T11:09:00Z
updated: 2026-10-28T11:09:00Z
---

# Proof of the negative-phase forcing bound

***

**Verification record.** Complete author derivation. Exact finite tests
supplement the symbolic proof; no independent review is recorded.

## Reference precision

Write e_r=v2(3z_r+1) and a_r=v2(3x_r+1). The initial
difference y_0-z_0 is 2^h X. Suppose

    y_r-z_r=3^r*2^(h-E_r)*X.

Since X is odd, the difference between 3y_r+1 and 3z_r+1 has
valuation h-E_r. For r<R, the assumption E_R<h implies
e_r<h-E_r. The summands have different valuations, so the
companion exponent equals e_r. Dividing their difference by 2^e_r
proves the identity at r+1. Induction gives, through R,

    y_r=z_r+3^r*2^(h-E_r)*X,
    s_r=h+L_r-E_r.

The strict precision condition matters: equality of the two valuations
can cause additional cancellation and requires the higher source bits.

## Original forcing

Put S_r=sum_(0<=i<r)1/(3P_i). The original recurrence gives

    x_(r+1)/P_(r+1)=x_r/P_r+1/(3P_r),
    x_r=P_r*(X+S_r).

Dividing the reference identity by 2^s_r yields

    q_r=z_r*2^(-s_r)-P_r*S_r.

Every z_r is negative: for a negative odd z, 3z+1<0 and division
by its positive power of two preserves the sign. Hence the two terms
in q_r cannot cancel. Under |q_r|<=C,

    P_r*S_r<=C.

For r>=1, the i=0 term gives S_r>=1/3, so P_r<=3C. For a fixed
1<=r<=R, using this bound for all 1<=i<r gives

    S_r>=1/3+(r-1)/(9C),
    C>=delta_r*(1/3+(r-1)/(9C)),
    r<=1+9C^2/delta_r,

where delta_r=min_(0<=i<=r)P_i. Taking r=R proves the finite bound.

## A fixed divergent source

By [[theory/g2_divergence/L4706_drop_charged_occupancy/_index|L4706's divergent-multiplier conclusion]],
P_r tends to infinity on a divergent positive integer history.
Since every P_r>0, its infimum is a positive attained value delta(X).
As delta_R>=delta(X), the finite bound implies

    R<=1+9C^2/delta(X).

The same argument applied to successive tails gives cofinal anchors
where the multiplier is minimal over its entire future, so their
relative delta equals one. No intersection of these anchors with
phase entries or prescribed H2 anchors is asserted.

## Controls and scope

For odd multiplier A and offset b=+1 or -1, the copied-reference
identity becomes y_r=z_r+A^r*2^(h-E_r)*X. The original forcing is
b*P_r*sum_(i<r)1/(A*P_i). The noncancellation in the proof uses
b=+1 and z_r<0; the 3x-1 sign reversal does not exclude its positive
cycles. For 5x+1, a corresponding finite conditional bound gives no
ternary occupancy theorem or ordinary-source occurrence result.

Every x_r,y_r,z_r here belongs to one fixed integer source. The finite
examples do not identify a sequence of changing source lifts with an
infinite ordinary realization. A new phase at a new anchor has its own
delta_t=inf_(r>=0)P_(t+r)/P_t; a uniform or amortized estimate on those
values is not part of the claim.
