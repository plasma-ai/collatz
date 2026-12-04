---
name: theory/models_computation/L12891_reset_core_suppliers
title: "L12891: Recurring reset-core suppliers"
desc: "Exact reset identities supply three infinite ordinary source languages with every-height descent."
tags: []
sources: []
id: L12891
statement: |
  For a positive ordinary odd 3x+1 cycle of type (n,E) with E<2n, suppose its cyclic exponent word is a concatenation of the letter 1 and cores from one fixed family: at kappa=379/648 the core 1^3 5^3 1^3; at kappa=49/72 the cores 1^3 5^2 1^2, 1^3 5^3 1, and 1^3 5 1^g 5^3 1^2 for g in {2,3,4,6,7}; or at kappa=2029/3888 the cores 1^4 5 1^7 and 1^4 5^3 1^4. Here powers denote repeated letters. The displayed core substitutions, with y+1=kappa(x+1) at boundaries, produce a positive ordinary cycle of the same type with exact native exponents and every unhalved production strictly below the source complete maximum. Thus a globally least-complete-maximum nonterminal cycle lies in none of these languages. No universal source selector is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-30T00:29:22Z
updated: 2026-10-30T00:40:51Z
---

# L12891: Recurring reset-core suppliers

[[theory/models_computation/_index|..]]

[[theory/models_computation/L12891_reset_core_suppliers/_proof|_proof]]: Reset identities, ordinary recovery and exact whole-height certificates.

[[theory/models_computation/L12891_reset_core_suppliers/evidence/_index|evidence/]]: Ten reset cores, every affine height, and native controls.

***

**Statement.** For a positive ordinary odd 3x+1 cycle of type (n,E) with E<2n,
suppose its cyclic exponent word is a concatenation of the letter 1 and cores
from one fixed family: at kappa=379/648 the core 1^3 5^3 1^3; at kappa=49/72
the cores 1^3 5^2 1^2, 1^3 5^3 1, and 1^3 5 1^g 5^3 1^2 for g in {2,3,4,6,7};
or at kappa=2029/3888 the cores 1^4 5 1^7 and 1^4 5^3 1^4. Here powers denote
repeated letters. The displayed core substitutions, with y+1=kappa(x+1) at
boundaries, produce a positive ordinary cycle of the same type with exact
native exponents and every unhalved production strictly below the source
complete maximum. Thus a globally least-complete-maximum nonterminal cycle
lies in none of these languages. No universal source selector is asserted.

**Standing.** Author-recorded, tier 0. The complete argument is in
[_proof.md](_proof.md); the [evidence description](evidence/_index.md)
states the exact executable scope. No independent review or formal
verification is asserted.

**Application.** [[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/cut_packing/kernel_smoothing|The ordinary-source selector sketch]]
uses this result at its stated scope. The complete L526 supplier remains open.

## Roadmap

The displayed statement is proved at author-recorded standing. The open
extension is a source-forced choice on the remaining ordinary cycles,
with native closure and strict complete-height decrease simultaneously.
