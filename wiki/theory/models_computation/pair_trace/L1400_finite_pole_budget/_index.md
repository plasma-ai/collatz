---
name: theory/models_computation/pair_trace/L1400_finite_pole_budget
desc: "Positive integer shadows exclude a uniform linear-time discrepancy bound paid by a budget small away from finitely many negative anchors."
tags: []
sources: []
id: L1400
statement: |
  Let T(n)=n/2 for even integers and T(n)=(3n+1)/2 for odd integers,
  and let d_H(n) count odd entries in the first H steps from n minus
  those from n+1. If P is a finite nonnegative function on the positive
  integers and P(2^K+m)=o(K^2) as K tends to infinity for every negative
  integer m outside one finite exceptional set, no finite real constant
  C satisfies d_H(n)^2 <= P(n)+C(1+H) for every positive integer n and
  every nonnegative integer H.
status: proved
tier: 0
depends_on: []
created: 2026-10-24T14:56:03Z
updated: 2026-10-24T14:56:20Z
---

# theory/models_computation/pair_trace/L1400_finite_pole_budget

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L1400_finite_pole_budget/_proof|_proof]]: A fixed translated interval of negative anchors gives a positive integer contradiction to finite-pole budgets.

***

The precise statement is the frontmatter proposition. The exceptional set is
fixed before K varies. Each value P(n) is finite; no uniform boundedness of
P is assumed.

## Standing

Author-recorded proof, tier 0. The argument in
[the proof page](_proof.md) uses an exact parity-prefix identity, a telescoping
sum and Cauchy--Schwarz. It needs neither a general convergence theorem nor
an imported analytic result. No independent review or formal verification is
claimed. Finite sample checks of the displayed integer identities are included
in the [[theory/models_computation/pair_trace/L1401_discounted_potential_obstruction/evidence/_index|shared return-witness evidence]];
those samples do not establish the asymptotic quantifiers.

## Scope

This excludes budgets formed from finitely many fixed polynomial valuations
and fixed finite residue data, plus a term o((log n)^2), provided the resulting
budget is finite and nonnegative. The proof page states this consequence
precisely. Quadratic logarithmic budgets, infinitely many pole anchors,
variable lookahead, and constants depending on one original annulus lie
outside the hypothesis.

The changing family of positive starts refutes a bound uniform in all n.
It is not one positive orbit violating convergence. The
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/_index|arithmetic-correction sketch]]
explains the stronger uniform supplier that this claim prevents and the
fixed-annulus estimate it leaves open.

## Roadmap

The stated obstruction has an author-recorded proof. A new initial budget must
escape its smallness hypothesis; doing so alone supplies no drift bound.
