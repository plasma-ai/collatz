---
name: theory/g1_tower/L3915_deep_window_excursion_cutoff
desc: A complete finite inverse closure proves an exact deep-window excursion beyond an eightfold endpoint ceiling.
tags: []
sources: []
id: L3915
statement: |
  For the shortcut map T(x)=(3x+1)/2 on odd positive integers and x/2
  on even ones, let n=2247=2^3*281-1 and E=T^3(n)=7586.
  Among all finite literal words taking any positive u<n to E, the
  least possible maximum of the path vertices is 638468. It is attained
  by u=2047 and the 52-letter word
  1111111111101001111110111001010101101001011011000011,
  which has 34 odd letters and original relative price 2^49/3^31<1.
  Consequently an inverse search restricted to height 8E=60688
  contains no smaller source although a fully integral smaller source
  with the same future exists.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T04:10:31Z
updated: 2026-10-28T04:10:31Z
---

# theory/g1_tower/L3915_deep_window_excursion_cutoff

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3915_deep_window_excursion_cutoff/_proof|_proof]]: A literal paid head attains the maximum and a complete inverse closure excludes every smaller maximum.

***

**Standing.** Author-recorded, tier 0. The [argument](_proof.md) combines
a literal witness with an exhaustive finite closure certificate checked
by the retained executable evidence. It is not independently reviewed
or formally verified.

The omitted head is a side branch of a genuine three-odd-step window.
It first meets the displayed original path at 3371, original clock one,
and then shares two odd steps to E. No claim of first contact at E is made.
The witness is a finite ordinary orbit, not an H1 source.

The [[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/growing_banks/mixed_completion/persistent_frontier/_index|persistent inverse construction]] uses this
counterexample to retain unresolved excursions instead of discarding them.
A larger finite ceiling is still only a finite ceiling.
[[theory/g1_tower/L3916_persistent_inverse_frontier/_index|L3916 gives conditional completeness across later endpoints]]
without supplying a smaller source.

## How to verify

Run the shared
[[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/growing_banks/mixed_completion/persistent_frontier/evidence/_index|exact finite evidence]] from the repository root.
It enumerates all predecessors below 638468, checks every closure edge,
and replays the displayed word and full original shifted equation.

## Roadmap

The finite minimum is closed at author standing. The cofinal H1 supplier
remains open; this counterexample refutes only the specified cutoff's
completeness.
