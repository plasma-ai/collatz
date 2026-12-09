---
name: theory/models_computation/growing_burst_arithmetic/L8194_paid_digit_series_consumer
title: "L8194: The paid digit-series consumer"
desc: "Native source integrality and a fully priced Padé row force exact zero and a real evaluation bound."
tags: []
sources: []
id: "L8194"
statement: "Put P=243, Q=128, R=115 and lambda=Q/P. Let integers J>=M>N>=0, digits epsilon_0,...,epsilon_(J-1) in {0,1}, and positive integers y_0,...,y_J satisfy Q y_(j+1)=P y_j+R epsilon_j. Put f_J(x)=sum_(j<J)epsilon_j x^j and C_J=lambda^J y_J. Let a nonzero A(x)=sum_(i=0)^N a_i x^i in Z[x], of height H=max|a_i|, satisfy [A f_J]_m=0 for N<m<M, and put B(x)=sum_(m=0)^N [A f_J]_m x^m. Then I=R P^N(-P y_0 A(lambda)/R-B(lambda)) is an integer divisible by Q^M, equals -Q^(N+1)sum_(i=0)^N a_i y_(N+1-i), and has |I|<=P^N H(P/R)(P y_0+R(N+1)). If Q^M>P^N H(P/R)(P y_0+R(N+1)), then I=0 and |A(lambda)|<=(N+1)H lambda^M/C_J."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-28T00:00:00Z"
updated: 2026-12-09T08:08:24Z
---

# L8194: The paid digit-series consumer

[[theory/models_computation/growing_burst_arithmetic/_index|..]]

[[theory/models_computation/growing_burst_arithmetic/L8194_paid_digit_series_consumer/_proof|_proof]]: Finite recurrence identities establish the integer, its exact source evaluation, the divisibility and the two size bounds.

***

Put P=243, Q=128, R=115 and lambda=Q/P. Let integers J>=M>N>=0, digits epsilon_0,...,epsilon_(J-1) in {0,1}, and positive integers y_0,...,y_J satisfy Q y_(j+1)=P y_j+R epsilon_j. Put f_J(x)=sum_(j<J)epsilon_j x^j and C_J=lambda^J y_J. Let a nonzero A(x)=sum_(i=0)^N a_i x^i in Z[x], of height H=max|a_i|, satisfy [A f_J]_m=0 for N<m<M, and put B(x)=sum_(m=0)^N [A f_J]_m x^m. Then I=R P^N(-P y_0 A(lambda)/R-B(lambda)) is an integer divisible by Q^M, equals -Q^(N+1)sum_(i=0)^N a_i y_(N+1-i), and has |I|<=P^N H(P/R)(P y_0+R(N+1)). If Q^M>P^N H(P/R)(P y_0+R(N+1)), then I=0 and |A(lambda)|<=(N+1)H lambda^M/C_J.

This is author-recorded, tier 0. The [proof](_proof.md) is finite and
elementary. It preserves y_0 in the price. The
[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/digit_series/_index|infinite-source application]]
requires a useful row below that price at unbounded dimensions; none is
supplied by this claim.

For the Collatz calibration, the coset y_0=106 modulo 115 and every
intermediate conductor must additionally be checked. The
[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/evidence/_index|finite replay]]
does so on native banks and checks the integer identity and divisibility.
The displayed factor Q^(N+1) is divisibility of an evaluation on its
guarded source. It is not free primitive content of an original affine
row.

## Roadmap

The stated fully priced Padé-row zero and evaluation-bound consumer is closed at author standing (tier 0; no independent review or Lean formalization). Supplying a useful row below the required price at unbounded dimensions in [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/digit_series/_index|the digit-series application]] remains open.
