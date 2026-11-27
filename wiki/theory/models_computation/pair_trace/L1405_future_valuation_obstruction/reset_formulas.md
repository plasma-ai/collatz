---
name: theory/models_computation/pair_trace/L1405_future_valuation_obstruction/reset_formulas
desc: "Fixed-discount ternary limits, the complete parameter interface, and the empty initial square on a common-odd run."
tags: []
sources: []
created: 2026-10-24T20:45:00Z
updated: 2026-10-24T20:45:00Z
---

# theory/models_computation/pair_trace/L1405_future_valuation_obstruction/reset_formulas

***

These are author-recorded auxiliary arguments for
[[theory/models_computation/pair_trace/L1405_future_valuation_obstruction/_index|the
constant-parameter obstruction]]. Put Xi=L-kappa S_B-lambda S_C.

## Limits with every parameter fixed

Fix theta,eta in (0,1) and an integer ell>=0. Let K=2^J tend to infinity,
U=3^K-1, W=3^(K+1)-1, and
X_ell=2^ell3^(K-ell)-1, Y_ell=3X_ell+2. These last configurations with
d=-1 arise at time 1 from the positive adjacent start 2X_ell.

The first ell+1 ternary valuations at X_ell and Y_ell are respectively
K-ell+j and K-ell+j+1. After the even reset at U,W, the fixed-time
valuations divided by K tend to zero. Indeed v_2(U)=J+2 and
v_2(W/2-1)=J+1, so the post-reset parity words tend to those at 0 and 1.
For fixed j on the first side,

~~~text
T^j(U/2)=3^K/2^(j+1)-2^(-j-1),
b(T^j(U/2))=v_3(2^(j+1)-1)
~~~

for all sufficiently large J. On the other side write

~~~text
T^j(W/2)=3^(K+1+e_j)/2^(j+1)+c_j,
c_0=-1/2, c_(j+1)=(3c_j+1)/2 or c_j/2
~~~

according to the fixed word 1,0,1,0,... . Every c_j>-1, so c_j+1 is
a nonzero dyadic rational with finite 3-adic valuation. The large 3-power
term eventually does not change that valuation. The fixed-time a-values
also stabilize by the binary congruences. The height bound supplies a
geometrically summable majorant C(1+j) after division by K. Dominated
convergence for the elementary series therefore gives

~~~text
C_eta(X_ell)/K, C_eta(Y_ell)/K -> 1-eta^(ell+1),
B_theta(X_ell)/K, B_theta(Y_ell)/K -> 0,
Xi(X_ell,Y_ell)/K -> 2lambda eta^(ell+1),
C_eta(U/2)/K, C_eta(W/2)/K -> 0,
B_theta(U/2)/K, B_theta(W/2)/K -> 0,
Xi(U/2,W/2)/K -> 2lambda.
~~~

The endpoint eta=0 in the constant-coefficient proof is obtained directly
from b; the endpoint theta=0 uses a. These are fixed-parameter limits,
not estimates uniform as a discount tends to one or ell grows with K.

Keep each configuration's discounts fixed as K grows, and let its
nonnegative coefficient beta have a finite limit. Bounded drift then
requires beta_post<=beta_pre eta_pre^2 at the reset, and on an incoming
step with ell>=1 it requires

~~~text
beta_next eta_next^(2ell)
 <= beta_current eta_current^(2ell+2).
~~~

These inequalities only require a nonincreasing leading budget. They do
not force equality: with fixed eta, beta_ell=eta^(-3ell) and
beta_post=eta^3 satisfy all of them strictly. This is a counterexample
to the equality inference, not a globally paid coefficient law.

## The whole common-odd segment can begin with no square

At time 1 from n=2^(K+1)-2 the endpoints are 2^K-1 and 3*2^K-1,
with Q=1. For fixed discounts in (0,1), exact finite sums and geometric
tails give

~~~text
B_theta(X)=B_theta(Y)=K+O(K theta^K),
C_eta(X)->eta/(1-eta), C_eta(Y)->1+eta/(1-eta),
Xi -> -2lambda eta/(1-eta)<0.
~~~

For all sufficiently large K, the positive-part square is exactly zero,
whatever finite nonnegative beta is chosen. After K common-odd steps and
the subsequent even step, Xi/K tends to 2lambda and Q=5. A uniform
drift C would therefore force beta_post=O(1/K). A coefficient bounded
below there fails; a coefficient that vanishes there is not excluded.
Adaptive discounts require a new uniform tail analysis.

## Full parameter payment

For fixed positive discounts, shifting the series gives

~~~text
Delta B=(1-theta)/theta*(B-a)-1,
Delta C=(1-eta)/eta*(C-b),
Delta Xi=Delta L+2kappa
 -kappa*(1-theta)/theta*(S_B-S_a)
 -lambda*(1-eta)/eta*(S_C-S_b).
~~~

At the next configuration, put e=kappa Delta_parameter S_B
+lambda Delta_parameter S_C and x=Xi for the old parameters. Changing
beta to beta' and both discounts contributes exactly

~~~text
beta[(x-e)_+^2-x_+^2]+(beta'-beta)(x-e)_+^2.
~~~

This is in addition to the dynamical drift with parameters frozen. B is
monotone in theta, as proved by the tail domination in L1404; no analogous
monotonicity for C is supplied. The fixed limits above do not pay the
full interface for an adaptive law.

For finite exact evaluation, with A=bit_length(x+1), the omitted part
of (1-eta)sum eta^j b(T^j x) after M terms lies between zero and
eta^M[A+M+eta/(1-eta)]. The same bound with theta holds for the a-series;
add theta/(1-theta) to obtain B. This certificate controls fixed discounted
tails, not an undiscounted future maximum.
