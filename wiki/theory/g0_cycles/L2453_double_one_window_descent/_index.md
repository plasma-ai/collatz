---
name: theory/g0_cycles/L2453_double_one_window_descent
desc: "A three-state integer fold covers every cyclic P,Q,POOQ parsing and lowers both exits and the ordinary minimum."
tags: []
sources: []
id: L2453
statement: |
  Let P=(1,2), Q=(1,2,2), O=(1), and W=P O O Q. Suppose one
  primitive positive ordinary 3x+1 cycle has a complete cyclic parsing
  into P,Q,W, with n>=1 occurrences of W, odd count K, exponent sum A,
  exit count E and minimum m. A closed integer fold with multiplier 31
  produces a positive ordinary target with the same K,A, exactly E-n
  presented exits, and minimum at most (31m+23)/36<m. Its primitive
  root is nontrivial. In particular this source cannot be least for
  the lexicographic pair (primitive exit count, minimum).
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T22:32:42Z
---

# theory/g0_cycles/L2453_double_one_window_descent

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2453_double_one_window_descent/_proof|_proof]]: Nine complete rows, a one-block cyclic state law, exact exit saving, and a target phase below the source minimum.

[[theory/g0_cycles/L2453_double_one_window_descent/evidence/_index|evidence/]]: Exact complete rows, reset and exit certificates, ordinary inserted paths and minimum controls.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) gives
all nine carry rows and their complete cyclic state assignment. The
[evidence](evidence/_index.md) checks every affine identity, ordinary
inserted vertex, boundary exit and minimum formula.

This is the double-O supplier in the
[[research/g0_cycles/integral_return_folding/finite_memory_folds|complete
return-folding argument]]. Other O-run lengths and mixtures are not
covered. The target is not required to have the source grammar.

## Roadmap

The indicated grammar is complete at author standing. A supplier for
all source grammars, required for L526, remains open.
