---
name: theory/g0_cycles/L2552_crossing_bound_ordinary_descent
desc: "A crossing correction strictly below twelve gives ordinary maximum descent without a bound on carry span."
tags: []
sources: []
id: L2552
statement: |
  Let w be a primitive positive exponent word of length K and sum A
  for a nontrivial positive ordinary accelerated 3x+1 cycle x. Let v
  be a positive exponent word with the same length and sum whose
  literal cycle y is positive and ordinary. Extend the prefixes S,H
  by increment A every K steps. Suppose B_t>=0 are rational and not
  all zero, 0<=t<K, and periodic integer carries c_j make
  sigma(j)=j-c_j bijective modulo K and
  sum_t B_t 2^S(j-t)=3^c_j 2^H(sigma(j)).
  Define E_j=y_sigma(j)-sum_t B_t 2^S(j-t)x_(j-t)/
  (sum_t B_t 2^S(j-t)); equivalently E_j is the finite crossing
  correction of L2542. If E_j<12 for every j and v is not a cyclic
  rotation of w, then max(y)<max(x), and original primitive rank
  (odd period, maximum) strictly decreases. There is no restriction
  on carry span, gcd(K,A), or individual coefficient denominators.
  Actual target ordinarity is a hypothesis.
status: proved
tier: 0
depends_on: [L2542]
created: 2026-10-28T00:05:24Z
updated: 2026-10-28T00:05:24Z
---

# theory/g0_cycles/L2552_crossing_bound_ordinary_descent

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2552_crossing_bound_ordinary_descent/_proof|_proof]]: The convex source bound and residue five modulo twelve leave no larger ordinary target maximum.

***

**Standing.** Author-recorded proof, tier 0. The [_proof.md](_proof.md)
uses actual integer maximum spacing and unit forcing. No ordinary-source
selection theorem or independent acceptance is claimed.

**Dependency role.**
[[theory/g0_cycles/L2542_joint_source_projection_transport/_index|The joint projection identity supplies a convex average of source phases plus the crossing correction]].
The criterion replaces a bound on carry span by a direct bound on that
correction. It does not assert that span nine implies E<12; the
[[theory/g0_cycles/L2545_small_carry_ordinary_descent/_index|span-nine theorem uses additional maximum-residue exclusions]].

**Verification.** From the repository root run
`uv run --no-sync python -O wiki/research/g0_cycles/higher_support_literal_descent/source_lattices/evidence/main.py --only lifts`.
The finite checks replay literal certificates with span above nine and
E<12, and a rational and an ordinary offset-101 counterexample to removing
the hypotheses. The universal implication has the written proof.

## Roadmap

The conditional rank implication is complete at author standing.
[[research/g0_cycles/higher_support_literal_descent/source_lattices/complete_laps|Complete-lap lifts and actual affine repair]]
give finite constructions in its numerical crossing range. Supplying a
changed ordinary target in that range from every least ordinary source
remains open.
