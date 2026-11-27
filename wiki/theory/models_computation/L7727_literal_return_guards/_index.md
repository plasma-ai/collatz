---
name: theory/models_computation/L7727_literal_return_guards
title: "Exact guards for literal affine returns"
desc: "Literal return residues, rational centres and fixed-top depth congruences preserve the ordinary integer and halt guards."
tags: []
sources: []
id: "L7727"
statement: "For a nonempty shortcut 3x+1 parity word u of length L and K odd letters, write F_u(x)=(3^K*x+c)/2^L and rho=c/(2^L-3^K). For positive integers A,B, m>=2 and 0<=W<2^m, F_u(W+2^m*A)=W+2^m*B is a literal halted return if and only if W=(2^m*(2^L*B-3^K*A)-c)/(3^K-2^L). Equivalently, its centre congruence is v2(W+2^m*A-rho)>=m+L, with the prescribed endpoint B. The depth divisibility condition is 2^m*(2^L*B-3^K*A)=c modulo abs(3^K-2^L), reduced by its gcd when needed."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-28T04:00:00Z"
updated: 2026-10-28T04:13:44Z
---

# Exact guards for literal affine returns

[[theory/models_computation/_index|..]]

[[theory/models_computation/L7727_literal_return_guards/_proof|_proof]]: Author-recorded proof with its exact domain, integer guards and limitations.

***

The [author proof](_proof.md) establishes the exact frontmatter statement
at tier 0. No independent review or formal verification is claimed.



**Evidence.** [[research/models_computation/automatic_order_compatibility/centre_renewal/evidence/_index|The shared exact replay]]
checks the finite witnesses, native guards and control cases. Its finite
tests do not independently certify the general argument.

## Roadmap

The stated result has no remaining proof obligation at author standing.
[[research/models_computation/automatic_order_compatibility/centre_renewal/_index|The construction toward an all-edge comparison]]
retains the missing renewal and coverage steps; the Collatz target remains open.
