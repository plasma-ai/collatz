---
name: theory/models_computation/L7730_indexed_preimage_transport
title: "Indexed preimage labels preserve literal divisibility budgets"
desc: "Finite arithmetic labels carry a chosen native word and its exact binary budget through distinct literal blocks on one ordinary source."
tags: []
sources: []
id: "L7730"
statement: "For any finite literal halted shortcut 3x+1 path from n to y along a word w of length L and K odd letters, with affine carry c_w, the label (k,p,b)=(K,c_w,L+v2(y)) preserves 3^k*n+p=2^b*B, where B is the odd part of y. Each even step sends (k,p,b) to (k,p/2,b-1); each odd step sends it to (k-1,(p-3^(k-1))/2,b-1). Along the path these are integral, nonnegative labels, ending at (0,0,v2(y)). For U=001111 in context n=4A, indexed inverse centres certify ordinary positive paths U^r E^s for every r,s>=1, spending exactly 6r+s units of initial budget."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-28T04:00:00Z"
updated: 2026-10-28T04:13:44Z
---

# Indexed preimage labels preserve literal divisibility budgets

[[theory/models_computation/_index|..]]

[[theory/models_computation/L7730_indexed_preimage_transport/_proof|_proof]]: Author-recorded proof with its exact domain, integer guards and limitations.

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
