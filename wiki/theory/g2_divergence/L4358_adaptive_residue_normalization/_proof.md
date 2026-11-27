---
name: theory/g2_divergence/L4358_adaptive_residue_normalization/_proof
title: "Proof: Adaptive residue normalization with flat source weights"
desc: "Archimedean ternary residue levels give bounded integer values, full source weights below four, sublinear profile spread and cofinal same-seed selectors under divergence."
tags: []
sources: []
created: 2026-10-26T16:20:00Z
updated: 2026-10-26T16:20:00Z
---

# Proof: Adaptive residue normalization with flat source weights

***

## Available integer normalization and the complete weight

The positive tape weight satisfies w_0=1 and
`2w_(t+1)=3^epsilon_t w_t+1-epsilon_t`, hence w_t>=1. Also

```text
w_t/P_t=2^(-t)+sum_(j<t,epsilon_j=0)2^(j-t)3^(-O(j))<=1.
```

Thus `0<=a_t<=O(t)`. Both coefficients in

```text
2^t u_t=(P_t/M_t)z_0+(E_t-2^t r_t)/M_t
```

are integers and the actual integer seed gives `r_t=z_t mod M_t`.
Since `z_t/w_t=(z_0+c_t)/(1+c_t)` lies in [1,z_0] and
`1<=w_t/M_t<3`, the quotient u_t=floor(z_t/M_t) lies in [1,3z_0).
The full coefficient weight satisfies
`omega_t<=w_t/M_t+r_t/M_t<4`. Every initial prefix deposit remains
in this estimate. At starts t_i<=T, clearing by 2^T gives
`2^T N_0=A z_0+B` and `|A|+|B|<=2^T W` as stated.

On an odd branch a_(t+1)-a_t is zero or one; on an even branch it is
zero or minus one. Thus e_t=epsilon_t+a_t-a_(t+1) belongs to {0,1}.
Substitution gives

```text
d_t=(3^epsilon_t r_t+1-epsilon_t-2r_(t+1))/M_(t+1),
2u_(t+1)=3^e_t u_t+d_t.
```

The numerator is divisible by M_(t+1), using its canonical residue
and `a_(t+1)<=a_t+epsilon_t`. Its positive part divided by M_(t+1)
is at most 3^e_t, whereas `2r_(t+1)/M_(t+1)<2`. Integrality gives
`-1<=d_t<=3`. Reduction modulo two gives the output parity. The
digits are residue-dependent; they need not equal 1-e_t.

## Uniform sublinear alignment

Taking logarithms of `w_t=3^O(t)(1+c_t)/2^t` gives
`O'_t=ceil(rho*t-Q_t)`. Directly,

```text
Q_(t+1)-Q_t=log_3(1+(1-epsilon_t)/w_t)>=0.
```

An unbounded deterministic positive integer orbit tends to infinity:
infinitely many visits to a finite set repeat a state and force a
bounded periodic tail. Under divergence `z_t<=z_0 w_t` therefore
implies w_t tends to infinity, so these Q increments tend to zero.
For any eta>0, separate the finite prefix before all increments are
at most eta. Every length-T interval has Q increment at most C+eta*T.
This proves D(T)=o(T).

For starts a<=b in [0,T], the difference of their length-s counts is

```text
-(Q_(b+s)-Q_(a+s))+(Q_b-Q_a) + rounding error.
```

The two Q differences belong to [0,D(T)], and the four ceiling
errors have combined absolute value less than two. The count spread
is at most D(T)+2, uniformly in s. Since Q is nondecreasing, each
individual length-s count is less than rho*s+1, as is Omega_s.
At consecutive starts T=ceil(alpha*m), alpha fixed, the aligned row
entries have magnitude at most `3^(D(T)+3)=exp(o(m))` (the constant
column has magnitude one). This is a row bound, not a selected-vector
bound. It concerns transformed profiles and does not contradict
[[theory/g2_divergence/L4353_formal_h2_linear_alignment_lag/_index|L4353's raw-profile obstruction]].

## Aperiodicity of the adaptive output

Write `R_t=z_t/w_t=1+(z_0-1)/(1+c_t)`. This decreases to some
R in [1,z_0]. With theta_t the fractional part of log_3 w_t,

```text
theta_(t+1)=theta_t-rho+b_t mod 1,
b_t=Q_(t+1)-Q_t -> 0,
u_t=floor(R_t*3^theta_t).
```

Every arithmetic progression of theta_t visits each nonempty open arc
infinitely often. To see this for progression step L, its successive
increments are `-L*rho+o(1)` modulo one. This is an irrational
rotation with vanishing error. For a chosen arc, finitely many
successive iterates of the unperturbed irrational rotation form a
sufficiently fine net on the circle, uniformly over the initial
phase. Such finite nets follow from density of irrational rotations,
or directly by pigeonhole approximation to a nonzero arbitrarily
small rotation step. On every sufficiently late block of that fixed
finite length, the accumulated perturbation is smaller than the arc
margin. That block must hit the arc, proving the assertion.

The open interval (R,3R) has length at least two. There are two
nonempty open arcs of theta on which floor(R*3^theta) has opposite
parities, chosen away from integer boundaries. Convergence of R_t
keeps those parities unchanged on smaller closed subarcs at all late
times. Both are visited infinitely often on every progression.
Consequently u_t mod 2 is not eventually periodic.

Modulo two the aligned defect rows are `(u_s,...,u_(n+s),1)`.
The leading-Hankel and integral odd-minor argument of
[[theory/g2_divergence/L4350_arbitrary_profile_integral_alignment/_index|L4350 supplies cofinal odd-next integral selectors]]
for consecutive starts with n>=m+1. The same transport gives
`v_2(N_0)=m`, hence nonzero evaluation at the original fixed seed.
Removing the entire gcd `g=2^e h` gives primitive surplus at least
`m-log_2 W+log_2 h`. Existence of such selectors gives no bound for W.

## Scope

The ordinary integer seed is used in residue agreement, the floor
formula, and the final size consumer. Divergence is used in vanishing
rotation errors and sublinear spread. H2 has not been used; an L528
application must still exploit its original pd geometry. Formal tapes
and refreshed finite lifts do not supply the same-seed hypotheses.
The [[theory/g2_divergence/L4359_flat_weight_selected_height_obstruction/_index|constant-multiplier control L4359]]
satisfies even stronger normalized geometry and has exponentially
expensive selected coefficients.
