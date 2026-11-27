---
name: theory/models_computation/pair_trace/L1404_joint_valuation_reset/_proof
desc: "Monotone discounted reset prediction supplies exact partial payments; powers of three force an unpaid quadratic jump."
tags: []
sources: []
created: 2026-10-24T19:10:00Z
updated: 2026-10-24T19:10:00Z
---

# theory/models_computation/pair_trace/L1404_joint_valuation_reset/_proof

***

This is the author proof of
[[theory/models_computation/pair_trace/L1404_joint_valuation_reset/_index|L1404]].
The height bound T^j(x)+1<=(3/2)^j(x+1) shows all discounted series
are finite without convergence. Coercivity follows from
Q=2(r+d/2)^2+d^2/2.

## Full payment interface

The exact valuation identity is a(Tx)-a(x)=-q(x)+b_reset(x). Hence
u_j=a(T^j x)+j is nondecreasing, with increment
1-q(T^j x)+b_reset(T^j x). Summation by parts gives

~~~text
B_theta(x)=(1-theta) sum_(j>=0) theta^j [a(T^j x)+j]
 =a(x)+sum_(j>=0) theta^(j+1)[1-q(T^j x)+b_reset(T^j x)].
~~~

In particular B_theta>=a and is nondecreasing in theta. At the fixed
next configuration Omega'=(X',Y',d'), write

~~~text
delta B = sum_(j>=0)(theta'^(j+1)-theta^(j+1))
  *[2-q(T^j X')-q(T^j Y')
     +b_reset(T^j X')+b_reset(T^j Y')].
~~~

For theta'>=theta this is nonnegative. The complete change of parameters
at that next configuration is exactly

~~~text
P_(theta',beta')(Omega')-P_(theta,beta)(Omega')
 = beta[(Xi_theta(Omega')-kappa delta B)_+^2
                              -Xi_theta(Omega')_+^2]
   +(beta'-beta)(Xi_(theta')(Omega')_+)^2.                 (PC)
~~~

Both terms are nonpositive if beta'<=beta. The term theta/(1-theta)
inside B and the beta-change term in (PC) are essential parts of the
formula.

For frozen theta, shifting the series gives

~~~text
B_theta(Tx)-B_theta(x)=(1-theta)/theta*[B_theta(x)-a(x)]-1,
delta Xi = delta L+2kappa
  -kappa(1-theta)/theta*[B_theta(X)+B_theta(Y)-a(X)-a(Y)]
  -log(3)*delta[b_3(X)+b_3(Y)].                            (D)
~~~

Thus the full one-step change is
Q'-Q+beta[(Xi_theta+delta Xi)_+^2-Xi_theta_+^2] plus (PC), evaluated
at Omega'. This includes dynamics and all parameter costs.

At a common-odd step, x+1 is multiplied by 3/2 at both endpoints.
Thus delta L=2log(3/2), the b_3 sum increases by 2, and Q is unchanged.
Equation (D) becomes

~~~text
delta Xi=-kappa(1-theta)/theta*[B_theta(X)+B_theta(Y)-a(X)-a(Y)]<=0.
~~~

The frozen potential does not increase. Combining with (PC) proves the
claimed payment for every such step, hence for arbitrary common-odd runs.

## An even step releases the missing budget

Let K=2^J, J>=2, and n=2(3^K-1). Time 1 has

~~~text
(X,Y,d)=(3^K-1,3^(K+1)-1,-1), Q=1,
L=(2K+1)log 3, b_3(X)+b_3(Y)=2K+1.
~~~

Both endpoints are even, so a(X)=a(Y)=0. Hence Xi=-kappa(B_X+B_Y)<0
and P_1=1 for every theta_1 and beta_1.

At time 2 the endpoints are X=(3^K-1)/2 and Y=(3^(K+1)-1)/2, still
with d=-1. Now b_3(X)=b_3(Y)=0, a(X)=0, a(Y)=1 and Q=5. These
valuations follow directly modulo 3 and 8. Moreover

~~~text
v_2(X)=J+1, v_2(Y-1)=J+1.
~~~

For completeness, v_2(3^(2^J)-1)=J+2 follows by induction from
3^(2^(J+1))-1=(3^(2^J)-1)(3^(2^J)+1), whose second factor has valuation
1 for J>=1. The asserted valuations of X and Y-1 then follow.

For each fixed future time j the valuations a(T^j X),a(T^j Y) eventually
equal those of the anchors 0 and 1, whose trajectories have bounded
valuations. Dividing by K makes each such term tend to zero. The height
bound gives a(T^j X)/K and a(T^j Y)/K at most C(1+j), uniformly in J.
Dominated convergence with the summable theta^j(1+j) therefore proves,
for every fixed 0<theta<1,

~~~text
B_theta(X)/K -> 0, B_theta(Y)/K -> 0,
Xi_theta(X,Y)/K -> 2log 3.
~~~

In particular, for any prescribed schedules at times 1 and 2,

~~~text
(P_2-P_1)/K^2 -> beta_2*(2log 3)^2.
~~~

A bounded upper drift forces beta_2=0. This is a one-step obstruction
on actual positive adjacent starts; changing theta_2 with time does not
change its fixed value along this family.

## No nonnegative time-only scalar schedule remains

Use n=1+9*2^K. At each fixed time t the first K parities match the
positive {1,2} anchor pair. The valuations a and the discrepancy are
bounded, and F_(theta_t) is bounded: the matching segment contributes
a bounded geometric sum and its remaining tail is O_t(K theta_t^(K-O(1))).
The two 3-adic valuations are 0 and 1 in some order. Indeed each endpoint
equals its anchor plus 9*3^A*2^(K-t); reducing its value plus 1 modulo
9 proves that assertion. Thus Xi_(theta_t)/K tends to ell=2log 2 and
Q/K^2 tends to zero. The one-step upper drift forces

~~~text
beta_(t+1)<=beta_t for every fixed t>=0.
~~~

Since beta_2=0 and the sequence is nonnegative, beta_3=beta_4=0.
But at n=2(2^K-3), K sufficiently large, direct iteration gives

~~~text
Q_3=13, Q_4=(K-6)^2+(K-4)^2.
~~~

Consequently P_4-P_3=Q_4-Q_3 is unbounded, the final contradiction.
This proves the theorem for every prescribed time-only schedule. General
state-dependent or endpoint-dependent coefficients are outside this proof.
