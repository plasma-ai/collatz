[cut]

statement: |
  No tuple satisfying every hypothesis of L5327 with F+T irreducible has a common invariant real subspace V containing u>0 on which F,T,B0 restrict invertibly. Consequently no such irreducible tuple has both digit matrices invertible, or all three carry matrices invertible, or either digit matrix of rank one. Hence any possible irreducible tuple has dimension at least three, both digit ranks at least two, at least one singular digit and at least one singular carry, and no positive invertible core.


[cut]

## Hypotheses and proof organization

All initial, terminal and row-growth assumptions are those of
[[theory/models_computation/weak_proper_interpretations/L5327_carry_comparison_criterion/_index|the finite criterion]]. Irreducibility forces exact carry
equalities by [[theory/models_computation/weak_proper_interpretations/L5328_carry_slack_rigidity/_index|the slack-sum theorem]]. The proof uses
[[theory/models_computation/weak_proper_interpretations/L5329_invertible_carry_normal_form/_index|the power-conjugacy normal form]], deriving a finite-phase
polynomial profile rather than assuming one from weak orientation.

The complete arguments are in [[theory/models_computation/weak_proper_interpretations/L5330_positive_core_carry_obstruction/_proof|the proof page]]:
the profile obstruction, stable-image reductions, and the two rank-one cases.
They use actual finite odd prefixes of positive integers, with a fresh
starting integer for each prescribed prefix length. No divergent orbit is
constructed or assumed.

## Scope and next boundary

The common subspace must contain a strictly positive vector and all five
matrices must preserve it. Replacing this hypothesis by mere singularity
or irreducibility is invalid: [[theory/models_computation/weak_proper_interpretations/L5332_no_core_carry_counterexample/_index|the moving-image counterexample]]
has exact carries, positive digits and strict row growth but no nonzero
invertible common subspace. It is not a full certificate.

The result leaves higher-dimensional singular moving-image models and
jointly reducible models open. It does not exclude signed matrices,
quadratic readouts or arbitrary finitely described joint cones. In
particular it is not a proof that every finite interpretation fails.




[cut]
