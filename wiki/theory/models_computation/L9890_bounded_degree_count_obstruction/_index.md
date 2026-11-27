---
name: theory/models_computation/L9890_bounded_degree_count_obstruction
desc: "Uniformly bounded-degree polynomial recovery of fixed synchronizing ternary counts cannot strictly descend, even with arbitrary local coefficients and finite tuples."
tags: []
sources: []
id: L9890
statement: |
  Let D be a fixed complete synchronizing DFA on canonical ternary words and C(n) its complete transition counts. Let lambda(n) consist of its final state, binary and ternary lengths, finitely many fixed-center 2-adic valuations, fixed binary and ternary residues, and a fixed number of leading ternary digits. For arbitrary real polynomials P_lambda of a uniformly bounded degree, R(n)=P_lambda(n)(C(n)) cannot strictly decrease on every halted shortcut 3x+1 edge with positive ternary-unit source n>1. The same holds for a fixed finite lexicographic tuple. No lower bound is required. The conclusion applies in particular to the synchronizing machine of L9883; arbitrary count-dependent piece selection and growing profiles are outside the statement.
status: proved
tier: 0
depends_on: [L9883]
created: 2026-10-28T09:00:00Z
updated: 2026-10-28T09:27:23Z
---

# theory/models_computation/L9890_bounded_degree_count_obstruction

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9890_bounded_degree_count_obstruction/_proof|_proof]]: Author argument with literal-integer compatibility and explicit scope.

***

The [proof](_proof.md) gives the complete author argument and its scope.

**Standing: author-recorded, tier 0.** No independent examination or Lean
warrant is claimed. This is not a proof of the Collatz conjecture.

[[theory/models_computation/L9883_local_feature_circulation/_index|L9883 supplies the retained machine and its reset for the concrete application]].
The general proof treats any fixed synchronizing machine. Its decisive inputs
are exact shared boundary data, an explicitly derived conditional joint count
limit, exact coboundary null directions, and uniform polynomial sign reversal.

## Verification

Read every step of the analytic proof. The diagnostic component of the
shared [[research/models_computation/nonlinear_divisibility_reserves/evidence/_index|evidence checker]]
re-derives the fixed-halving covariance and finite window populations.
It does not verify the conditional limit theorem or the analytic proof.

## Roadmap

The stated result has no unproved mathematical premise in its author
argument. Its scope does not settle the [[research/models_computation/nonlinear_divisibility_reserves/_index|remaining all-input reserve construction]].
