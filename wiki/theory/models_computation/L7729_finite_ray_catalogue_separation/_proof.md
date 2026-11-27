---
name: theory/models_computation/L7729_finite_ray_catalogue_separation/_proof
title: "Finite literal ray catalogues have bounded shared suffixes: proof"
desc: "Author-recorded proof with its exact domain, integer guards and limitations."
tags: []
sources: []
created: "2026-10-28T04:00:00Z"
updated: "2026-10-28T04:00:00Z"
---

# Finite literal ray catalogues have bounded shared suffixes: proof

***

This proves [[theory/models_computation/L7729_finite_ray_catalogue_separation/_index|the stated claim]] at author standing.


Use the exact fixed-top equation from
[[theory/models_computation/L7727_literal_return_guards/_index|L7727, which retains the range and divisibility guards]].
For an up word with coefficients $a,d,c$, and a down word with
coefficients $a',d',c'$, the normalized low values have the form

\[
W/2^m=\theta_++\rho/2^m,\qquad
V/2^n=\theta_-+\rho'/2^n,
\]
\[
\theta_+=(2d-a)/(a-d),\qquad
\theta_-=(2a'-d')/(d'-a').
\]

The carry terms are fixed for the two words. Direct subtraction gives

\[
\theta_+-\theta_-=
\frac{dd'-aa'}{(a-d)(d'-a')}\ne0.
\]

Indeed $dd'$ is a positive power of two, while $aa'$ is a power of
three. For finite catalogues, the absolute differences have a positive
minimum. When both depths are sufficiently large, the vanishing centre
terms leave a fixed positive separation between the normalized low
values.

A common high suffix of length $k$ in the low-first words says that
their most significant $k$ fixed-width digits agree. Both normalized
values then lie in the same half-open dyadic interval of length $2^{-k}$.
Their separation bounds $k$. When either depth is below the chosen
threshold, $k$ is bounded by that depth. This proves the result at all
depths, regardless of which divisibility classes actually occur.

The specified bands describe the eventual admissible rays. They do not
include every finite-depth fixed-top return. The theorem is a barrier to
increasing only the depths of a fixed catalogue, not to allowing the
branch words to grow, or to arbitrary synchronous comparisons.
