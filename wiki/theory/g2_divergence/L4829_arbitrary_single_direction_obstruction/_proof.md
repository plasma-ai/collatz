---
name: theory/g2_divergence/L4829_arbitrary_single_direction_obstruction/_proof
title: "Proof of L4829"
desc: "Author proof of L4829: A packet-count argument excludes arbitrary weights and degrees along one nonzero spatial phase direction, while leaving joint phase algebras open."
tags: []
sources: []
created: 2026-10-27T21:30:00Z
updated: 2026-10-27T21:30:00Z
---

# Proof of L4829

All torus integrals use normalized Haar measure. Write y_t=x_(t+1), beta_t=(t+1,y_t), and v=(h,delta).

## Occupied packets

Suppose h is nonzero and put b_t=h y_t-delta(t+1). Equal ordered pairs (b_t,b_(t+1))=(b_u,b_(u+1)) imply

    h(T(y_t)-y_t)-delta=h(T(y_u)-y_u)-delta.

For each of the three maps, I(y)=T(y)-y is injective on positive integers: its even branch is -y/2<0, its odd branch is nonnegative and strictly increasing. Thus y_t=y_u. Equality of b_t and b_u, with delta nonzero, gives t=u. The N-1 adjacent ordered pairs are distinct. The label b is constant on each coset of Z v, so at most K labels occur and N-1<=K^2. If h=0, different time coordinates lie in different cosets, giving K=N.

This uses exact successors of a single positive integer history. The affine non-orbit y_t=100+t has just one packet for v=(1,1), contradicting the conclusion; its first required successor is 50, not 101.

## Logarithmic size of the packet density

Choose a representative beta_C in each occupied coset. By L4826,

    ||Q_N q||_2^2=integral_T Y(z)|q(z)|^2,
    Y(z)=sum_C |P_C(z)|^2,
    P_C=sum_(beta_t in C) chi_(beta_t-beta_C).

Each P_C is a nonzero integer Laurent polynomial. Removing a monomial and factoring it as a product of linear factors shows integral log|P_C|>=0: a nonzero integer leading coefficient has modulus at least one, and the circle average of log|z-alpha| is log max(1,|alpha|). The latter identity follows by integrating the convergent logarithmic power series for |alpha| unequal to one and then taking the integrable limit at the unit circle. Zeros do not invalidate the integral.

Arithmetic-geometric mean now gives

    integral log Y>=log K,             Y<=N^2.

The upper bound uses that the packet sizes sum to N. Let A=(N-1)^(1/4), and let p be the measure of {Y>=A}. Splitting the logarithmic integral at A yields

    log K <= p log(N^2)+(1-p)log A,
    p >= (log K-log A)/(2log N-log A)
      >= log(N-1)/(8log N) >= 1/16.

The last inequality holds for N>=3 because (N-1)^2>=N.

## All weights and degrees

With lambda=4^(-r), completing the square in the full measurable one-phase space gives the infimum

    integral lambda Y/(1+lambda Y).

If 4^r<=A, its integrand is at least 1/2 on {Y>=A}, so the cost is at least 1/32. Restricting the space cannot lower this infimum. Summing over r=0 through floor((1/4)log_4(N-1)) proves the claim even when a different direction is chosen in every row.

For v=(h,0), distinct spatial states make all packets singletons. Then Y=N and the optimum is N/(N+4^r). Repeated-state histories need not have singleton packets; their time-only periodic cancellations are preserved.

## Scope

No rank-two conclusion follows: a rank-two lattice can have only one occupied coset. The integer coefficients and exact forcing in the packet count do not give a ternary-only gain. The retained exact evidence checks the stated labels and ordered pairs, not an infinite continuation inferred from a finite sample.
