---
name: theory/g2_divergence/L8790_formal_floor_paid_bank
title: "A whole formal floor does not supply a paid bank member"
desc: "A whole formal floor does not supply a paid bank member."
tags: []
sources: []
id: L8790
statement: |
  For formal 3x+1 branch dynamics with initial label 63 and zero-indexed odd
  clocks p_k=floor(log_2(25*3^k/(k+5)^2)), the entire trajectory stays at least
  63, tends to infinity, has odd runs of length at most eight, and has normalized
  height limit strictly between 63 and 65. Every ordinary paid source
  m=1,...,62 has finite whole-clock drawdown at most three and erased-gap
  adjacent-run guard at most six against that formal input, but infinite total
  positive signed-edit charge. The prescribed input is not a literal ordinary
  orbit: its first parity mismatch is at clock seven.
status: proved
tier: 0
depends_on: ["L8787"]
created: 2026-10-28T17:30:00Z
updated: 2026-10-28T17:42:41Z
---

# A whole formal floor does not supply a paid bank member

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L8790_formal_floor_paid_bank/_proof|_proof]]: Argument, hypotheses and limits at author standing.

***

**Standing.** Author-recorded by Plasma AI, tier 0. No independent
review or formal verification is claimed. This is a scoped intermediate
result; L528 and GE_bin remain open.

**Dependency role.** [[theory/g2_divergence/L8787_formal_growth_infinite_edit_charge/_index|L8787 supplies the exact formal clock increments and bounded-run estimate]].

## How to verify

Read the [argument](_proof.md). The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/paid_bank_selection/evidence/_index|shared exact
evidence]] reconstructs the finite controls and calibrations. Its finite
success is not a substitute for the infinite argument.

## Roadmap

There is no remaining gap in this scoped statement at its recorded author
standing. The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/paid_bank_selection/_index|original-payment sketch]] keeps the unproved
whole-future supplier and the permitted repairs separate.
