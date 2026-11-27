---
name: research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/cube_resonance
title: "Spatial correctors and their retained resonance"
desc: "Finite cube-cycle correctors have explicit nonzero residuals on complete sources; after time averaging their primitive residual is a scalar transfer difference."
tags: []
sources: []
created: 2026-10-27T09:03:00Z
updated: 2026-10-27T09:03:00Z
---

# Spatial correctors and their retained resonance

Let b_N(s,u)=log(1+|LF_N|^2)-log(1+|F_N|^2) for one actual
source. On 2^q-th roots, R:u -> u^3 is a permutation. For each
finite cycle define r as the average of b_N on it and recursively
C_(j+1)=C_j-(b_N(u_j)-r), then subtract the mean of C.
This constructs exactly

$$
b_N=C-C\circ R+r.
\tag{1}
$$

A pure coboundary exists precisely when every cycle mean vanishes.
For source 3,N=3, the input exponents are 3,5,8 and the output
ones 5,8,4. At s=1 and zeta=exp(pi*i/4), the cube cycle
{zeta,zeta^3} has input values 1-sqrt(2),1+sqrt(2) and output
moduli one. Its residual is -log(2)/2, with both endpoints kept.

This particular residual vanishes after time integration. Indeed
the remaining phase of a three-term polynomial after time rotation
is u^(x_0+x_2-2*x_1); the two phases here have exponents 1 and
-7, equal modulo 8. The pointwise failure therefore does not
refute a time-averaged repair.

The time-averaged repair fails on other complete-source tests.
The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/evidence/_index|interval replay]]
certifies a residual greater than 117/1000 for source 27,N=3
on {zeta,zeta^3}. On the same complete source, consecutive full
pd cuts 6 and 7 have a residual increment greater than 7/100,
after both quadrature errors are paid. These are local failures,
not a proof against a source-dependent signed amortization.

For q>=3 the two primitive cube cycles have index classes
{1,3} and {5,7} modulo 8. Their size 2^(q-2) follows by
repeated squaring modulo 2^q; the class descriptions follow by
counting. Complex conjugation exchanges the cycles. Because
the coefficients are real, integration in s makes b_N(u) equal
to b_N(conjugate(u)). Thus both primitive cycle means agree.
Writing m_q for the time-integrated mean on all 2^q roots and
d_q=m_q(LF_N)-m_q(F_N), the common primitive residual is

$$
r_{N,q}=2d_q-d_{q-1}.
\tag{2}
$$

Let delta_N=M(LF_N)-M(F_N) and
S_N=sum_(t<N)(x_t+x_(t+1)). The spatial Lipschitz bound gives

$$
|r_{N,q}-\delta_N|\leq4\pi S_N/2^q.
\tag{3}
$$

For three, S_N<5(n+1)(3/2)^N. Taking q=N makes (3) at most
20*pi*(n+1)(3/4)^N. The quinary majorant instead grows like
(5/4)^N. This is a genuine approximation distinction, but the
quantity approximated is delta_N, already bounded by forcing;
it is not an estimate of M_N itself.

[[theory/g2_divergence/L4802_fixed_source_cube_coboundary_failure/_index|L4802 gives the stronger fixed-source failure of an integrable pure corrector]]
and proves the full additive repair: a bounded potential plus
a nonzero orthogonal innovation. The Fourier proof keeps the
measurable-equation issue explicit and extends to a joint
time/spatial potential by Fubini. Allowing an innovation, a
nonlinear correction, or an explicitly divergent-source theorem
lies outside that counterexample.

For the actual forcing, |b_N|<=log(3+2sqrt(2)). Summing the
window differences b_l-b_k simply telescopes to a bounded
endpoint difference. It produces no mass gain. A useful nonlinear
repair must estimate the joint terms of the
[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/arithmetic_budget|full budget]],
not assume zero resonance or discard the innovation.
