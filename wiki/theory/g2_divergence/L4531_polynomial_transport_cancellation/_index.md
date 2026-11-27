---
name: theory/g2_divergence/L4531_polynomial_transport_cancellation
title: "Centered cancellation in polynomial orbit transport"
desc: "A fixed denominator for polynomial coefficients constrains the input odd count even with unbounded output clocks and coefficients; quadratic transport on a divergent input has only a centered square."
tags: []
sources: []
id: L4531
statement: |
  Let x_t=T^t(n) be one ordinary positive shortcut Collatz orbit.
  Let F_t in Q[X] have all coefficients in M^(-1) Z for one
  fixed positive integer M. Suppose literal output words w_t,
  of lengths h_t and odd counts o_t, satisfy the polynomial identities
  F_(t+1)((3^(e_t)X+e_t)/2)=T_(w_t)(F_t(X)), where
  e_t=x_t mod2 and T_(w_t) is the affine composition of its branches.
  Expand F_0(x_0+Z)=sum_j a_(j,0) Z^j, and put
  S_t=sum_(i<t)e_i. If 1<=j<l and a_(j,0),a_(l,0) are nonzero,
  then l S_t-j t<=v2(M a_(j,0))+v3(M a_(l,0)) for every t.
  Consequently, if x_t tends to infinity and F_0 has degree two,
  F_t(X)=F_t(x_t)+a_t(X-x_t)^2 with a_t nonzero for every t.
  If the input has an eventual entire unit-gap depth-{2,3} future
  and F_0 has degree at most three, at most one positive-degree
  term in the expansion of F_t about x_t is nonzero.
  Neither coefficients nor output advances are assumed bounded.
  Polynomial identity, rather than equality at x_t alone, is required.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T11:45:00Z
updated: 2026-10-27T11:54:14Z
---

# Centered cancellation in polynomial orbit transport

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4531_polynomial_transport_cancellation/_proof|_proof]]: The dyadic output-clock bound and ternary output-odd-count bound force cancellation of incompatible Taylor degrees.

***

**Standing.** Author-recorded elementary proof by Plasma AI, tier 0.
There is no independent review or Lean warrant. The
[proof](_proof.md) is a coefficient and valuation argument, with no
finite computation needed for its infinite conclusion.

The result permits unbounded coefficient sizes and output clocks. It
therefore tests a different repair from
[[theory/g2_divergence/L4520_finite_affine_transport_rigidity/_index|L4520's finite affine palette on word-complete tapes]].
It retains two important hypotheses: one fixed denominator for all
coefficients, and exact polynomial identities along the chosen branch
words. It does not apply to a formula checked only at the one actual
input value at each time.

The normal form does not select the constant value $F_t(x_t)$.
Adding a centered square to an already supplied literal output gives
no new source-selection theorem. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/weighted_source_order|original-source sketch]]
still needs a paid positive integer output and its divergent H2 future.
This claim excludes neither every nonlinear operation nor higher
degrees or growing denominators.

## How to verify

Read the complete proof, especially the coefficient denominator
hypothesis, the two separate prime valuations, and the use of positive
ternary divergence in the quadratic corollary.

## Roadmap

The stated necessary condition and corollaries are complete at author
standing. The constant output value remains an independent supplier
obligation.
