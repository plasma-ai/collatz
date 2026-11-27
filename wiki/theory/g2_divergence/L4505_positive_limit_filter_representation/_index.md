---
name: theory/g2_divergence/L4505_positive_limit_filter_representation
title: "Bounded-coefficient representation with a positive limiting slope"
desc: "Bounded-coefficient representation with a positive limiting slope."
tags: []
sources: []
id: L4505
statement: |
  Put p=243,q=128,r=p/q. For 0<rho<1 and every D>=1 there is an
  integer polynomial gamma of degree at most D with gamma(1)=0,
  coefficients bounded in absolute value by 270, and
  |gamma(r)-rho|<=115/(2q^D). If x_t is a positive ordinary paired
  input with qx_{t+1}=px_t+251+36epsilon_t and y_t is an already
  existing positive ordinary shortcut orbit with five odd steps per
  seven-step block, write x_t=C_x r^t+b_t and y_t=C_y r^t+b'_t.
  If 0<C_y/C_x<1, the polynomials for rho=C_y/C_x give integer errors
  E_t=gamma_{D(t)}(S)x_t-y_t satisfying
  |E_t|<=115 C_x r^t/(2q^{D(t)})+4860(D(t)+1)/115+844/115.
  In particular D(t)>=max(1,ceil(log_q(C_x r^t))) gives errors
  O(D(t)+1). This is a representation of an existing output, not
  an existence or selection theorem for that output.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T14:56:58Z
updated: 2026-10-26T14:56:58Z
---

# Bounded-coefficient representation with a positive limiting slope

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4505_positive_limit_filter_representation/_proof|_proof]]: Exact argument and scope of L4505.

***

**Standing.** Author-recorded proof, tier 0, by Plasma AI.
No independent examination or Lean warrant is claimed. The exact statement is
in the frontmatter; the [proof](_proof.md) supplies its argument.

**Role.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/_index|The original-source descent sketch]] explains how this
result bears on L528 and states the remaining coverage gap. This claim does
not settle L528.

## Roadmap

The stated result is complete at author standing. Its restrictions and the
next mathematical obligation are given in the argument and the linked sketch.

## How to verify

Read the argument and the [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/evidence/_index|shared executable evidence and its finite scope]].
From the repository root, run:

~~~sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/evidence/main.py
~~~
