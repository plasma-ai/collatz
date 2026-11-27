---
name: theory/g1_tower/L11765_cofinal_trace_fiber_price
desc: "The cofinal complete price of the two prescribed trace top fibers remains open."
tags: []
sources: []
id: L11765
statement: |
  For cofinally many k>=3 in the prescribed central one-flip trace family,
  pi_h(K_h)=P_2, and both fibers over (1,1),(0,2) have
  log2(1+||v_i,perp||+nu(w_i,K_(h-1)))=o(k(4^k-1)), where the metric
  includes all coefficients of both pair components and nu is the full
  dual phase supremum. The cofinal sequence must be common to all three
  assertions. This is a sufficient strengthening of calibrated separation;
  ordinary-positive-integer H1 acquisition is a distinct open implication.
status: open
depends_on: [L11764]
created: 2026-10-29T15:45:00Z
updated: 2026-10-29T16:01:14Z
---

# theory/g1_tower/L11765_cofinal_trace_fiber_price

[[theory/g1_tower/_index|..]]

***

**Standing.** Open. This is a sufficient strengthening of calibrated root separation, with no converse established.

**Dependency roles.** [[theory/g1_tower/L11764_fixed_top_contact_supplier/_index|L11764 identifies precisely why these three source-specific estimates suffice]].

**How to verify.** Read the [[research/spine_potential/g1_tower_kill_l527/trace_contact_balance/boundary_fibers/argument|conditional sketch and its exact open inputs]].
The evidence command is `uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/trace_contact_balance/boundary_fibers/evidence/main.py`,
run from the repository root. A finite check establishes no cofinal estimate.

## Roadmap

The [[research/spine_potential/g1_tower_kill_l527/trace_contact_balance/boundary_fibers/argument|boundary-fiber argument]] states the consequence for
[[theory/g1_tower/L11749_cofinal_trace_root_separation/_index|the calibrated separation target]] and keeps ordinary-positive-integer
H1 acquisition separate. The cofinal top image, real-lift size and phase estimate are all unproved.
