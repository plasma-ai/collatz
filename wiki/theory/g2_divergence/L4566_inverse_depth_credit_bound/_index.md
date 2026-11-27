---
name: theory/g2_divergence/L4566_inverse_depth_credit_bound
title: "An inverse-price credit bound for the full depth potential"
desc: "The reciprocal-price bank bounds full-word depth-potential growth with the price maximum explicit."
tags: []
sources: []
id: L4566
statement: |
  For T(x)=(3x+1)/2 on odd x and x/2 on even x, put
  D(x)=max_(s>=0)(3*v2(T^s(x)+1)-2*s).
  Let x_0,...,x_N be a literal positive inverse shortcut word, with
  positive prices lambda_i multiplied by 2 at an even inverse step
  and by 2/3 at an odd inverse step. Put d_i=v2(x_i+1), D_i=D(x_i),
  H=max_(0<=j<=N)lambda_j, a=6/5, R=3/2,
  Phi(D,d)=a^D*(1+R^d)/2 and
  C0=max(R^d_0*a^D_0,R^ceil(12*d_0/5)).
  For every i<=N, (lambda_i/H)^3*Phi(D_i,d_i)
  <=C0*(H*sum_(j=0)^i 1/lambda_j)^(9/10).
  Also sum_(j=0)^N 1/lambda_j < (4*x_0+2)/lambda_0.
  If (x_0+1)/lambda_0<=B, the sum is less than 4B, so
  (lambda_i/H)^3*Phi(D_i,d_i)<=C0*(4*B*H)^(9/10).
  The bound includes all inverse excursions but assumes the word
  and retains H. It supplies neither a branch nor a future depth exit.
status: proved
tier: 0
depends_on: ["L4515", "L4564"]
created: 2026-10-27T01:30:50Z
updated: 2026-10-27T01:47:58Z
---

# An inverse-price credit bound for the full depth potential

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4566_inverse_depth_credit_bound/_proof|_proof]]: Complete author-recorded argument with exact hypotheses and remaining scope.

***

**Standing.** Author-recorded proof by Plasma AI, tier 0. No independent
examination, grade or Lean warrant is asserted. The [complete proof](_proof.md)
establishes the displayed statement at this standing.

**Dependency roles.** [[theory/g2_divergence/L4564_inverse_depth_density/_index|L4564 supplies the potential and full inverse recurrence]]. [[theory/g2_divergence/L4515_inverse_price_telescope/_index|L4515 supplies the positive reciprocal-price telescope]].

**Role and limits.** This repairs accounting after contraction fails. The instantaneous ternary-content factor is not part of the bounded potential.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/excursion_transport/companions/completion_budget/staggered_exits/_index|The staggered-exit sketch]] places the result at its
exact link in the whole-target argument. It does not claim a solution of L528.

## How to verify

Read the proof and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/excursion_transport/companions/completion_budget/staggered_exits/evidence/_index|the exact evidence scope]].
The evidence entry point checks finite instances and explicit inequalities;
the infinite conclusions use the written reductions.

## Roadmap

The displayed statement is complete at author standing. Cofinal ordinary
source availability and actual future shallow-depth exits remain open.
