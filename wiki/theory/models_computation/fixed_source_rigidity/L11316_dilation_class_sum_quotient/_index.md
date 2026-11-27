---
name: theory/models_computation/fixed_source_rigidity/L11316_dilation_class_sum_quotient
title: "L11316: The exact class-sum quotient of two dilations"
desc: "Finite incidence paths characterize the image of B(z^q)-B(z^p), with infinitely many independent class sums."
tags: []
sources: []
id: "L11316"
statement: "For coprime integers p>q>1 and H in `z C[[z]]`, there is B in `z C[[z]]` with H=B(z^q)-B(z^p) exactly when the coefficients of H sum to zero on every class {d p^a q^(t-a):0<=a<=t}, where t>=0 and d>=1 is divisible by neither p nor q. The solution B is unique and its coefficients are the successive partial class sums. These class-sum functionals are independent, so the quotient has infinite dimension."
status: "proved"
tier: 0
depends_on: ["L11314"]
created: "2026-10-30T00:45:26Z"
updated: 2026-10-30T00:52:49Z
---

# L11316: The exact class-sum quotient of two dilations

[[theory/models_computation/fixed_source_rigidity/_index|..]]

[[theory/models_computation/fixed_source_rigidity/L11316_dilation_class_sum_quotient/_proof|_proof]]: Complete author argument for the exact class-sum quotient of two dilations.

***

**Standing.** Author-recorded proof, tier 0. No independent review or
Lean verification is claimed.

For coprime integers p>q>1 and H in `z C[[z]]`, there is B in `z C[[z]]` with H=B(z^q)-B(z^p) exactly when the coefficients of H sum to zero on every class {d p^a q^(t-a):0<=a<=t}, where t>=0 and d>=1 is divisible by neither p nor q. The solution B is unique and its coefficients are the successive partial class sums. These class-sum functionals are independent, so the quotient has infinite dimension.

Read [_proof.md](_proof.md) for the complete argument and its hypotheses.
[[theory/models_computation/fixed_source_rigidity/L11314_fixed_source_branch_flow/_index|L11314 supplies the stated construction used in the proof.]]

## Roadmap

The stated result is complete at author-recorded scope. The
[[research/models_computation/source_arithmetic_tools/rigidity/functional_survivors/_index|fixed-source functional sketch]]
distinguishes it from the unresolved useful-height and native-intersection
problems. No source-uniform shift, time or term-count height bound follows.

The [[research/models_computation/source_arithmetic_tools/rigidity/functional_survivors/evidence/_index|finite evidence]]
checks the listed identities and controls; it does not replace the all-orders
proof. From the repository root:

    uv run --no-sync python -O wiki/research/models_computation/source_arithmetic_tools/rigidity/functional_survivors/evidence/main.py
