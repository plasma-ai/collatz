---
name: theory/spine_potential/paid_excursion/L8986_positive_restart_price_barrier/_proof
desc: "Proof of L8986."
tags: []
sources: []
created: 2026-10-28T02:25:59Z
updated: 2026-10-28T02:25:59Z
---

# theory/spine_potential/paid_excursion/L8986_positive_restart_price_barrier/_proof

***

For this original, x_q+1=(3/2)^q(m+1) for every q<=H. Every
coefficient of every suffix is at least one. Multiplying the restarted
price by the incoming coefficient (3/2)^q and dividing by
(m+1)^alpha(H+1)^theta gives exactly L(q,H). Its logarithm is a
linear function of q plus theta*log(H-q+1), hence is concave. The
minimum on 1<=q<=H is at an endpoint. At q=1 it tends to
(3/2)^(1+alpha)>1. At q=H its exponential numerator dominates
the polynomial denominator. This proves the assertion, and convex
averages of numbers strictly above one remain strictly above one.

For the source-linear price on any actual admitted tail, the complete ratio is

    lambda_q*(x_q+1)*(u-q+1)/((m+1)(u+1))
      =lambda_q^2 * Gamma_q/(m+1) * (u-q+1)/(u+1).

Admission means every lambda_j/lambda_q for q<=j<=u is at least one.
Enumerating all admitted cuts gives the exact minima:

| original m | endpoint u | allowed cuts | minimum loss |
| ---: | ---: | --- | ---: |
| 27 | 44 | every nonzero integer | 6/5 at q=3 |
| 27 | 44 | multiples of four | 369/140 at q=4 |
| 31 | 36 | multiples of four | 486243/75776 at q=8 |
| 2^55-1 | 52 | multiples of four | 321489/13568 at q=4 |

These finite enumerations retain the entire relative interval, the shifted
endpoint, and the clock. A separate admission failure occurs at original
m=27,q=8: x_q=242, lambda_q=2187/256, and the next relative
coefficient is 1/2 although the original coefficient is 2187/512>1.
Thus relative killing cannot replace original killing. The decoder's
forced first run also has the same loss: on m=2^24-5,u=24,q=3,
the whole remaining tail is relative-live but the ratio is
155713503/139810100>1.
