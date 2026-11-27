---
name: theory/g2_divergence/L4373_actual_column_source_budget/_proof
title: "Proof: A source budget including actual clock events"
desc: "Homogeneous aligned relations obey a uniform coefficient and remaining-deposit source bound, even on unclean banks; small source limits every later nonzero primitive surplus."
tags: []
sources: []
created: 2026-10-27T00:02:51Z
updated: 2026-10-31T21:28:12Z
---

# Proof: A source budget including actual clock events

***

## Actual normalization and the event comparison

Use z_t=x_t+1 and the full prefix identity

```text
2^t z_t=3^O(t) z_0+E_t,   c_t=E_t/3^O(t),
ell_t=floor(log_3((3^O(t)+E_t)/2^t)),
O'_t=O(t)-ell_t,  alpha'_t=3^O'_t/2^t,
u_t=floor((z_0+c_t)alpha'_t).
```

L4358 supplies the actual canonical normalization, which its refutation
as stated leaves standing; the positive deposits
make c_t nondecreasing. The finite-limit hypothesis is explicit and is not
proved here. L4361 identifies its ideal shadow. Write
C=1+c_infinity, xi=z_0+c_infinity, R=xi/C, beta=log_3 C and rho=log_3 2.
For t>=a, put k_t=ceil(t rho-beta), alpha_bar_t=3^k_t/2^t,
w_t=C alpha_bar_t in [1,3) and theta_t=log_3 w_t. The phases rotate by
-rho. Since 0<=c_infinity-c_t<=eta_a and epsilon=eta_a/C<=1/4,
O'_t-k_t is zero or one. An extra clock tick can occur only when

```text
1 <= w_t <= 1/(1-epsilon).
```

Outside this arc the actual source is alpha_bar_t. Actual and ideal
quotients can differ only in the intervals

```text
k/R <= w_t <= k/(R-epsilon),   1<=k<=floor(3R),
```

intersected with [1,3). In theta these and the clock arc form at most
J=1+floor(3R) intervals, each of length at most 2epsilon. Indeed
-log(1-y)<=2y for y<=1/2, log 3>1 and R>=1.

Define the periodic function psi_R(theta)=floor(R 3^{frac(theta)})/
3^{frac(theta)} and phi_t=u_t/alpha'_t. Outside those intervals,
phi_t/C=psi_R(theta_t). Everywhere,

```text
|phi_t/C-psi_R(theta_t)| <= 1+epsilon <= 5/4.          (1)
```

To check the clock events too, write
phi_t=z_0+c_t-f/alpha'_t and the ideal ratio as xi-f_bar/alpha_bar_t,
where both fractional parts lie in [0,1). Both sources are at least 1/C,
and alpha'_t>=alpha_bar_t. After division by C the two fractional-part
terms differ by at most one; the remaining term has size at most epsilon.

## Uniform averaging

At a continued-fraction denominator q, the q rotation points can be
matched to a translated q-grid at circular distance less than 1/q.
Counting grid points within 1/q of both interval endpoints gives interval
count error at most six. This includes closed-endpoint conventions.
The bad-point proportion is at most 2J epsilon+6J/q, uniformly in t.

The periodic psi_R has total variation at most 6R+1. Its continuous
decrease is at most R log 3; there are at most 2R+1 internal unit-bounded
jumps and an endpoint jump of size at most one. Integrating interval
discrepancy against its variation measure yields

```text
|q^(-1) sum_(s<q) psi_R(theta-s rho)-mu_R| <= (36R+6)/q,
mu_R=integral_0^1 psi_R(theta) dtheta >= R/2.
```

The last bound uses floor(y)>=y/2 for y>=1. Combining with (1) proves
the claimed D bound: (5/4)(2J epsilon+6J/q) is at most
3J epsilon+8J/q. No assertion of bounded partial quotients is used.
The remaining-deposit error is explicit, so q can grow without a hidden
eventually-clean onset depending on q.

## Homogeneous relations and complete height

Divide each zero row by 3^M_s/2^s. Exactly,

```text
sum_i gamma_i alpha'_(t_i) phi_(t_i+s)=0.
```

Averaging and the uniform estimate give |mu_R S|<=D W. Finally
alpha'_t<3/(1+c_t)<=3/[C(1-epsilon)], proving both source inequalities.
There is no constant column; an inhomogeneous term has its own average.

For minimal alignment M_s=max_i(O'_(t_i+s)-O'_(t_i)), monotonicity
of c_t and the ceiling formula for O'_t imply 3^M_s/2^s<=3.
Thus the source s at a later image has |s|<=3|S|. Write its full pair,
cleared to the latest time T, as

```text
(A,B)=2^T(s,N-z_0 s),   N in Z, N!=0.
```

Let gcd(A,B)=2^e h, h odd, and
kappa=|N|/(2^v_2(N) h), a positive odd integer. After dividing the full
gcd, the exact identity used in L4365 is

```text
2^sigma=|N| / ((|s|+|N-z_0 s|) kappa).
```

The denominator without kappa is at least |N|-z_0|s|. Since |N|>=1,
the stated upper bound follows when 3z_0|S|<1. Along
H(epsilon+1/q)->0, every later nonzero surplus has limsup at most zero.
All sources and evaluations belong to the same fixed seed.

## Scope and controls

The estimate includes boundary-event columns and arbitrary spans. It does
not forbid linear-cost source amplification, coefficients comparable to
1/epsilon, or inhomogeneous relations. It does not discard the exact
original branch/residue decoder. Quinary controls satisfy related pointwise
comparisons but use another rotation; the ternary denominator list is not
transferred. Signed positive cycles lack the positive-deposit limit
hypotheses and retain their persistent zero-source-direction control.
The executable checks use finite upper deposits and make no assertion that
those are infinite Collatz limits.
