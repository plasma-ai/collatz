---
name: theory/models_computation/moving_height_blocks/L9774_credit_selector_limits
desc: |
  L9774: Finite forward closures and an unbounded charge counterexample separate credit selection from ordinary price.
tags: []
sources: []
id: L9774
statement: |
  No positive odd source with Phi(p)<Phi(161) reaches any of the first five actual boundaries of 161, at any depth; its sixth boundary is 5 and pays. The first boundary of 27 is 71 and has smaller Phi, but no positive odd p<27 ever reaches 71. For n=5 modulo 12 with v3(n+1)=1 define k_n=floor((v2(n+7)-1)/3), f(n)=(9n+7)/8 and H(n)=Phi(f^k_n(n)); elsewhere set H(n)=Phi(n). This proper charge does not decrease on every credit-zero edge: for every odd k>=1, p=4*8^k-5 has r(p)=0 and H(S(p))>H(p), with the ratio unbounded.
status: proved
tier: 0
depends_on: [L9771]
created: 2026-10-28T21:00:00Z
updated: 2026-10-28T21:13:20Z
---

# theory/models_computation/moving_height_blocks/L9774_credit_selector_limits

[[theory/models_computation/moving_height_blocks/_index|..]]

[[theory/models_computation/moving_height_blocks/L9774_credit_selector_limits/_proof|_proof]]: Finite forward closures and an unbounded charge counterexample separate credit selection from ordinary price.

***

**Standing.** Author-recorded, tier 0. No independent verification is claimed.

## Roadmap

Use [[theory/models_computation/moving_height_blocks/L9771_ternary_credit_transfer/_index|L9771 properness]] to bound every smaller credit price. Explicit forward-closed sets prove the two all-depth exclusions. A native parameter family tests the attempted expanding-pair charge at its incoming edge.

The [proof](_proof.md) supplies the argument, including its quantifiers
and limitations. The [[theory/models_computation/moving_height_blocks/evidence/_index|shared evidence]]
with `--credit-only` checks the exact finite obligations and parameter
examples. Finite panels do not replace the unbounded arguments.
