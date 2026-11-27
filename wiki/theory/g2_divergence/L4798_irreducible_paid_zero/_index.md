---
name: theory/g2_divergence/L4798_irreducible_paid_zero
title: "A paid irreducible polynomial with zero source value"
desc: "A complete-digit source admits a formally irreducible quadratic of contact order 48 whose fully priced original evaluation is zero."
tags: []
sources: []
id: L4798
statement: |
  Let y_0=1, e_n the residue of y_n modulo 2, and
  2y_(n+1)=3y_n+e_n. Set F(X)=sum_(n>=0)e_n X^n.
  There exists P=A(X)+B(X)Y+C(X)Y^2 in Z[X,Y], deg_X P=16,
  irreducible over Q[X,Y], with ord_X P(X,F(X))=48,
  3^16 P(2/3,-3)=0, and
  3^16 (||A||_1+3||B||_1+9||C||_1)=1110131887869 < 2^48.
  3^16 P(2/3,Y)=(Y+3)(15605120Y-29131819), and the surviving
  cofactor at Y=-3 is odd. Thus formal irreducibility and the full strict
  coefficient price do not imply a nonzero original-source value.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T20:30:00Z
updated: 2026-10-28T20:37:26Z
---

# A paid irreducible polynomial with zero source value

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4798_irreducible_paid_zero/_proof|_proof]]: Complete author proof of L4798, with its exact scope and integrality requirements.

***

**Standing.** Complete author argument by Plasma AI, tier 0. No independent review or
Lean warrant is claimed. The [proof](_proof.md) supplies the deductions.

**Research role.** The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/degree_filtration|degree-filtered construction]]
uses this intermediate result while retaining its original-source height gap.
Neither GE_bin nor L528 is settled.

**How to verify.** Read the full proof. The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/evidence/filtered/_index|finite exact evidence]]
checks the retained instances and counterexamples; it is not an infinite
coefficient-height theorem.

## Roadmap

The explicit counterexample is closed at author standing. A bound in the
actual point-evaluation quotient remains an open replacement construction.
