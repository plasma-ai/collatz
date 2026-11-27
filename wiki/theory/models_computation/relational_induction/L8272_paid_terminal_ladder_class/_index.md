---
name: theory/models_computation/relational_induction/L8272_paid_terminal_ladder_class
desc: "An exact full-native terminal family at r=53 has an infinite binary refinement closed by a cheaper Mersenne head and a length-49 word identity."
id: L8272
statement: "Use W=OOE V^53 B^7 P, affine data (3^K,C,2^L), and n(e)=(2^L*2^64*2^e+2^L*(2^64-5*3^43)-3^43*C)/3^(K+43). Let e53 be the least nonnegative solution of 2^e=R modulo 3^678, where R=(3^43*C*2^(-L)-(2^64-5*3^43))*2^(-64). It exists and is odd with v3(e53)=42. For every e=e53 modulo 2*3^677 with e>=e53, n(e) is a positive multiple of 9, W OOEO (OEO)^20 is native and ends at 2^e-6, and 2^(e-7)<n(e)<2^(e-6). On the refinement e=e53 modulo 2^47*3^677, the positive integer m=2^(e-9)-1 is below n(e) and co-orbits n(e) via the two length-49 words in the proof after their native Mersenne macros. No closure of all remaining exponent classes is asserted."
status: proved
tier: 0
depends_on: [L8261]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T09:29:51Z
---

# theory/models_computation/relational_induction/L8272_paid_terminal_ladder_class

[[theory/models_computation/relational_induction/_index|..]]

[[theory/models_computation/relational_induction/L8272_paid_terminal_ladder_class/_proof|_proof]]: A ternary congruence preserves the full native source; a binary refinement licenses a paid fixed-word ladder identity.

[[theory/models_computation/relational_induction/L8272_paid_terminal_ladder_class/evidence/_index|evidence/]]: Exact retained checks for L8272, with infinite scope supplied by its proof.

***

The [proof](_proof.md) defines every enormous integer by exact finite
formulas and checks the native guards without expanding 2^e53.
The smaller head is paid at the original n, and the clocks may differ.
The refinement covers an infinite subfamily, not the full family.

**Dependency role.**
[[theory/models_computation/relational_induction/L8261_unpaid_return_direct_merger/_index|L8261]]
supplies the source word convention and its full original provenance.
The terminal constructor and ladder identity are proved here directly.

The [evidence specification](evidence/_index.md) reconstructs the
congruence, price comparisons and native word pair. The
[[research/models_computation/relational_induction/original_price_clauses/terminal_ladders|ladder analysis]]
states which wider completion proposals fail and which remain open.
The chosen r=53 lies outside L8270's fixed-core price region; that
comparison is context, not a premise of the ladder identity.

## Roadmap

The stated progression is proved at author scope, tier 0. Independent
review remains unperformed.
[[theory/models_computation/relational_induction/L8274_paid_prefixed_funnel/_index|L8274]]
closes every exponent of the full family through a different incoming
head. Other source guards and the global trace remain open.
