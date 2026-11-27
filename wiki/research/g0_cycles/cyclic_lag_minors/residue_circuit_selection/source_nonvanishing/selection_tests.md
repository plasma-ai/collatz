---
name: research/g0_cycles/cyclic_lag_minors/residue_circuit_selection/source_nonvanishing/selection_tests
desc: "Declared parity-adapted circuit and primitive-pair tests retain their complete context costs and finite coverage."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# research/g0_cycles/cyclic_lag_minors/residue_circuit_selection/source_nonvanishing/selection_tests

***

[[theory/g0_cycles/L2991_primitive_shifted_circuit_nonvanishing/_index|L2991 supplies joint nonvanishing and the even-flow construction]]. For the unit map its necessary graph-divisor condition is \( |O(X)|<M/2+M_+ \) at both paid endpoints.

## Declared inputs


The five retained source words are the original, modified and third
306-state words and the first and third long words in
`wiki/research/g0_cycles/cyclic_lag_minors/height_rotation/evidence/assets/sources.json`.
Each is rotated to its actual minimum; the selector uses the existing
sixteen-bin paid interval, with its outward rational bounds, rather than
the exact rational root. The declared phase and precision windows are

\[
(0,24;8,6),\ (-208,59;6,8),\ (-168,96;10,6),\
(-610,20;4,8),\ (-46,22;8,6).
\]

The ordinary midpoint-ordered fundamental bases contain respectively
0,1,1,48,0 genuinely mixed-parity circuits with exactly two odd edges.
None has both strict bounds, either from \(2\) or from its complete local
divisors. The parity-adapted construction instead uses every eligible odd
pair, its even-forest path, and either no adjustment or one signed even
fundamental cycle. The rows below are exact finite tests; displayed bounds
are enclosed between the listed adjacent multiples of \(10^{-6}\).

| Source | Odd-pair paths | Even basis cycles | Forms tested | Complete window; bits of Q | Best joint bound enclosure |
| --- | ---: | ---: | ---: | --- | --- |
| original 306 | 2 | 0 | 2 | [-17,32];42 | [1.504537,1.504538) |
| modified 306 | 8 | 1 | 24 | [-222,65];270 | [1.555528,1.555529) |
| third 306 | 4 | 2 | 20 | [-179,106];279 | [0.018615,0.018616) |
| long first | 1588 | 56 | 179444 | [-629,24];639 | [4.818750,4.818751) |
| long third | 1 | 0 | 1 | [-56,30];83 | [50.347887,50.347888) |

There are eight strict graph-divisor pairs and fifteen strict pairs using
complete divisors, all on the third source. Its best member is already a
single phase difference. No additional source is covered. On each of the
other four graphs, every eligible odd pair fails the necessary endpoint condition at an endpoint.
Thus arbitrary even-cycle coefficients cannot rescue the graph-divisor
criterion there. This does not exclude a different graph, a different
odd support, or a stronger fully charged divisor criterion. Failure with
complete divisors concerns only the displayed finite adjustment family.

All thirty-one retained native/cleared controls were used, including the
eighteen interleavings and native offset 5077565. Their 3170 adapted forms
give 6340 complete-class divisor checks and 6333 nonzero ordinary forms,
all with native norm at least one. Six first forms vanish and their shifts
do not. For example, on the native cycle through seventeen the coefficients
on phases \(0,2,4,8,9,10\) are \(+1,-1,-1,+1,-1,+1\). Here
\(F=0\), \(O=17-37=-20\), and \(F^+=-20\).
This validates joint nonvanishing without silently assuming nonvanishing
of each form separately.

## Interval covers do not repair the declared pair family

A primitive phase difference \(P_{ij}(X)=aX+b\) with certified
divisor \(M_{ij}\) excludes the entire open interval
\(|P_{ij}(X)|<M_{ij}\). Its possible zero is excluded by source
primitivity. Thus the union of these intervals may exclude a paid root
interval even when no single difference is uniformly small there.
Open endpoints must remain open when merging intervals.

On the same five phase windows, use exactly
\(h\in\{2,4,6,8\}\), \(t\in\{0,2,4\}\), retaining
every pair with equal residues. After duplicate pairs are combined, the
counts are 177,10261,9933,56976,795. Only the third source has an interval
cover. On the other four, none of the pair intervals even intersects the
paid interval. This also defeats every product of these paid pair gaps:
at an uncovered root all normalized factors have absolute value at least
one. It does not defeat sums, mixed-lag determinants, other windows or
additional divisibility. The 610 matching-pair checks on the native
controls correctly retain their ordinary roots.

## Remaining implication

Joint nonvanishing and the parity-adapted flow construction are proved at
their stated scopes. The uniform height and selection implication for the positive unit map is still unknown. In particular, no theorem supplies the
needed odd pair, even-flow image point and strict bounds for every
remaining positive ordinary closed source. The tested graph-divisor
repair is too narrow; the existing bounded general circuit combinations
still cover all five test sources and remain outside that failure.
The next link is an actual closed-source selection law for those broader
combinations, or a paid stronger selection from the parity-adapted class.
Neither is asserted. No additional recognized open-problem implication
is established, and no mathematical termination condition follows.
