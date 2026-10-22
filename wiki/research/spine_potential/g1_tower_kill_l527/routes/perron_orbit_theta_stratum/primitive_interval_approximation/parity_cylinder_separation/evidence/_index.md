---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/parity_cylinder_separation/evidence
title: Finite parity-cylinder evidence
desc: |
  Exact exhaustive minima, actual finite trajectories and complete
  bounded-height joins check the parity-cylinder interfaces.
  All witnesses and endpoint qualifications are retained; no
  cofinal estimate follows from these finite computations.
tags: []
sources: []
created: 2026-10-21T17:26:23Z
updated: 2026-10-21T17:26:23Z
---

# Finite parity-cylinder evidence

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/parity_cylinder_separation/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/parity_cylinder_separation/evidence/main.py|main.py]]: ...

***

This is author evidence by Plasma AI for the
[arithmetic-separation sketch](../_index.md), its
[carry-state proof](../carry_states.md), and its
[height-constrained construction](../height_search.md).
The [finite results](../finite_results.md) explain the mathematical
scope and distinguish the raw and refined cylinders.

## Entry point and arithmetic

From the repository root, with the repository's Python environment:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/parity_cylinder_separation/evidence/main.py
```

The default is the full check. The optional `--quick` reduces the
census to M=2,4,8, the global controls to those same scales, and
the height searches to M<=16, and reports that reduced coverage.
The implementation uses Python exact integers, integer modular
inverses and the standard library; its sole shared dependency is
the repository's `tools.Checker` and `evidence_parser` harness.
The local helper is [util/height_search.py](util/height_search.py).
All inputs are resolved relative to the entry point. A failure
exits nonzero, including under `python -O`. The full run normally
finishes within a minute and uses much less than 2 GiB of memory.

## Exact domains and obligations

The full census checks all 263248 pairs (B,b), where
B is in {1,3,5,7}, M is in {2,4,8,16}, and b ranges over all
2^M ordered words. It evaluates the defining polynomial directly,
using a different expression from the recursive construction of
the retained input. For every raw representative it iterates each
individual shortcut step and checks the cleared identity. It
recomputes all ties in all three minima: raw, terminal odd, and
next exact depth d+1. It also checks the ternary carry valuation,
bounded normalized carry, and 2^M distinct terminal residues
modulo D^M. The B=D one-bit control checks the excluded boundary
of that distinctness statement. These are finite controls for the
proof, not a computational proof of its all-length quantifier.

The 64 global controls cover four scales, four denominators, two
choice patterns and both signs. Direct shortcut iteration checks
the exact global run depths, bit/gap convention, plateau endpoints,
fixed-denominator identity, literal y rather than y+1, and signed
height bound. The checker does not infer their parity from the
cleared hop law. It also detects a reversed bit/gap convention.

The 28 bounded-height domains have n=1,...,7, B=1,3,5,7 and
H=2^(floor(25M/8)). The checker reconstructs every cyclic interval
query and every signed prefix hit; it does not trust a stored
zero-survivor count. Every forced failure is checked again using
individual shortcut steps and the actual next run depth and gap.
Both the full M-run target and J=ceil(4M/a) have no survivors.
At the census scales the join is checked at the exact minimum
height and one below it, where it must recover all minimizers and
then no word, respectively.

## Retained inputs and their provenance

- [cylinder_minima.json](assets/cylinder_minima.json) contains the
  complete minima and all ties from a recursive affine enumeration.
  Each witness includes its exact polynomial, modulus, residue,
  centered numerator, all anchor numerators and terminal depth.
  The entry point recomputes the minima over the full declared domain.
- [global_controls.json](assets/global_controls.json) contains
  finite rational seeds constructed by solving their full parity
  congruences, then taking positive and negative representatives
  coprime to the fixed odd denominator. The input is the exact
  seed, choice pattern, scale, sign and parity length. Its role is
  to test actual trajectories starting before the selected plateau.
- [height_search.json](assets/height_search.json) contains all
  interval-join hits and their forced-continuation results. These
  are reconstructed in full, with the arithmetic obligations checked
  separately against direct shortcut iteration. Their completeness
  rests on the proved interval-join specification, not on a search
  timeout or a probabilistic optimizer.

All three inputs are finite generated arithmetic data of Plasma AI.
No private input, external source file, binary dependency, cached
success output or omitted discovery artifact is needed to check them.

## Limits and verification standing

The default check is exact and exhaustive on its declared finite
domains. Neither mode proves a cofinal fixed-B separation estimate,
an infinite parity realization, irrationality, or any conclusion for
general DIV*/TENDING. Raw witnesses have only their finite parity
prefix; the refined endpoints still do not supply an infinite
future or one fixed global seed across scales. The structural
arguments remain author-recorded and are not independently reviewed
or formalized. No verification tier is awarded by this program.
