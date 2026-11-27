---
name: theory/g2_divergence/L4361_finite_deposit_shadow_alignment/_proof
title: "Proof: Finite-deposit shadow and uniform late alignment"
desc: "Finite total affine deposit gives a rotation shadow outside a density-zero event set and count spread at most two on every sufficiently late bank, without a return-gap bound."
tags: []
sources: []
created: 2026-10-26T19:00:00Z
updated: 2026-10-31T21:28:12Z
---

# Proof: Finite-deposit shadow and uniform late alignment

***

## Canonical notation and finite deposits

Use L4358's identities, which its refutation as stated leaves standing:
`O'_t=ceil(t rho-Q_t)`, `1<=u_t<3z_0`, and
`2u_(t+1)=3^e_t u_t+d_t`, with e_t in {0,1} and d_t in [-1,3].
The deposit increment at an even-x step is `c_(t+1)-c_t=2^t/3^O(t)`;
it is zero otherwise. Thus

```text
f_t=sum_(j>=t,epsilon_j=0) 2^(j-t)3^(O(t)-O(j)),
2f_(t+1)=3^epsilon_t f_t-(1-epsilon_t),
z_t/3^a_t=xi*3^O'_t/2^t-f_t/3^a_t.
```

Since `3^O(t)/(2^t 3^a_t)<3/(1+c_t)`,
`f_t/3^a_t<3(c_infinity-c_t)/(1+c_t) -> 0`.
The defining ceiling gives `R<=ybar_t<3R`.

A sufficient input for finite c_infinity is convergence of
`sum_t 1/z_t`. Indeed C_t=z_0+c_t satisfies
`C_(t+1)/C_t=1+(1-epsilon_t)/z_t`; the logarithm of this product
is bounded by the reciprocal sum. This is a conditional elementary
implication. The proposition itself assumes finite deposits.

## Exact event endpoints and their density

Put b=t rho-beta and delta_t=beta-Q_t. The clock difference is
`ceil(b+delta_t)-ceil(b)`. It is positive exactly when the half-open
interval `[b,b+delta_t)` contains an integer. Once delta_t<1 the
difference is zero or one. In particular b=0 and delta_t>0 is an
event, whereas b=0.8 and delta_t=0.2 is not.

Off clock events, `u_t=floor(ybar_t-f_t/3^a_t)`. Once f_t<3^a_t,
a value event is exactly `{ybar_t}<f_t/3^a_t`; it has the form

```text
z_t=3^a_t ubar_t-j,  j an integer, 1<=j<=f_t.
```

For each fixed eta>0, all sufficiently late events lie in finitely
many phase arcs of total length O_(z_0)(eta), near a clock wrap or
an integer boundary of ybar. The phases `{t rho-beta}` are uniformly
distributed: for every nonzero integer k their exponential average
is a geometric sum tending to zero; approximation by trigonometric
polynomials then gives the arc frequencies. The upper event density
is O_(z_0)(eta). Letting eta decrease proves density zero. The
transport triples agree whenever both endpoints avoid the event set.
Density zero does not prove finitely many events.

## All late starts, all lengths

Write the ceiling error at t as eta_t in [0,1). For t>=K,

```text
O'_(t+s)-O'_t=s rho-(Q_(t+s)-Q_t)+eta_(t+s)-eta_t,
0<=Q_(t+s)-Q_t<=beta-Q_K=delta.
```

This gives the two strict inequalities in the statement. The interval
has width delta+2<3, so its integer points have spread at most two.
No bound on t, s or the gaps between starts is used. In maximum-clock
alignment the factors are therefore 1,3 or 9. The defect coefficient
at a cut is its next alignment factor times d_t, hence at most 27
in absolute value. The constant column is `2-3^DeltaOmega`, of
absolute value one.

This improves row geometry only. It gives no bound on a vector in
the required integral class and does not transfer pd to shifted ends.
