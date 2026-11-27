---
name: theory/models_computation/relational_induction/L8257_three_even_block_exclusion
desc: "Three even blocks cannot pay on the full reachable guard."
id: L8257
statement: "In the full-guard setting and at the odd-run endpoint of L8252, no native head integral on the full reachable ternary class modulo 3^287 and containing at most three nonempty maximal E blocks satisfies 0<h<n at any actual positive source member. The exclusion includes extra binary guards and finite price intervals. It excludes neither deeper ternary subguards nor later meetings. Its warrant includes complete exact evaluation of the proved three-block ranges."
status: proved
tier: 0
depends_on: [L8252, L8253]
created: 2026-10-28T04:55:00Z
updated: 2026-10-28T04:57:44Z
---

# theory/models_computation/relational_induction/L8257_three_even_block_exclusion

[[theory/models_computation/relational_induction/_index|..]]

[[theory/models_computation/relational_induction/L8257_three_even_block_exclusion/_proof|_proof]]: Signed-anchor pruning exhausts the three-block grammar and exact whole-value margins exclude every candidate.

***

The [proof](_proof.md) is author-recorded at tier 0. No independent
review, Lean warrant, or solution of the Collatz conjecture is claimed.

**Dependency roles.** [[theory/models_computation/relational_induction/L8252_full_guard_prefix_reduction/_index|L8252 supplies the complete full-carry prefix bounds]]; [[theory/models_computation/relational_induction/L8253_two_even_block_exclusion/_index|L8253 supplies the at-most-two-block exclusion]].

**Use and limitation.** [[research/models_computation/relational_induction/guard_completion/_index|The guarded completion sketch]]
uses this proposition at its stated scope and keeps universal arithmetic
coverage and a global decreasing trace open.

## Evidence

```sh
uv run --no-sync python wiki/research/models_computation/relational_induction/guard_completion/evidence/main.py
```

[[research/models_computation/relational_induction/guard_completion/evidence/_index|The evidence specification]] separates exact
finite checks from the mathematical arguments carrying infinite quantifiers.

## Roadmap

This proposition is complete at author standing. The linked research retains
the remaining coverage and original-price trace obligations.
