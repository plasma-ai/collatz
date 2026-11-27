---
name: theory/models_computation/L11228_exact_switch_content_source_price
title: "Exact switch content and conditional source price"
desc: "The first and last constant runs determine the entire primitive content of a GE staircase, giving a sharper conditional source-height price with both nonunit endpoints retained."
tags: []
sources: []
id: "L11228"
statement: "For every positive integer chain 128t_(i+1)=243t_i-d_i, d_i in {8,9}, of length B with at least one switch, let a=115t_0-d_0, b=115t_B-d_(B-1), and let m0 and ml be its first and last run lengths. The gcd of the full signed tuple (243^B a,-128^B b, ((d_(i-1)-d_i)128^i243^(B-i)) at switches i) is exactly 128^m0 243^ml. With U=a/128^m0, V=b/243^ml, M the maximum absolute primitive term, P the product of the non-{2,3} parts of the primitive terms, and M0=243^(B-ml)U, one has M0<=M<=(244/243)M0 and P<=UV. Consequently, for any fixed epsilon>0, kappa>=0 and C>=1, the inequality M<=C 2^(kappa r)P^(1+epsilon) implies log2 a >= ((7-epsilon ell)B-kappa r-log2 C-(1+epsilon)log2(244/243))/(1+2epsilon), where ell=log2(243/128). If an explicit finite function C(H)>=1 makes that premise hold at epsilon=1/100 and kappa=69/10 for every switched complete inverse history from a root s of bit length H, then every such history, including those with no switch, satisfies (200-100ell)B-105r <= g(H)+100log2 s-12 with g(H)=100log2(115)+(100/102)(100log2 C(H)+101log2(244/243))+12. The uniform premise is not asserted."
status: "proved"
tier: 0
depends_on: [L9907]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:52:51Z
---

# Exact switch content and conditional source price

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11228_exact_switch_content_source_price/_proof|_proof]]: Exact boundary-run divisibility pays the full primitive tuple before applying a hypothetical uniform height estimate.

[[theory/models_computation/L11228_exact_switch_content_source_price/evidence/_index|evidence/]]: Exact finite replay of full primitive content, both endpoint prices, native words, controls and the rationally certified source-price margin.

***

**Conventions.** All logarithms here have base two. A run is a maximal
nonempty string of equal digits in the finite chain. A switch is an index
1<=i<B with d_i!=d_(i-1), and r is the number of switches. The non-{2,3}
part of a nonzero integer is its absolute value after removing every factor
of two and three. The primitive tuple is obtained by dividing every term
by their full positive integer gcd. Both endpoint terms are included in
M and P. A complete inverse history starts at its unique positive root;
it need not stop at the first inadmissible forward letter.

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) establishes
the exact content and the conditional implication. It does not establish
the uniform inequality assumed in that implication. Finite replays test
the identities, not that missing uniform theorem.

**Dependency role.**
[[theory/models_computation/L9907_integer_switch_clock/_index|L9907 supplies the invariant inverse root and the integer drop]]
used to turn the conditional root credit into a lower bound along one
source and hence termination of this partial map. The elementary price
calculation does not consume a logarithmic-form or S-unit theorem.

**Comparison.**
[[theory/models_computation/L9906_bounded_switch_source_height/_index|L9906 supplies an ineffective result when the switch count is fixed]].
The conditional statement here retains a growing switch count. The exact
content gives a sufficient limiting switch-loss threshold
`kappa<121/20+ell`; this is a sufficient threshold, not an optimal one or
a supplied estimate for kappa.

**How to verify.** Read the proof. From the repository root run
`uv run --no-sync python wiki/theory/models_computation/L11228_exact_switch_content_source_price/evidence/main.py`.
It reconstructs every word through length 12, its actual inverse root and
forward endpoint, and checks the full primitive tuple. The general result
rests on the written proof. No independent examination or Lean proof is held.

## Roadmap

The exact normalization and conditional source price are proved at author
standing. An effective estimate with the stated uniformity remains open.
Even its conclusion concerns only the GE block language; the other block
languages, arbitrary positive originals and the full Collatz conjecture
remain outside this claim.
