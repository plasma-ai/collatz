---
name: theory/g2_divergence/L4703_odd_denominator_cone_lifting
title: Odd-denominator lifting in a rational cone face
desc: A fixed integer image with a real relative-interior cone preimage and an odd-denominator arithmetic preimage lifts to an integral cone vector with only an odd image multiplier.
tags: []
sources: []
id: L4703
statement: >-
  Let K be a lattice in a finite-dimensional real vector space,
  let F be a rational polyhedral cone in K tensor R, and put
  K_F=K intersect span_R(F). Let Phi:K_F -> Z^m be an integer
  linear map, let w belong to Z^m, and let h be a real linear
  functional. Suppose there is q_* in relint(F) with Phi(q_*)=w
  and h(q_*)>0, and suppose w belongs to
  Phi(K_F) tensor Z_(2), where Z_(2) is the ring of rational numbers
  with odd denominator. Then there exist q in K_F intersect relint(F)
  and a positive odd integer d with Phi(q)=d w and h(q)>0.
  In particular, if m=2, w is primitive, and every image Phi(v)=(A,B)
  gives A n+B in 2^M Z_2 at one fixed integer n, then the primitive
  image w of q retains binary precision at least M.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T11:58:05Z
updated: 2026-10-27T11:58:05Z
---

# Odd-denominator lifting in a rational cone face

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4703_odd_denominator_cone_lifting/_proof|_proof]]: Approximation only in the integral image nullspace preserves the target pair; relative interior permits odd denominator clearing without a binary precision loss.

***

**Standing.** Complete author-recorded proof by Plasma AI, tier 0.
The [proof](_proof.md) is an elementary approximation in the exact
image nullspace. It asserts no bound on the size of q.

**Scope.** Both preimage hypotheses concern the same fixed image w
and the same face. Real cone feasibility alone, or lattice saturation
alone, does not imply the other hypothesis or supply a small w.

**Area frame.** The
[[theory/g2_divergence/_index|g2 divergence chapter]]
frames the integer-source application. Together with
[[theory/g2_divergence/L4701_finite_abel_carry_certificate/_index|L4701's finite positivity and binary certificate]],
this lemma removes a separate bound on polynomial preimage height
from the
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/integral_cone|projected-cone route]].
L4701 is an application, not a premise of the abstract lifting theorem.

**How to verify.** Read the explicit odd-grid construction and the
precision argument. The
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/evidence/_index|shared exact evidence]]
reconstructs seven finite lifts from retained input images and checks
their face equalities, cone inequalities, original-source pullbacks
and all binary losses. It does not search for an infinite supply.

## Roadmap

The conditional lifting statement is established at author standing.
Actual ternary H2 and divergence have not been shown to supply small
primitive images meeting its hypotheses with unbounded surplus.
