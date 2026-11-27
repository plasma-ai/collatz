---
name: theory/models_computation/guarded_mod8/L1237_conditional_finite_rees_comparison
desc: "Finite nonabelian Rees components admit a guarded comparison under explicit ideal-entry, boundary-relevance and joint-bracket hypotheses."
tags: []
sources: []
id: L1237
statement: |
  For a fixed finite natural upper triangular block system whose
  diagonal components are strongly connected, unkillable, and have only
  0/1 products, the guarded configuration comparison holds under these
  explicit hypotheses: an actual expanding L1222 wall whose binary
  period power enters every component's minimum ideal; common finite
  boundaries with positive actual free-degree relevance of the lower
  value on the computed compatible support; and strict top/tail brackets
  for all reduced one-crossing kernels at their joint stationary rates,
  pooling only identical kernels. Arbitrary natural crossings and markers
  and finite nonabelian corner groups are allowed. No finite-range upper,
  or natural upper of this same class, makes the pair lexicographically
  weak on every Omega_H shortcut step. These hypotheses do not follow
  from algebraic trimming or synchronization alone. A synchronizing
  strongly connected deterministic 276-state example avoids its minimum
  ideal on every power of the actual K3 binary period.
status: proved
tier: 0
depends_on: ["L1221", "L1222", "L1226", "L1229", "L1233", "L1234"]
created: 2026-10-25T02:32:00Z
updated: 2026-10-25T02:39:20Z
---

# theory/models_computation/guarded_mod8/L1237_conditional_finite_rees_comparison

[[theory/models_computation/guarded_mod8/_index|..]]

[[theory/models_computation/guarded_mod8/L1237_conditional_finite_rees_comparison/_proof|_proof]]: Nonnegative reduced kernels and support-preserving loops give the finite Rees comparison under explicit wall and boundary hypotheses.

***

The [complete argument](_proof.md) states the definitions, hypotheses and proof.

**Dependency roles.** [[theory/models_computation/guarded_mod8/L1221_finite_digit_group_reader_quotient/_index|L1221 supplies the exact ordinary-reader arithmetic support]]. [[theory/models_computation/guarded_mod8/L1222_joint_permutation_guarded_comparison/_index|L1222 supplies actual guarded walls and the polynomial configuration comparison]]. [[theory/models_computation/guarded_mod8/L1226_bounded_killed_interior_comparison/_index|L1226 supplies summable macro truncation in its fixed-cutoff order]]. [[theory/models_computation/guarded_mod8/L1229_nonnegative_minimal_ideal_factorization/_index|L1229 supplies canonical nonnegative minimum-ideal factors]]. [[theory/models_computation/guarded_mod8/L1233_joint_reset_guarded_comparison/_index|L1233 supplies the specified joint cells and the maximum-degree crossing argument]]. [[theory/models_computation/guarded_mod8/L1234_finite_lift_invariant_core/_index|L1234 supplies the finite-lift criterion and compatible endpoint fibers]].

## Standing and scope

Proved, tier 0, author-recorded. No independent verification, formal proof
or acceptance is asserted. This is neither a proof nor a refutation of
YAH Conjecture 4.13. Computational checks support the written argument
only at the finite domains they explicitly enumerate.

## How to verify

Read the argument. From the repository root run
`uv run --no-sync python wiki/research/models_computation/guarded_mod8_termination/finite_lift_comparison/evidence/main.py`.

[[research/models_computation/guarded_mod8_termination/finite_lift_comparison/evidence/_index|The evidence account states exact domains, arithmetic and limitations]].

## Roadmap

The stated result is complete at author standing. [[research/models_computation/guarded_mod8_termination/configuration_frontier|The configuration frontier retains arithmetic wall supply, actual boundary relevance and the missing termination sequence]].
