---
name: theory/models_computation/L10955_binary_positive_product_obstruction
title: "No binary payer with a positive product of its whole core"
desc: "A natural binary reader with an entrywise-positive whole-core word product cannot pay all ordinary odd-unit edges."
tags: []
sources: []
id: L10955
statement: "Let c,a,b,M_0,M_1 have nonnegative integer entries, with a a row, b a column and M_0,M_1 square matrices of the same positive dimension. For n>1 set f(n)=c+a M_word(n) b using canonical LSB-first binary words, and set f(1)=0. If M_s is strictly positive entrywise for some nonempty binary word s, f cannot satisfy f(n)>=f(oddpart(3n+1))+1 for every odd n>1 not divisible by 3. The positivity hypothesis concerns the whole displayed matrix core, not a subblock of a larger representation."
status: proved
tier: 0
depends_on: ["L10954"]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T02:33:44Z
---

# No binary payer with a positive product of its whole core

[[theory/models_computation/_index|..]]

[[theory/models_computation/L10955_binary_positive_product_obstruction/_proof|_proof]]: Periodic growth, bounded semigroups and simultaneous end-word steering give the binary positive-product obstruction.

[[theory/models_computation/L10955_binary_positive_product_obstruction/evidence/_index|evidence/]]: Finite domains, exact arithmetic and replay limits.

***

**Dependency role.**
[[theory/models_computation/L10954_payer_periodic_growth/_index|L10954 supplies its ungated periodic-rate lemma]],
applied after cancelling the fixed constant on paths with endpoints greater
than one. The rest of the proof closes entries using the positive product
and steers both ends of one actual expanding binary path.

This is a binary theorem. No mixed-radix positive-product result is used
after dropping its radix hypothesis. Sparse or reducible whole cores without
a positive product remain outside the proposition.

**Standing.** Author-recorded, tier 0. The argument and exact checks have not
received independent adversarial review or formal verification. No whole-target
solution or exclusion of all finite natural readers is asserted.

## Roadmap

The stated proposition is closed at author standing. The
[[research/models_computation/correlated_arithmetic_readouts|correlated-readout construction]]
records its role and the remaining all-unit payment and complete terminal-cone
obligations. The [proof](_proof.md) states the scope in full; the
[evidence page](evidence/_index.md) describes replay and its limits.
