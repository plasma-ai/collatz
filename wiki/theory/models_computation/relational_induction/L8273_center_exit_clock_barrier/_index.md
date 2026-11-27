---
name: theory/models_computation/relational_induction/L8273_center_exit_clock_barrier
desc: "The complete 583-head center bank has explicit native exits, but every resulting terminal pair requires a local clock at least e/3."
id: L8273
statement: "On the full r=53 terminal family e=e53 modulo 2*3^677 of L8272, all 583 center heads m_j of L8271 are positive and below the original n. From their copied endpoints, j=4,14 have the canonical native exit 3^(2e/3-2)-7; the other 581 heads have 38 canonical exits 3^((e+c)/2)+delta, with the exact (c,delta) list in the proof, -925<=c<=33 and delta in {1,2}. The source's canonical exit is X=3^(e-3)-1. Any merger T^i(X)=T^j(H) with any one of these terminal exits H requires max(i,j)>=e/3. Also no fixed native word pair merges the source copied endpoint with any chosen copied head on an infinite unbounded exponent subclass. These statements concern this specified bank and local post-macro clocks, not all smaller heads or original first-meeting times."
status: proved
tier: 0
depends_on: [L8271, L8272]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T08:03:37Z
---

# theory/models_computation/relational_induction/L8273_center_exit_clock_barrier

[[theory/models_computation/relational_induction/_index|..]]

[[theory/models_computation/relational_induction/L8273_center_exit_clock_barrier/_proof|_proof]]: Exact rational entry words lead to 38 positive exits and one cubic-square exit; elementary growth bounds exclude all short unequal-clock mergers.

[[theory/models_computation/relational_induction/L8273_center_exit_clock_barrier/evidence/_index|evidence/]]: Exact retained checks for L8273, with infinite scope supplied by its proof.

***

The [proof](_proof.md) reduces the complete finite center bank to
explicit unbounded native macros and proves the clock lower bound.
It rules out a uniform bounded suffix for this construction. It leaves
the actual terminal co-orbit statements open.

**Dependency roles.**
[[theory/models_computation/relational_induction/L8271_guarded_center_copy/_index|L8271]]
supplies the native copied endpoints and the original price condition;
[[theory/models_computation/relational_induction/L8272_paid_terminal_ladder_class/_index|L8272]]
supplies the full original exponent class and its exact size bounds.
Only its full-family constructor is used, not its extra binary refinement.

The [evidence specification](evidence/_index.md) recomputes every
constant orbit, native entry word and exit form from formulas. The
[[research/models_computation/relational_induction/original_price_clauses/center_copies|center construction]]
identifies the remaining cubic-square and positive-power co-orbit gaps.

## Roadmap

The stated restricted barrier is proved at author scope, tier 0.
Independent review remains unperformed. No convergence counterexample,
B2 counterexample, or obstruction to all relational induction is claimed.
