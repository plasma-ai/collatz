---
name: theory/models_computation/burst_compression/L9939_evaluated_cancellation_transfer/_refutation
title: "Evaluated cancellation does not force a coefficient block \u2014 refutation"
desc: "An exact nonzero-image vector refutes the unrestricted transfer from three-adic evaluation cancellation to individual coefficients."
tags: []
sources: []
created: 2026-10-28T04:56:11Z
updated: 2026-10-28T04:56:11Z
---

# Evaluated cancellation does not force a coefficient block — refutation

***

Take $n=4$, $M=32$ and the Thue--Morse prefix
$\epsilon_i=\operatorname{popcount}(i)\bmod2$ for $0\le i<36$.
Use the integer vector under the key `cancellation_nonzero` in the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/valuation_selection/evidence/_index|retained exact witness file]].
The checker reconstructs the four original rational kernel equations
and verifies them exactly. Its evaluated pair is nonzero and satisfies

$$v_3(P(z))=48,\qquad v_3(Q(z))=-520,$$

whereas

$$v_3(c_{32}z^{32})=-1165<-520.$$

Indeed every coefficient in the stated thirteen-degree block has
valuation below $v_3(Q(z))$. One coefficient already refutes the claim.
The vector has 838 coefficient bits and negative full paid margin; it
does not refute a supplier or a transfer restricted to paid nonzero
evaluations. A separate 161-bit zero-evaluation vector in the same
retained file refutes the paid transfer when zero evaluations are allowed.
