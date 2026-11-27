---
name: theory/g2_divergence/L4515_inverse_price_telescope
title: "An exact inverse-price budget"
desc: "A positive affine potential charges every inverse step and bounds all visits below a fixed source-price ceiling, including returns after expensive excursions."
tags: []
sources: []
id: L4515
statement: |
  Let z_i>0 and lambda_i>0 follow any finite or infinite sequence
  of inverse shortcut 3x+1 steps. An inverse even step sends
  (z,lambda) to (2z,2lambda), and an inverse odd step sends it to
  ((2z-1)/3,2lambda/3), whenever the new z is positive.
  Then Phi(z,lambda)=(4z+1)/lambda satisfies
  sum_(i=1)^N 1/lambda_i=Phi(z_0,lambda_0)-Phi(z_N,lambda_N)
  <Phi(z_0,lambda_0). Consequently the number of new vertices with
  lambda_i<=theta is less than theta*Phi(z_0,lambda_0), for any theta>0,
  and every infinite positive inverse path has lambda_i tending to infinity.
  For an ordinary positive input x_t=T^t(n), a positive integer local
  output y, and a>0 with y+1<=a*(x_t+1), set lambda_0=a*P_n(t).
  If a literal inverse word reaches an ordinary positive source m with
  forward multiplier P_m(r), then its final price C=lambda_0/P_m(r)
  satisfies m+1<=C*(x_t+1)/P_n(t), and Phi(y,lambda_0)<4*(x_t+1)/P_n(t).
  Thus a strict uniform original cap C<=theta<1 confines all such
  sources to a finite set whenever the input has finite shifted completion.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T22:40:00Z
updated: 2026-10-26T22:50:24Z
---

# An exact inverse-price budget

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4515_inverse_price_telescope/_proof|_proof]]: A positive affine potential charges every inverse step and bounds all visits below a fixed source-price ceiling, including returns after expensive excursions.

***

**Standing.** Author-recorded proof, tier 0. No independent review is asserted.

The source-price budget requires an actual inverse branch. Its finite set bound is useful for extracting a fixed source from a family, but gives no source-existence theorem.

## Conventions

The first assertion concerns the displayed positive real inverse branch
formulas; it does not require their vertices to be integers. In the
ordinary-source assertion, $T(x)=x/2$ on even integers and
$T(x)=(3x+1)/2$ on odd integers, and $P_n(t)=3^{O_n(t)}/2^t$,
where $O_n(t)$ counts odd steps before time $t$. That assertion requires
a literal word on positive integers.

## How to verify

The [proof](_proof.md) gives the exact argument and its scope. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/evidence/_index|shared evidence]] recomputes the associated finite controls;
it does not establish an ordinary divergent input or the missing source supplier.

## Roadmap

The stated result is complete at author standing. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/_index|whole-target descent sketch]] still requires an ordinary output
with the stated source budget and cofinal depth control for arbitrary H2 input.
