---
name: theory/g2_divergence/L4802_fixed_source_cube_coboundary_failure/_proof
title: "A complete integer source has no integrable pure cube-corrector \u2014 proof"
desc: "The time-averaged transfer debt of the fixed source 16 has zero mean and a nonzero cube-fixed-point obstruction, forcing a nonzero innovation in its additive repair."
tags: []
sources: []
created: 2026-10-27T09:03:00Z
updated: 2026-10-27T09:03:00Z
---

# A complete integer source has no integrable pure cube-corrector — proof

This proves [[theory/g2_divergence/L4802_fixed_source_cube_coboundary_failure/_index|L4802]]. All circle measures are normalized.

## The fixed source and the certified sign

The complete orbit is 16,8,4,2,1,2,... . Its source and cut at
time four are full shallow pd times. The polynomial H is LF,
and sH=F+s^4u-u^16 retains both endpoint monomials. Since
F(s,u)=H(s,u^2), the spatial mean of b is zero for every s.

At u=-1 the two time polynomials are

$$
F(s,-1)=1+s+s^2+s^3,\qquad
H(s,-1)=1+s+s^2-s^3.
\tag{1}
$$

The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/evidence/_index|retained interval check]]
integrates their logarithmic-weight difference and proves it
exceeds 2/5. The numerical reduction and error bound are as follows.
For P(theta)=sum_(t<N)c_t exp(it theta), |c_t|=1, put
A=sum t and B=sum t^2. The gradient of log(1+|z|^2) has norm
at most one and its Hessian has operator norm at most two. Hence

$$
\left|\frac{d^2}{d\theta^2}\log(1+|P(\theta)|^2)\right|
\leq 2A^2+B.
\tag{2}
$$

The normalized midpoint rule with S nodes has error at most
pi^2(2A^2+B)/(6S^2). Apply it twice, with N=4, A=6, B=14,
S=512, using outward interval arithmetic at 35 decimal digits.
The recomputed difference is enclosed between 409/1000 and
413/1000, with the stronger lower endpoint exceeding 2/5.
No cached floating value is an input or a certificate.

The finite-polynomial positive weights extend without zeros to
a common small complex strip in their angular variables: this
follows by compactness and their lower bound one on the real
two-torus. Their real logarithms therefore have analytic periodic
extensions on a smaller strip. Integration in s shows f is real
analytic, so its Fourier coefficients decay exponentially.

## No measurable integrable corrector

Suppose f=C-U C with C in L1. If 3 does not divide r, Fourier
coefficients satisfy

$$
\widehat C(3^j r)=\sum_{i=0}^j\widehat f(3^i r).
\tag{3}
$$

Fourier coefficients of an L1 function tend to zero, as follows
by approximation by trigonometric polynomials. Taking j to infinity
in (3) and using exponential decay gives, for every nonzero k,

$$
\widehat C(k)=-\sum_{i\geq1}\widehat f(3^i k).
\tag{4}
$$

Thus Chat also decays exponentially. By absolute convergence and
uniqueness of Fourier coefficients, C agrees almost everywhere
with a continuous function. The coboundary equation then holds
everywhere, so the fixed point u=-1 gives f(-1)=0, contradicting
(1)-(2). This argument does not assume a measurable equation
already holds at the exceptional single point.

If a joint integrable corrector C(s,u) existed for b, integrating
s would give the forbidden scalar one by Fubini. Hence allowing
time dependence in a pure integrable potential does not repair it.

## The full additive repair

The inverse-branch average P is the adjoint of the isometry U on
L2(T), and P U=I. It is not the inverse permutation of cube
indices on a finite dyadic grid. On a mean-zero analytic f,
P^j retains only Fourier indices divisible by 3^j and divides
them by 3^j. Exponential decay makes sum_(j>=1)P^j f uniformly
convergent. Set A to this sum and D=f+A-U A. Then
P D=P f+P A-A=0 and

$$
\sum_{j<k}U^j f=\sum_{j<k}U^j D+U^k A-A.
\tag{5}
$$

If D were zero, f would have a bounded coboundary, already
excluded. For j>i, the inner product of U^i D and U^j D is
zero by P D=0. This proves the stated norm identity and the lower
bound sqrt(k)||D||_2-2||A||_2 for the norm of the left side
of (5). The innovation cannot be discarded as a bounded remainder.

This is an obstruction to the specified additive ansatz on all
H2 sources, including one complete integer source. It does not
refute a divergence-only assumption, an explicitly retained
residual, or a nonlinear mixed estimate. The inverse-branch
construction also exists for five and supplies no ternary gain.
