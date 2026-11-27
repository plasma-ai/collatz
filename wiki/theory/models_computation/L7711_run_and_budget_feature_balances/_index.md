---
name: theory/models_computation/L7711_run_and_budget_feature_balances
title: "Exact obstructions for run statistics and coupled divisibility budgets"
desc: "Positive literal-edge balances exclude three precisely specified finite feature readouts, including run maxima and exact binary and ternary depths."
tags: []
sources: []
id: L7711
statement: "For each of the three feature maps Phi defined below, with Phi(1)=0, the respective retained run_balance.json, coupled_run_balance.json and budget_balance.json are positive rational combinations of 19, 297 and 519 distinct halted shortcut Collatz unit-edge differences Phi(n)-Phi(T(n)) equal to zero, in respectively 21, 941 and 1260 coordinates. Hence no finite lexicographic tuple of arbitrary real linear forms in the respective feature map strictly decreases on every positive unit edge. Nor is there a scalar such form weak on all those edges and strict on every edge of either parity. The feature maps are the specified run statistics; those statistics coupled to the L7709 230-state word product; and the L7710 clipped word product refined by residue modulo eight and the twelve valuation depths at the six centres below."
status: proved
tier: 0
depends_on: []
created: 2026-10-27T15:49:09Z
updated: 2026-10-27T15:49:09Z
---

# Exact obstructions for run statistics and coupled divisibility budgets

[[theory/models_computation/_index|..]]

[[theory/models_computation/L7711_run_and_budget_feature_balances/_proof|_proof]]: Positive exact feature cancellation contradicts strict lexicographic payment and uniform scalar parity payment.

[[theory/models_computation/L7711_run_and_budget_feature_balances/evidence/_index|evidence/]]: Three complete positive rational witnesses and solver-free reconstruction of all their literal edge features.

***

Here \(T(n)=n/2\) for even \(n\) and \((3n+1)/2\) for odd
\(n>1\). A unit means \(3\nmid n\). All words are canonical
most-significant-first ternary words, and all three feature maps are
overridden to zero at one.

The 21 run coordinates, in order, are word length; counts of zero, one and
two; maximum consecutive repetition counts of
\(0,1,2,01,02,10,12,20,21\); the prefix and suffix lengths for each
constant digit zero, one and two; \(n\bmod2\); and \(n\bmod8\).
Repetition counts count copies of the indicated pattern, with any starting
position, and are zero if the pattern is absent.

The 941-coordinate map appends these 21 values to the 920 transition and
final-state indicator features of the reachable product of
`projective_0.json`, `projective_1.json`, and `mod8.json` in
`wiki/theory/models_computation/L7709_guarded_sequential_feature_obstruction/evidence/assets/`.
The product starts in the all-zero tuple. A transition feature counts one
specified state/digit pair; an end feature indicates one specified final
state. The product has 230 reachable states.

The 1260-coordinate map uses `behavioural_0.json` and `behavioural_1.json`
from `wiki/theory/models_computation/L7710_exact_minplus_word_quotients/evidence/assets/`
and the same modulo-eight table. Its 312-state product has 1248 transition
and end features. Append, in the following centre order, first
\(v_2(n-\rho)\) and then \(v_3(n-\rho)\):

\[
\rho=-1,-5,-23/11,-73/49,-251/115,-10.
\]

The reduced denominators are coprime to both primes. Thus these are the
finite ordinary valuations of \(\operatorname{den}(\rho)n-
\operatorname{num}(\rho)\). They retain the exact divisibility depths,
without truncating them to a residue window.

The [proof](_proof.md) uses exact vector cancellation, checked by the
[evidence](evidence/_index.md). In particular the largest source and target
in the 519-edge witness are 4997 and 7496.

**Standing and verification.** Author-recorded proof and exact integer/rational
evidence, tier 0. The balance needs only the specified tables and feature
definitions. The representation theorems associated with those tables are
context, not premises of the finite cancellation identity.

## Roadmap

These three readouts are excluded. A balance between features of different
integers is not a Collatz cycle. The result does not exclude
budget-dependent state transitions, nonlinear couplings, other word
machines or arbitrary finite comparisons.
[[research/models_computation/automatic_order_compatibility/minplus_construction/_index|The remaining construction]]
changes the support or the correlated state representation rather than
reweighting these fixed maps.
