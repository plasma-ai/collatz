---
name: theory/models_computation/L5118_subunit_logarithmic_rebate_failure
title: "L5118: subunit logarithmic rebates fail"
desc: "Odd-step counts before any descent exceed the original binary height plus every fixed logarithmic correction with coefficient below one."
tags: []
sources: []
id: L5118
statement: >-
  For the shortcut Collatz map T on positive integers and for every
  real gamma<1 and real K, there exist an integer N>=603 and a
  finite T-orbit prefix from N, with H odd steps, such that every
  value in the prefix is at least N and both
  H>log2(N)+gamma*log2(H+1)+K and
  H>log2(N)+gamma*log2(log2(N))+K.
status: proved
tier: 0
depends_on: [L5117]
created: 2026-10-26T13:05:14Z
updated: 2026-10-26T13:28:19Z
---

# L5118: subunit logarithmic rebates fail

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5118_subunit_logarithmic_rebate_failure/_proof|_proof]]: Quantitative literal-tail installation gives unbounded excess over each logarithmic rebate with coefficient below one.

***

The [proof](_proof.md) produces finite positive integer prefixes with
no descent below their source. It refutes the two stated universal
height bounds with coefficient one on log2 N and coefficient less
than one on the additional logarithm.

**Dependency roles.**
[[theory/models_computation/L5117_literal_unpaid_packets/_index|L5117 supplies the literal finite-tail installation and its quantitative exponent bound]],
including one ordinary positive source for each complete prefix.

The conclusion does not cover coefficient gamma>=1, a larger
coefficient of log2 N, or an arbitrary source-dependent bound. The
sources may grow with the prescribed finite prefix. In particular
this is no divergent orbit or counterexample to the conjecture.
The
[[research/models_computation/exact_invariants_and_burst_ranks/rational_shadows/_index|rational-shadow argument records the unrestricted cumulative budget that remains open]];
the theorem excludes only these proposed quantitative suppliers.

## Verification

The proof is author-recorded, tier 0, with L5117 consumed at its
author-recorded standing. No independent mathematical verification
or external theorem is claimed.

From the repository root:

    uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/rational_shadows/evidence/main.py

The
[[research/models_computation/exact_invariants_and_burst_ranks/rational_shadows/evidence/_index|shared exact evidence checks the finite installation certificates used by the construction]].
The universal logarithmic inequalities are proved symbolically;
finite numerical estimates of logarithms are not their warrant.

## Roadmap

Both stated obstructions are proved at author standing. They leave
coefficient-one corrections with an arbitrary added constant and
general word-dependent source budgets outside their scope.
