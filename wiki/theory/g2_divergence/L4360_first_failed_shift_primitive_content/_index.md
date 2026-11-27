---
name: theory/g2_divergence/L4360_first_failed_shift_primitive_content
title: "Complete content at a first failed shift"
desc: "The first failure of a seed-zero relation has an exact affine image and gcd; source-zero firing loses every precision bit, and the basic triangle estimate loses all earlier zero columns."
tags: []
sources: []
id: L4360
statement: |
  Let integer aligned forms obey q N_(s+1)=P_s N_s+delta_s,
  where q is a power of two, P_s=p^(Omega_(s+1)-Omega_s), p is odd,
  Omega_0=0, and F_s(Z)=q^(T+s)N_s(Z)=A_s Z+B_s has integer
  coefficients. Suppose z_0 is one integer seed, F_0(z_0)=0,
  delta_s=0 for s<j, and delta_j is nonzero. Then q divides delta_j,
  N_(j+1)(z_0)=delta_j/q,
  F_(j+1)=p^Omega_(j+1) F_0+q^(T+j)delta_j, and
  gcd(A_(j+1),B_(j+1))
  =gcd(p^Omega_(j+1) A_0,q^(T+j)delta_j).
  Its odd part divides the odd part of delta_j. If F_0 is the zero
  polynomial, the primitive pair at first failure is (0,1) or (0,-1)
  and its surplus is zero. For the ternary adaptive normalization,
  |A_0|+|B_0|<=2^T W_0 and Omega_s<s log_3 2+1 imply
  |A_(j+1)|+|B_(j+1)|<=2^(T+j)(6W_0+|delta_j|).
  The surplus lower bound furnished by this particular triangle
  estimate is v_2(delta_j)-log_2(6W_0+|delta_j|)+log_2 h<=0,
  strictly negative when W_0>0, where h is the odd content.
  This is not an upper bound on the actual primitive surplus.
status: proved
standing: stale
tier: 0
depends_on: [L4358]
created: 2026-10-26T16:20:00Z
updated: 2026-10-31T20:26:15Z
---

# Complete content at a first failed shift

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4360_first_failed_shift_primitive_content/_proof|_proof]]: The first failure of a seed-zero relation has an exact affine image and gcd; source-zero firing loses every precision bit, and the basic triangle estimate loses all earlier zero columns.

***

**Standing.** Author-recorded proof, tier 0, stale. No independent examination or
Lean warrant is claimed. The whole L528 statement remains open.
It is stale because it rests on
[[theory/g2_divergence/L4358_adaptive_residue_normalization/_index|L4358, which is refuted as stated]];
only an independent re-verification of the whole card lifts the mark.

The [proof](_proof.md) establishes the proposition and its scope.

The dependency [[theory/g2_divergence/L4358_adaptive_residue_normalization/_index|L4358 supplies the adaptive clock and full-source weight bounds]], which its refutation as stated leaves standing.

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/_index|weighted-completion sketch records the role of this result and the remaining selected-height gap]].

**How to verify.** Read the proof. Run
`uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/main.py`
from the repository root. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/_index|evidence page specifies the finite inputs and controls]];
the infinite assertions depend on the written proof.

## Roadmap

The stated proposition is proved at author standing. It supplies no uniform
selected-height bound on a hypothetical divergent positive H2 orbit.

Lifting the stale mark needs an independent re-verification of the whole
card, with L4358's clauses taken from
[[theory/g2_divergence/L13250_divergent_adaptive_residue_normalization/_index|L13250, which states them with their divergence hypotheses]].
