---
name: research/spine_potential/adjacent_pair_trace/arithmetic_correction/endpoint_payments
desc: "Concrete arithmetic payment attempts, fixed-forecast and prefix-coefficient obstructions, and the remaining larger-endpoint boundary estimate."
tags: []
sources: []
created: 2026-10-24T19:10:00Z
updated: 2026-10-24T21:07:24Z
---

# research/spine_potential/adjacent_pair_trace/arithmetic_correction/endpoint_payments

***

The whole-conjecture sketch is the
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/_index|fixed-annulus signed-reset argument]].
Its missing estimate remains unknown and equivalent to convergence. The
attempts here seek a concrete pointwise supplier; none supplies that estimate.
All deductions and failures below have author standing only.

## The supplier and its arithmetic obligations

For one positive adjacent start (n,n+1), put X=T^t(n), Y=T^t(n+1),
d=A_t(n)-A_t(n+1), a(x)=v_2(x+1), r=a(X)-a(Y),
Q=(d+r)^2+r^2 and L=log((X+1)(Y+1)). A finite potential V_t on the
full configuration would suffice if there were constants c>0, C_0,C_1>=0
such that, for every positive integer n and every t>=0,

~~~text
V_t>=c d_t^2-C_0, V_(t+1)-V_t<=C_1.                       (S)
~~~

The constants are uniform; the finite initial value may depend on n.
Summing (S) gives d_H(n)^2=O_n(H). For the fixed least-bad pair in the
whole sketch, d_H has linear magnitude, a contradiction. Equivalently,
averaging over the same original finite annulus gives O_N(H) energy.
This implication is held; existence of a supplier is not.

## Stationary reservoirs and the cost they fail to supply

Step-discounted valuation sums see every delayed preimage of the pole -1.
Discounting by successive odd runs instead preserves a future pole during
each common-odd segment. Taking the logarithm after exponentiating the
valuation preserves its leading amplitude even at arbitrarily large fixed
delay. These are distinct concrete attempts to avoid the lost budget.

[[theory/models_computation/pair_trace/L1402_repeated_return_budget/_index|L1402]]
excludes all their stated signed quadratic families by a common test.
The mixed negative-cycle shadow at 2^K-18 needs a positive quadratic
height budget, while a repeated expanding rational adjacent return increases
that same height budget quadratically in only O(K) steps. All the other
reservoir coordinates remain bounded at those endpoints. The shared leading
coefficient cannot meet both requirements.

This is a scoped failure, not a prohibition on arithmetic corrections.
A leading coefficient depending on unscaled endpoint data may distinguish
the cycles and escapes the common-coefficient hypothesis. Its unsupplied
obligation is to pay all transitions between those neighborhoods.

A nonlinear candidate illustrates why checking only isolated limiting
gradients is insufficient. For theta=1/8 set

~~~text
S(x)=sum theta^j 2^(a(T^j x)), U(x)=log S(x), B=U(X)+U(Y),
Q_U=(d+U(X)-U(Y))^2+(U(X)-U(Y))^2,
V=Q_U+(L-B)^2(1+(21/20)B/L)^2.                            (NP)
~~~

This is finite and coercive. At n=2^(K+1)-2 with K even, time 1 has
(X,Y,d)=(2^K-1,3*2^K-1,-1). The initial odd-run geometric sum gives
U(X)=U(Y)=K log 2-log(1-theta/2)+o(1), while
L=2K log 2+log 3. Hence V_1=O(1). After i=K/2 common-odd steps,

~~~text
X=3^i 2^(K-i)-1, Y=3^(i+1)2^(K-i)-1,
U(X)=U(Y)=(K/2)log 2-log(1-theta/2)+o(1),
L=K log 6+log 3,
V=K^2(log 3)^2[1+(21/20)log 2/log 6]^2+O(K).
~~~

For the U estimates, the tail after the remaining odd run, divided by
2^(K/2), is O((3sqrt(theta/2))^K)=O((3/4)^K); the stated initial
geometric sum therefore dominates. The quadratic increase over K/2
steps disproves (S). The whole moving profile must be paid, not only
its first tangent. The proof of L1402 independently covers (NP), whose
bounded-reservoir leading coefficient is 1.

## Finite foresight

Let h_t=bit_length(min(X,Y)) and tau_t=t+h_t. The elementary inequalities
min(X,Y)/2<=min(TX,TY)<=2min(X,Y) imply
tau_(t+1)-tau_t is 0, 1 or 2. The clock is nondecreasing and unbounded,
but it need not visit every time: n=6 gives 3,3,5. It obeys precisely

~~~text
d_(tau_H)^2-d_(tau_0)^2
 =sum_(s=tau_0)^(tau_H-1) [2d_s z_s+z_s^2],
z_s=(T^s(n) mod 2)-(T^s(n+1) mod 2).
~~~

The intervals [tau_t,tau_(t+1)) partition the displayed range; a jump
of two includes both terms. The cutoffs depend on the start, so averaging
does not identify this expression with the common-horizon annular covariance.
The identity itself supplies no bound or general obstruction to foresight.

The coercive two-square form d_(tau_t)^2+(d_(tau_t)-d_t)^2 already fails
on n=2^K-18: h_0=K, h_1=K-1, d_0=0, d_1=-1, giving an increase
2d_K+1=2K/33+O(1). The stronger repair

~~~text
V_t=max_(0<=j<=h_t)[d_(t+j)^2-psi(j)]
~~~

is finite and at least d_t^2. However,
[[theory/models_computation/pair_trace/L1403_convex_window_obstruction/_index|L1403]]
excludes every fixed finite nonnegative convex psi with psi(0)=0.
Bounded increments cannot pay new terminal records; unbounded increments
make shifting an existing maximizing point too costly. These are explicit
positive-integer failures, not a blanket assertion about all future information.

The infinite value sup_(j>=0)[d_(t+j)^2-lambda j], lambda>0, would be
coercive and have drift at most lambda whenever finite. Its finiteness
on all positive adjacent starts is equivalent to convergence: convergence
gives bounded discrepancy, while finiteness would exclude the least-bad
pair. Thus it is not a supplied replacement. Identifying a finite adaptive
maximum with that infinite envelope needs an arithmetic certificate for
the omitted tail. A direct larger-constant drift estimate instead needs
its own payment for newly exposed records; equality with the infinite
envelope is not necessary for every such attempt.

## A paid common-odd segment and an unpaid 3-adic reset

The joint correction in
[[theory/models_computation/pair_trace/L1404_joint_valuation_reset/_index|L1404]]
uses b_3(x)=v_3(x+1), kappa=log 2 and

~~~text
B_theta(x)=(1-theta)sum theta^j a(T^j x)+theta/(1-theta),
Xi_theta=L-kappa(B_theta(X)+B_theta(Y))-log(3)(b_3(X)+b_3(Y)),
P_(theta,beta)=Q+beta*(Xi_theta_+)^2.
~~~

B is monotone in theta. The full parameter-change formula, including
changes of beta at the next configuration, is given in its proof. With
nondecreasing theta and nonincreasing beta this term is nonpositive.
The increment of b_3 on odd steps then pays every common-odd segment
exactly. The specified expanding-return test also passes, including
the parameter cost.

At n=2(3^(2^J)-1), however, time 1 has P=1 for every parameter choice.
The next even step erases both large b_3 values and leaves
P_2/K^2 -> beta_2(2log 3)^2, where K=2^J. The positive-anchor family
1+9*2^K forces any prescribed time-only scalar beta_t to be nonincreasing.
Combining the reset with an ordinary Q jump excludes all such schedules.
Late 2-adic resets also receive vanishing quadratic payment when theta_t
approaches 1. A favorable parameter sign has not bounded the whole drift.

## Future prediction and remaining distinctions

Replace instantaneous b_3 by

~~~text
C_eta(x)=(1-eta)sum_(j>=0) eta^j v_3(T^j x+1), 0<eta<1,
Xi_(theta,eta)=L-kappa(B_theta(X)+B_theta(Y))
                 -log(3)(C_eta(X)+C_eta(Y)).
~~~

Its finiteness follows from the height bound. For fixed discounts,
[[theory/models_computation/pair_trace/L1405_future_valuation_obstruction/reset_formulas|the
reset formulas prove]] C_eta/K tends to 1-eta before the reset and to
zero after it on n=2(3^(2^J)-1). Thus a fixed positive beta fails, and
a varying coefficient needs beta_next<=eta^2 beta_current there. The whole
common-odd family begins with an exactly zero positive-part square, so
increasing its coefficient cannot supply initial credit. The complete
parameter-change formula and all its signs must still be paid.

More generally,
[[theory/models_computation/pair_trace/L1405_future_valuation_obstruction/_index|L1405
excludes every constant signed binary/ternary linear correction inside
the height square]]. Adaptive parameters and full endpoint functions are
not excluded. Under its precise remainder conditions,
[[theory/models_computation/pair_trace/L1406_prefix_coefficient_obstruction/_index|L1406
excludes a coefficient reading a fixed fraction of parity bits]] and the
stated continuous fixed-discount reservoir coefficients. Complete parity
data determines the integer, so this supplies no universal information
barrier for arbitrary endpoint laws.

The [[research/spine_potential/adjacent_pair_trace/arithmetic_correction/future_boundary_payments|compensated-energy
attempt]] pays both common-odd and terminal-cycle phases exactly.
[[theory/models_computation/pair_trace/L1407_minimum_clock_obstruction/_index|L1407
refutes its finite minimum-endpoint window for every fixed nonnegative
height coefficient]]. The direct larger-endpoint repair is
[[theory/models_computation/pair_trace/L1408_maximum_clock_payment/_index|L1408's
open bounded-drift claim]], with an exact failure of its unit strengthening.
Original-annulus signed comparison remains possible in principle and must
retain its fixed original weights rather than import random high bits.

The genuine positive-integer step in the whole argument remains the
least-bad-pair construction. None of the reservoir identities alone
distinguishes all cyclic controls: 3x-1 at N=4 has asymptotic energy
coefficient 1/9, and 5x+1 at N=8 has liminf at least 1/9800. Even the
joint 2-adic/3-adic common-odd algebra holds for 3x+5 with two positive
cycles of different frequencies. A successful arithmetic supplier must
identify an additional hypothesis specific to the positive 3x+1 map.
