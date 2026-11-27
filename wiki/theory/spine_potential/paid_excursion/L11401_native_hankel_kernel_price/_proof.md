---
name: theory/spine_potential/paid_excursion/L11401_native_hankel_kernel_price/_proof
title: "L11401: Proof"
desc: "A normal binary or bounded-digit Hankel window forces a costly integer spanning direction at its unchanged positive original."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# L11401: Proof

***

Put d=p-q. Iteration gives the strict envelope

    Z_n <= (Z_0+E)rho^n-E < (Z_0+E)rho^n.

For c in the kernel, the complete admitted interval gives
qS_(i+1)=pS_i for 0<=i<M, so q^M S_M=p^M S_0.
Coprimality implies q^M divides S_0. The stated weighted-size test
gives |S_0|<q^M, hence S_0=0 and then S_i=0 for 0<=i<=M.
This uses the endpoint Z_(M+J-1), not a truncated state vector.

Suppose now J>=M+2 and the displayed Hankel determinant is nonzero.
If Z_[0,J) lay in row_Q A, write

    Z_j=sum_(i<M)a_i e_(j+i),    A_0(x)=sum_(i<M)a_i x^i.

The polynomial b(x)=(qx-p)A_0(x)-d is nonzero, since b(p/q)=-d.
The state recurrence gives sum_(k<=M)b_k e_(j+k)=0 for
0<=j<=J-2, including j=0,...,M. Thus H_(M+1)b=0, a
contradiction. The state vector therefore has nonzero evaluation on
some element of every rational-spanning integer set of the kernel.
That element must fail the weighted-size test, proving the strict price.

Integer endpoints supply divisibility. Positivity and one unchanged
original supply the real envelope. A positive rational source has the
envelope but not the integer divisibility; a 2-adic source has no such
real positivity bound. These are different uses of the hypotheses.
