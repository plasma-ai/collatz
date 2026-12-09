---
name: theory/g2_divergence/L4550_positive_bank_divergence_transport
title: "Positive-bank comparison from bounded odd-count discrepancy"
desc: "Positive-bank comparison from bounded odd-count discrepancy."
tags: []
sources: []
id: L4550
statement: |
  For a positive real ternary shortcut branch history x_t with prescribed bits,
  P_t=3^O_t/2^t satisfies 4x_t+1=P_t(4x_0+1+sum_(i<t)1/P_i).
  For two such histories x,y with |O_y(t)-O_x(t)|<=C for every t,
  put K=3^C, A=4x_0+1 and B=4y_0+1. Then
  K^(-2) min(1,B/A)(4x_t+1)<=4y_t+1<=K^2 max(1,B/A)(4x_t+1).
  In particular x_t tends to positive infinity if and only if y_t does.
  Neither convergence of the inverse series nor actual parity of the real
  branch histories is assumed. The conclusion applies to ordinary positive
  integer shortcut orbits as a special case.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T18:40:00Z
updated: 2026-12-09T08:08:24Z
---

# Positive-bank comparison from bounded odd-count discrepancy

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4550_positive_bank_divergence_transport/_proof|_proof]]: Exact argument and limitations of L4550.

***

**Standing.** Author-recorded proof, tier 0, by Plasma AI. No independent
examination or Lean warrant is claimed. The exact statement is in the
frontmatter and the [proof](_proof.md) supplies the argument.

**Role.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/excursion_transport/_index|The excursion and transfer sketch]] states how this result
acts on L528 and the exact remaining source-coverage gap. It does not prove L528.

## How to verify

Read the proof and the [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/excursion_transport/evidence/_index|shared evidence scope]]. From the repository root, run:

~~~sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/excursion_transport/evidence/main.py
~~~

The executable checks finite identities and literal finite histories. The
written argument carries the infinite conditional conclusion.

## Roadmap

The stated positive-bank divergence comparison is closed at author standing (tier 0; no independent review or Lean formalization). Closing the source-coverage gap in [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/excursion_transport/_index|the excursion-transport sketch]] remains open.
