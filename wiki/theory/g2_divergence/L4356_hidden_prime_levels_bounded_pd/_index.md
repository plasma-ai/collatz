---
name: theory/g2_divergence/L4356_hidden_prime_levels_bounded_pd
title: "Unbounded hidden ternary levels at formal depth two"
desc: "Formal expanding tapes with cofinal depth-two present-dominated starts can hide arbitrarily many ternary levels in backward odd-tick deposits."
tags: []
sources: []
id: L4356
statement: |
  For every a>=1 there is an aperiodic formal shortcut tape with
  cofinal present-dominated starts of odd-run depth two, every stage
  having multiplier greater than one, and every nonzero even gap equal
  to G=2*3^(a-1). Its nonzero backward odd-tick deposit 2^(G+1)-2
  has exact 3-adic valuation a. At ends which are odd positions, every
  gamma entry in the raw backward constraint matrix is divisible by
  3^a; its first zero row forces mu divisible by 3^a. Thus no raw next
  defect is a ternary unit. In every ordinary integer realization of a
  finite prefix, after a preceding odd ticks the odd-position z=x+1
  values are divisible by 3^a. No normalization depth bounded only by
  the formal shallow bound V=2 can expose a unit gamma deposit.
  This is a formal-tape obstruction, not an infinite positive-integer orbit.
status: proved
tier: 0
depends_on: [L4355]
created: 2026-10-26T16:20:00Z
updated: 2026-10-26T16:36:48Z
---

# Unbounded hidden ternary levels at formal depth two

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4356_hidden_prime_levels_bounded_pd/_proof|_proof]]: Formal expanding tapes with cofinal depth-two present-dominated starts can hide arbitrarily many ternary levels in backward odd-tick deposits.

***

**Standing.** Author-recorded proof, tier 0. No independent examination or
Lean warrant is claimed. The whole L528 statement remains open.

The [proof](_proof.md) establishes the proposition and its scope.

The dependency [[theory/g2_divergence/L4355_prime_tick_integral_transport/_index|L4355 supplies the backward row and its integrality hypothesis]].

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/_index|weighted-completion sketch records the role of this result and the remaining selected-height gap]].

**How to verify.** Read the proof. Run
`uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/main.py`
from the repository root. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/_index|evidence page specifies the finite inputs and controls]];
the infinite assertions depend on the written proof.

## Roadmap

The stated proposition is proved at author standing. It supplies no uniform
selected-height bound on a hypothetical divergent positive H2 orbit.
