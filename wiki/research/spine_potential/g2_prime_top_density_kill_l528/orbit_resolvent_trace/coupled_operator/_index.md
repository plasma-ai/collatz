---
name: research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/coupled_operator
title: Coupled operators and the missing localized coercivity
desc: A bounded transfer and all full depth projectors act on one coupled radial-dyadic space; integer errors are separated, but the required coercive estimate on an actual H2 resolvent remains open.
tags: []
sources: []
created: 2026-10-26T15:30:00Z
updated: 2026-10-26T15:48:04Z
---

# Coupled operators and the missing localized coercivity

[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/coupled_operator/evidence/_index|evidence/]]: Exact finite pair, source, support and grid controls, together with numerical contour and radial first tests for the coupled resolvent argument.

[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/coupled_operator/integrality_tests|integrality_tests]]: A split-source Bernoulli model has precise limits; an integer-periodic contour identity and polynomial endpoint counterexamples isolate the missing localized estimate.

[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/coupled_operator/scalar_and_support_tests|scalar_and_support_tests]]: Integer support has a spatial dilation gap without endpoint control; scalar blending defeats an unweighted radial error norm but is controlled by the logarithmic radial weight.

***

This is an author-recorded, incomplete tool for the
[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/localized_transfer|whole
fixed-source L528 sketch]]. It retains one polynomial on all dyadic
boundary points and radial rays. Its operator construction is proved;
the time-localized estimate needed for L528 is open.

## The domain repair

A norm measuring dyadic boundary values and only the positive radial
ray does not support bounded shortcut transfer. For
p_m(u)=u^(2m)-u^(2m+1), every summably weighted dyadic boundary norm
is uniformly bounded, and its positive-ray weighted cost is
O(log^2(m)/m^2). But Lp_m=u^m-u^(3m+2), whose positive-ray cost
has size log^2(m). The two close input exponents lie on opposite
branches and separate under transfer.

At the parity angle the corrected input is instead

$$
p_m(-e^{-z})-p_m(-1)e^{-z}
   =e^{-2mz}+e^{-(2m+1)z}-2e^{-z},
$$

whose weighted squared integral has size log^3(m). Retaining that
ray pays the failed test. The transfer demands successively finer
dyadic angles, which motivates retaining every one of them.

For w(z)=(1+|log z|)^2, use the space in
[[theory/g2_divergence/L4402_coupled_resolvent_space/_index|L4402, which proves
bounded transfer, full projector bounds, and integer separation]]:

$$
\begin{aligned}
E_q(p)&=2^{-q}\sum_{\zeta^{2^q}=1}|p(\zeta)|^2,\\
R_q(p)&=2^{-q}\sum_{\zeta^{2^q}=1}
  \int_0^\infty w(z)|p(\zeta e^{-z})-p(\zeta)e^{-z}|^2\frac{dz}{z},\\
\|p\|_X^2&=\sum_{q\geq0}\frac{E_q(p)+R_q(p)}{(q+1)(q+2)}.
\end{aligned}                                                \tag{1}
$$

The original monomial has cost 1+I_2(n,1)=O((1+log(n+1))^3).
Every Pi_q selecting exponents -1 modulo 2^q has norm at most q+1.
The transfer L_a for odd a>=3 and sign +1 is bounded. Consequently
the actual orbit series F_n converges in X for |s|<1, with
(1-sL)F_n=u^n and all infinite shallow-pd restrictions literally
retained. The construction does not identify arbitrary vectors in
the completion with integer orbits.

The dyadic weights in (1) have finite logarithmic moment. The
[[theory/g2_divergence/L4401_sparse_integer_resolvent_errors/_index|weak-error
counterexample therefore still defeats those boundary weights alone]].
The repair is their coupling to each corrected radial profile.
For distinct integer X,Y, L4402 proves

$$
\|u^X-u^Y\|_X^2\geq c(1+\log\max(X,Y))^2.                  \tag{2}
$$

Thus a finite global time-X error norm permits only finitely many
nonzero errors in a sequence with one monomial per time. The remaining
tail is an actual integer orbit, whose boundedness is still the problem.
The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/coupled_operator/scalar_and_support_tests|scalar-blend
test also rules out a damping escape within its specified two-monomial
family]]. Neither statement supplies a zero-error resolvent estimate.

## A paid source identity with an unproved coercive side

For F=F_n and |s|=rho, the exact source equation gives

$$
\|F\|_X^2-\rho^2\|LF\|_X^2
   =\|u^n\|_X^2+2\operatorname{Re}\langle sLF,u^n\rangle_X. \tag{3}
$$

For every smooth time cutoff eta, the integral of the right side is
uniformly bounded as rho tends to one. The coefficient of s^(t+1)
in the cross term has modulus at most C_n(t+2)^(3/2), by L4402's
monomial growth estimate. The rapid decay of eta's Fourier
coefficients pays that cost. Absolute convergence at rho<1 and this
summable majorant justify the integration.

This is an infinite Abel identity with the original n. No uniform
estimate on an arbitrary finite-cut X-valued terminal term is
asserted. The separate
[[theory/g2_divergence/L4403_finite_orbit_pair_identity/_index|valuation-kernel
identity does control its own finite endpoint after localization]].

The simplest sign claim for (3) is false even on shallow-pd
monomials from complete basin sources. For n_j=(4^j-1)/3, j>=2,
the orbit starts with T(n_j)=2^(2j-1)>n_j and then halves into
the cycle. Every depth is at most one and the initial time is pd.
Since I_2(m,1) is strictly increasing for m>1,

$$
\|u^{n_j}\|_X^2-\|Lu^{n_j}\|_X^2
    =I_2(n_j,1)-I_2(2^{2j-1},1)<0.                         \tag{4}
$$

Its negative magnitude has order log^2(n_j). Indeed differentiation
of I_2(m,1) with respect to log m and substitution v=mz give
upper and lower multiples of log^2(m) for large m. A lower bound
comes from v in a fixed compact subinterval of (0,infinity); the
upper bound follows from exponential decay in v and an integrable
logarithmic weight. Integrating over the bounded, nonvanishing
logarithmic ratio between n_j and T(n_j) proves the assertion.
The finite evidence tests j=2,3,4,5. This failure concerns a sign
on individual coefficient monomials, not a bound exploiting the
entire time correlation of an actual resolvent.

## Exact open link and first obstruction tests

For an actual H2(V) source, a localized lower estimate of the form

$$
\int\eta\bigl(\|F\|_X^2-\rho^2\|LF\|_X^2\bigr)
\geq c\int\eta|F(s,-1)|^2-C_{n,V,\eta},\qquad c>0,          \tag{5}
$$

would suffice with (3). All integrals use dtheta/(2*pi).
Equation (5) is open, and no correction proving it is assumed.
An estimate for the local X norm itself would also suffice because
|p(-1)|^2<=12||p||_X^2; that estimate is likewise unproved.

The available next construction is a time-localized Hermitian form
using the bounded transfer and full projectors on X. It must control
the actual zero-error solution and account for the negative test (4),
rather than infer positivity from coefficient depth. Off-diagonal or
indefinite corrections remain outside the proved obstruction for
positive forms satisfying a descent inequality. The linked support
and scalar tests state that obstruction's exact hypotheses.

This setting resolves the unbounded-transfer and cheap-integer-error
failures. It supplies no base-three coercive sign. Its transfer theorem
also holds for 5x+1; finite quinary histories imply no divergence.
The prospective estimate still must use the ternary odd-run depth,
the fixed odd preimage -1 of -1, and the full pd restrictions in a
way that allows the positive 3x-1 cycles. The analytic trace criterion
on actual H2 orbits remains equivalent to L528, not a certified
weaker keystone.
