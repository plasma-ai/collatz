---
name: theory/models_computation/moving_scale_hubs/L5433_single_height_selected_code
title: "Selected lower entrances at one prescribed height"
desc: "Two sibling outputs supply opposite ternary phases at the same height with bounded integer multiplicity."
id: "L5433"
statement: "Let C0=2^52, B0=18660, c=2^(-46), theta=21/32 and X=(A/2-1)/C0 for dyadic A. If b is fertile positive odd and X>=64b, at least (c/B0)(X/b)^theta distinct actual selected lower endpoints at height A reach b below A/2 in at most 6+ceil(32 log_2 X) odd edges. Selection and the source population are defined in the proof."
status: "proved"
tier: 0
depends_on: ["L5412", "L5432"]
created: "2026-10-27T01:20:00Z"
updated: 2026-10-27T01:22:07Z
---

# Selected lower entrances at one prescribed height

[[theory/models_computation/moving_scale_hubs/_index|..]]

[[theory/models_computation/moving_scale_hubs/L5433_single_height_selected_code/_proof|_proof]]: Two sibling outputs supply opposite ternary phases at the same height with bounded integer multiplicity.

***

The [[theory/models_computation/moving_scale_hubs/L5412_selected_leaf_floor/_index|mantissa covering]]
supplies five possible ternary shifts. Pairing a coded integer with its sibling
makes both residue phases available at the same binary height. The
[[theory/models_computation/moving_scale_hubs/L5432_boxed_floor_mod243/_index|short fertile floor]]
then supplies the counted ordinary inputs. No preliminary compression of
arbitrary integer predecessors is used.

For \(H=2A\), selected starts are \(n\in[A,2A)\) with
\(n=1\pmod4\) and \(3n+1<4A\). Stop their ordinary shortcut paths
on first leaving \([A/2,2A)\), resolving internal cycles. The distinct
lower endpoints form \(S_A^-\subset[A/4,A/2)\). Different elements
have different odd parts, because a factor-two interval has at most one
member of any doubling ray. Multiplicities of starting paths are not
multiplicities in this support.

The complete argument is in [[theory/models_computation/moving_scale_hubs/L5433_single_height_selected_code/_proof|_proof.md]].

## How to verify

The [[research/models_computation/moving_scale_hubs/evidence/_index|shared evidence]] reconstructs the exact finite certificates and counterexamples. From the repository root:

~~~sh
uv run --no-sync python wiki/research/models_computation/moving_scale_hubs/evidence/main.py
~~~

Finite graph checks do not establish an asymptotic upper estimate.

## Roadmap

The argument is author-recorded at tier 0; no independent verification is claimed.
