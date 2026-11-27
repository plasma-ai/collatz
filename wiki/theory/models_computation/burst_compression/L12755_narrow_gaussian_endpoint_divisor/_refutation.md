---
name: theory/models_computation/burst_compression/L12755_narrow_gaussian_endpoint_divisor/_refutation
title: "Narrow divisor counterexamples"
desc: "Exact complete deletion quotients contradict the proposed Gaussian divisor."
tags: []
sources: []
created: 2026-10-30T06:30:00Z
updated: 2026-10-30T06:30:00Z
---

# Narrow divisor counterexamples

***

Use epsilon_(6n+1+j)=bit_j(mask) for 0<=j<3n-1 and zero elsewhere in the complete retained prefix. By L12750, g_0=I(A_without_0)/I(A). Exact integer image indices give:

| n | mask | g_0 | Proposed multiple |
|---|---|---|---|
| 3 | 54 | 81 | 153 |
| 4 | 204 | 5 | 33201 |
| 6 | 21845 | 712385 | 2150849260665 |

In each row g_0 does not divide the proposed multiple. The order-four example shows that merely adding a power of 3 is insufficient; the order-six example also needs an extra multiplicity at 17. The evidence checker reconstructs the complete matrices and their integer image indices. These counterexamples do not refute a quadratic size bound for g_0 or the wider divisor in L12754.
