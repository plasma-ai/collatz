---
name: theory/models_computation/pair_trace/L1404_joint_valuation_reset/return_tests
desc: "Complete discount payment on delayed poles and an expanding return, and the separate failure of late reset payment."
tags: []
sources: []
created: 2026-10-24T19:10:00Z
updated: 2026-10-24T19:10:00Z
---

# theory/models_computation/pair_trace/L1404_joint_valuation_reset/return_tests

***

These are author-recorded tests of
[[theory/models_computation/pair_trace/L1404_joint_valuation_reset/_index|the joint valuation correction]].
They use its full parameter formula, not a frozen comparison.

## A delayed pole and an expanding return

For a positive lift v2^K+z whose negative anchor first hits -1 at fixed
time tau, the valuation is bounded before tau and equals K-j+O(1)
at time tau+j for each fixed j>=0. Dividing the discounted sum by K
and using the height bound as a summable majorant gives
B_theta/K -> theta^tau. If the other endpoint has a bounded non-pole
anchor and both 3-adic valuations are bounded, Xi/K tends to
kappa(2-theta^tau). At a fixed configuration the full theta-change term
divided by K^2 is consequently

~~~text
beta*kappa^2*[(2-theta'^tau)^2-(2-theta^tau)^2]<=0
    when theta'>=theta.
~~~

For tau=0 this leading payment is zero; increasing theta cannot pay a
new quadratic cost at an already current pole.

For theta_t=(t+1)/(t+2), the actual positive 22-step adjacent return
1817598 -> 2072698 has the following endpoint sums, each obtained as an
exact rational finite preperiod plus the closed {1,2} cycle:

| configuration and discount | B(X)+B(Y), displayed approximately |
| --- | ---: |
| initial, theta=1/2 | 15.0029117583 |
| image, frozen theta=1/2 | 3.7998868460 |
| image, scheduled theta=23/24 | 48.0791683640 |

The evidence checks the exact rational inequalities scheduled minus
initial >2, and scheduled minus frozen >0. For actual positive lifts
n=2^K+1817598 with K>=22 and K=2 modulo 18, the b_3 sum is exactly
2 at both endpoints: use 2^18=1 modulo 27 initially, and the affine
formula (3^14 n+10623730)/2^22 finally. The discounted valuations tend
to those of the stated positive bases because they share K-O(1) bounded
valuation steps. Thus, with mu=3^14/2^22<2,

~~~text
Xi_final-Xi_initial -> 2log(mu)-kappa*delta B<0.
~~~

The finite initial and final Q values differ by a bounded amount. This
passes the expanding-return first test for a fixed beta, without proving
a global payment. The common-odd test n=2^(j+1)-2 is paid by the exact
identity in the proof; E_2(2)=5/2 remains compatible with this correction.

## Delaying the other reset

For each fixed j>=0 choose b in {1,...,3^j} with
2^(K+1)b=7 modulo 3^j (take b=1 for j=0). Put

~~~text
target=2^(K+1)b-6,
n=1+4^j*(target-1)/3^j.
~~~

This is a positive integer for large K. The first 2j steps are j adjacent
returns n -> (3n+1)/4, and lead to (target,target+1), d=0. At time
t=2j+3 one has Q=13; at t+1 it becomes
(K+v_2(b)-6)^2+(K+v_2(b)-4)^2. At time t the negative X anchor is
-2, one step before the pole, while the Y anchor is -5 on the basin
of the -5 cycle; at t+1 the anchors are -1 and -7. Their b_3 values
stay bounded for fixed j.

For constant beta the preceding limits give the exact full leading drift

~~~text
lim (P_(t+1)-P_t)/K^2
  =2-beta*kappa^2*[(2-theta_t)^2-1].
~~~

The changed final discount does not affect the leading coefficient,
because the final pole is current. If theta_t tends to 1, this expression
is positive at sufficiently late t=2j+3. This is a further unpaid transition,
even if a separate correction were to fix the 3-adic reset.

For comparison, the narrower scalar family Q+beta_t L^2+a_t L+b_t
cannot be uniformly coercive with bounded upper drift either. Coercivity
and the positive-anchor lifts force beta_t>=0 and a nonincreasing
beta_t; these arbitrarily delayed resets force a drop of at least
2/(2log 2)^2 at every time 2j+3. Infinitely many drops contradict a
finite beta_0. This says nothing about state-dependent matrices.

## Controls and scope

For shortcut 3x+5, a(x)=v_2(x+5), b_3(x)=v_3(x+5) and
L=log((X+5)(Y+5)) satisfy the same common-odd payment algebra and
monotone reset prediction. Yet starts 2 and 3 enter (1,4,2) and
(19,31,49,76,38), with odd frequencies 1/3 and 3/5. Thus positivity
and these payment identities alone do not distinguish the positive 3x+1
target. A full bounded-drift estimate is exactly what is absent.

The original 3x-1 and 5x+1 controls remain those stated in the
[[research/spine_potential/adjacent_pair_trace/quadratic_trace|quadratic trace]]:
E_4(H)/H^2 -> 1/9 and liminf E_8(H)/H^2>=1/9800. For 3x-1 the
sign-transferred a=v_2(x-1) is singular at the positive fixed point 1.
For 5x+1 the adapted a=v_2(3x+1) has the common-odd decrement but cannot
yield a universal coercive payment in view of its two cycles. No such
payment is inferred here.
