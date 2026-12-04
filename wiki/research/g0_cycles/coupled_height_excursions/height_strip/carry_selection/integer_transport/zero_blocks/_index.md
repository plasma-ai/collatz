---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/zero_blocks
desc: "Full-U height divisibility and exact zero-block carries refine local operations while compatible ordinary-source target selection remains open."
tags: []
sources: []
created: 2026-10-28T02:55:36Z
updated: 2026-10-28T03:01:05Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/zero_blocks

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/_index|..]]

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/zero_blocks/bridge_estimate|bridge_estimate]]: A quantitative special case of the held ordinary zero-height return theorem, with its exact failure of unrestricted extension.

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/zero_blocks/carry_lattice|carry_lattice]]: The surviving compressed carry construction, its exact source premises, and the unresolved compatibility at nonzero heights.

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/zero_blocks/evidence/_index|evidence/]]: Exact replay of the height divisor, local carry transfer, crossing failure and proximity counterexample.

***

The target is a legal periodic half word q with D|N(q), supplied
by one globally least primitive positive ordinary unit cycle with
totals (2t,2a) and nonconstant absolute half height. Both complete
conductors and all inverse phases belong to that same source.
The consumer gives a positive ordinary nonfixed cycle of primitive
period at most t. The remaining gap is compatible selection.

## Argument and standings

1. The source has D*S=N(0)+N(H), M*U=g(s), periodic S and
   antiperiodic U. The [[theory/g0_cycles/L2691_modular_transport_conductor/_index|conductor calculation]] identifies the ordinary membership conditions.
   This encoding is held; its equivalence to physical integrality
   does not prohibit using its structure in a contradiction proof.
2. [[theory/g0_cycles/L2711_full_u_height_divisor/_index|The height-divisor lemma]] forces
   (2^g-1)/gcd(2^g-1,M) to divide every U and gives a crossing
   restriction. It conditionally excludes a two-height class. The
   two retained mixed-height words show why this is not general
   full-U exclusion. All 2538 retained source rows have g=1,
   so this divisor adds no restriction on those rows.
3. [[theory/g0_cycles/L2712_crossing_amplitude_descent/_index|The local amplitude supplier is false]]:
   a literal unit path crosses at U=7 and then U=-9, with a
   nonclosing S reset. Its zero block multiplies the odd part by nine.
4. [[theory/g0_cycles/L2713_zero_block_carry_transfer/_index|Exact zero compression]] retains
   the complete integer carry lattice and a terminal valuation
   exclusion. Nonzero remainders can survive zero blocks, and a
   vanishing remainder can become nonzero at the next edge.
   This is an exact operation, not target supply.
5. The [quantitative bridge estimate](bridge_estimate.md) retains S
   and recovers a special case of
   [[theory/g0_cycles/L2106_integer_zero_height_return/_index|the held ordinary return theorem]].
   Earlier negative heights defeat its unrestricted local extension.
6. [[theory/g0_cycles/L2714_proximity_signed_return_supplier/_index|The proximity return supplier is false]]
   even with full U and size. The exact bound M|U|<DS remains
   a necessary condition, not a signed-state recurrence theorem.
7. **Open:** select the local carries and intervening legal powers
   simultaneously on one ordinary source with the original t seam,
   or force the strict arbitrary cyclic-cut inequality. Global
   leastness has not supplied either missing input. No whole-target
   proof, refutation, general barrier or keystone is asserted.

The [carry analysis](carry_lattice.md) states the exact surviving
construction and its missing input. The [evidence](evidence/_index.md)
replays every retained witness and distinguishes complete finite
graphs from rational examples and ordinary local paths.

## Two-height corner test

For H_i in {0,H}, put K=2^H-1, A=N(0) and
B=sum_(H_i=H)c_i. Then F=2A+KB and N(H)=A+KB.
Under D|F, either corner is a target exactly when D|KB.
Coprimality supplies no such divisibility. The denominator-11
word (1,1,2,2,1,1,3,3) gives D=47, K=1, A=89, B=57,
F=235 and corner residues 42 and 5. It has ordinary S and
nonordinary U. The height divisor uses complete U instead of
making this false corner inference.

## Exact finite graph scope

Keeping every edge of the signed integer graph with heights
{-H,0,H}, the full seed-reachable graphs for H=3,...,10 have
4,3,37,18,167,135,431,518 vertices and no path from a crossing
seed to its antipode. Any full-U source in one of these alphabets
would supply that path, so these are finite scoped exclusions.
They say nothing about arbitrary H. The already retained
[[theory/g0_cycles/L2002_height_31_walk_classification/_index|height-31 return]] prevents
turning small-alphabet failure into a universal graph prohibition.

The mixed-height words have gcd two with maximum six and gcd three
with maximum nine. They are exact primitive full-U witnesses, both
with minimum below one and nonordinary S. The latter was found
before a larger graph search closed; only its witness is retained
as evidence, with no absence or coverage conclusion for that graph.

## Post-mortem

The corner test fails at joint divisibility. Height arithmetic
repairs it only conditionally. Crossing amplitude fails as a rank;
retaining S handles nonnegative interiors by the held L2106 result,
while earlier negative heights permit ordinary expansion. The
zero-block carry repair remains exact but does not choose global
legal data. A useful next step must constrain the complete set of
connecting transitions and its twisted integer coefficient seam,
using ordinary S and leastness. Neither larger finite samples nor
a reformulation of integrality supplies that theorem.
