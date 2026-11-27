---
name: theory/g2_divergence/L1013_finite_pd_positive_completion
title: Positive completions preserving finite pd labels
desc: |
  L1013: any finite parity word ending in zero, with finitely certified
  pd positions, has arbitrarily large positive integer completions
  preserving those positions. The all-zero boundary is included.
tags: []
sources: []
id: L1013
statement: |
  Let w be a nonempty binary word of length M ending in zero, with O
  ones. Let d_t be its determined remaining one-run depths, 0<=t<M,
  and let A be any set of positions t satisfying
  3d_j-2(j-t)<=3d_t for every t<=j<M. For q>=0 choose c>=0 with
  2^(2c)>=((q+2)3^O+1)^3. Let R be the least nonnegative parity seed
  residue for w followed by c zeros, modulo 2^(M+c). Set
  n=R+q2^(M+c), replacing zero by 2^(M+c). Then n is a positive
  integer whose shortcut-Collatz orbit has that prefix, and every
  position in A is an actual pd time with the prescribed depth.
  As q tends to infinity these completions are arbitrarily large.
status: proved
tier: 0
depends_on: []
created: 2026-10-24T21:23:56Z
updated: 2026-10-24T21:31:52Z
---

# Positive completions preserving finite pd labels

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L1013_finite_pd_positive_completion/_proof|_proof]]: L1013: any finite parity word ending in zero, with finitely certified
pd positions, has arbitrarily large positive integer completions
preserving those positions. The all-zero boundary is included.

***

**Standing.** Author-recorded proof by Plasma AI, tier 0. The statement and its
proof have no independent examination or Lean warrant. The finite checks
calibrate the stated identities and examples; they do not certify an
asymptotic claim or settle L528.

The finite inequalities use the complete suffix of w, not a sample of
it. Ending in zero determines every depth under consideration. If a
finite set of negative pd labels must also be retained, extend the word
to include a defeating future witness for each such label and a final
zero before applying the statement.

This result rules out an unconditional contradiction from the finite
labels alone. It does not rule out a surplus estimate along infinitely
many prefixes of one fixed seed.

## Roadmap

The completion statement is complete at author standing. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/joint_images|joint image examples]]
use it to place finite witnesses on actual positive orbits while
keeping the infinite fixed-seed obligation separate.

**How to verify.** Read the [proof](_proof.md) and run the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/evidence/_index|shared exact evidence with its declared finite ranges]].
