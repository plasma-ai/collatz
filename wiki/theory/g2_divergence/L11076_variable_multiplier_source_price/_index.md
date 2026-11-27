---
name: theory/g2_divergence/L11076_variable_multiplier_source_price
title: "Variable-multiplier contact and an ordinary-source finite price"
desc: "Exact author result with a complete argument and its source-price scope."
tags: []
sources: []
id: L11076
statement: |
  Let 2*y_(t+1)=A_t*y_t+epsilon_t be one ordinary positive path,
  A_t in {1,g}, g>=3 odd and epsilon_t=sign*1_(A_t=g), sign in {-1,1}.
  For integers h,K>=0, beta in Z^(h+1), n=h+1, t_i=n-i, w_(0,i)=1 and
  w_(j+1,i)=(g/A_(t_i+j))*w_(j,i), define S_j and D_j as in the proof.
  Then 2*S_(j+1)=g*S_j+D_j. K zero contacts imply the integer charge
  u=S_0/2^K=S_K/g^K. The next defect image on the source-zero lattice
  is even, also after full odd row-content division. With O(t) the odd
  count before t, X_t=2^t*y_t/g^O(t), v_i=2^i*g^O(t_i),
  q=sum beta_i*v_i, and m,d the midpoint and half-width of the actual
  X_(t_i+K), the full finite price
  (abs(m*q)+d*sum abs(beta_i)*v_i)/2^(h+K+1) is at least abs(u).
status: proved
tier: 0
depends_on: ["L11072"]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T03:44:45Z
---

# Variable-multiplier contact and an ordinary-source finite price

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L11076_variable_multiplier_source_price/_proof|_proof]]: Complete author argument with its hypotheses, contents and scope.

***

**Standing.** Complete author argument by Plasma AI, tier 0. No independent review or Lean warrant is claimed.

**Dependency roles.** [[theory/g2_divergence/L11072_joint_source_class_extension/_index|L11072 supplies the intrinsic extension and rank branches]].

**How to verify.** Read the [complete argument](_proof.md). The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/weighted_content/source_classes/evidence/_index|exact finite evidence]] checks the stated constructions and witnesses. Finite checks do not certify an infinite source-selection theorem.

**Research role.** The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/weighted_content/source_classes/_index|source-class price sketch]] retains the same-source quantitative gap, all three literal exclusions and unrestricted H2 coverage.

## Roadmap

The stated result is closed at author standing. The consuming sketch records the separate unresolved supplier.
