---
name: theory/g0_cycles/L2826_nonanalytic_state_bridge
desc: "A finite collection of power state maps gives literal forward and inverse rows between two supplied integer cycles, even at different return densities."
tags: []
sources: []
id: L2826
statement: |
  Let two specified odd integer cycles at the same odd multiplier
  m>=3 and odd forcing d have source counts (K,A), target counts
  (k,B), with 1<=k<=K and positive return multipliers
  Ls=m^K/2^A, Lt=m^k/2^B both below 1 or both above 1. Put
  gamma=ln(Lt)/ln(Ls)>0. There is a K-state transducer that emits
  one target traversal per source traversal, and bijective real state
  maps H_j(x)=Y_floor(jk/K)+c_j sign(x-X_j)|x-X_j|^gamma,
  c_j>0, satisfying every affine branch identity and its inverse.
  They take every specified source integer phase to its specified
  target integer phase at unchanged forcing. The inverse retains the
  state and source word. There is no assertion of integrality away
  from the specified orbit. Both cycles are inputs; no target selector
  is supplied. Nonconstancy, positivity and lower original actual
  primitive rank must be checked separately. For the forcing-251 pair
  in L2822 no nonconstant finite-order analytic return germ can
  intertwine positive numbers of source and target traversals, while
  the state-power construction does so.
status: proved
tier: 0
depends_on: [L2822]
created: 2026-10-28T23:34:10Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/L2826_nonanalytic_state_bridge

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2826_nonanalytic_state_bridge/_proof|_proof]]: A finite collection of power state maps gives literal forward and inverse rows between two supplied integer cycles, even at different return densities.

***

**Standing.** Author-recorded proof, tier 0. No independent examination
or Lean warrant is claimed.

The [[theory/g0_cycles/L2826_nonanalytic_state_bridge/_proof|proof gives the exact reduction and scope]].
The [[research/g0_cycles/nonaffine_words/source_constraints/evidence/_index|shared executable evidence checks its finite inputs and literal controls]].
The [[research/g0_cycles/nonaffine_words/source_constraints/_index|whole-source sketch keeps ordinary coverage open]].

## Roadmap

The stated finite power-map state bridge is closed at author standing (tier 0; no independent review or Lean formalization). Obtaining a source-forced target supplier for arbitrary ordinary cycles in [[research/g0_cycles/nonaffine_words/source_constraints/_index|the whole-source sketch]] remains open.
