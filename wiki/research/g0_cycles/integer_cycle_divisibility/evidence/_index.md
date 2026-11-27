---
name: research/g0_cycles/integer_cycle_divisibility/evidence
title: "Exact evidence for cycle divisibility"
desc: "Re-executable finite remainders, rational counterexamples, transform identities, and controls for L1090--L1107."
tags: []
sources: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T14:06:33Z
---

# Exact evidence for cycle divisibility

[[research/g0_cycles/integer_cycle_divisibility/_index|..]]

[[research/g0_cycles/integer_cycle_divisibility/evidence/main.py|main.py]]: ...

***

## Entry point and arithmetic

From the repository root, run

```sh
uv run --no-sync python wiki/research/g0_cycles/integer_cycle_divisibility/evidence/main.py
```

The default runs every section. `--quick` has the same mathematical coverage;
`--section transforms`, `blocks`, `shell`, `two_arc`, `witnesses`, or
`presentations`, `geometry`, `three_block`, `residuals`, or `spacing` selects
the stated subset. The claim-local `evidence/main.py`
entry points re-execute the corresponding section and check its exit status.
No entry point reads cached success. A normal full run takes a few minutes
on one CPU, chiefly for the two-arc census and direct crosschecks.

All decisions use Python integers, fractions, exact integer roots, or SymPy
integer resultants. No floating-point tolerance certifies a comparison.
Every guard remains active under `python -O`; failures produce a nonzero
exit. Outputs go only to ignored `evidence/output/`, and can be deleted
without losing any input. The parameters, witnesses, and complete finite
ranges are in the source and the retained local `assets/` files, so no
external data download is required.

These programs are author evidence, not independent verification. They
check finite domains and the specified arithmetic witnesses. The proof
pages supply the deductions that reduce infinite assertions to those
domains. They do not verify Rhin's source proof or prove L526.

## Coverage

| Section | Exact domain and obligations |
| --- | --- |
| transforms | All 16,356 anchored words with 3<=A<=14 and 2<=K<A; 114,570 actual-head identities, including 7,610 noncoprime words. The coprime subcensus has 8,746 words and 60,744 heads. The positive/negative counts are 5,800/2,946 there, with nine negative integer word phases. It checks 3,308 adjacent-transform recoveries in noncoprime cells with K<A<2K and the separate A=55,K=33 factor-23 loss. |
| transforms controls and bounds | Literal negative and odd-offset controls, actual head nonvanishing, denominator recovery, and the exact gap and tail inequalities after scaling six positive rational controls to integer odd-offset lattices. |
| blocks | Every possible m<=2 block split at the 511 candidate cells A=bit_length(3^K), 1<=K<=511; handles all 7,136 compatible nonunit modular blocks in the reduced modulus and rejects incompatible ones by the gcd test. Only the trivial m=1 word and its m=2 double survive. Trajectories from 1 through 1024 all reach 1; the calculation traverses 1,658 new states and has maximum 125,252. |
| shell | The 620 coprime neighboring-cell energy comparisons below K=512, with certified radical bounds using integer roots and 40 fractional binary bits. The four exceptional cells have 4,10,18,53 admissible one-arc words, all nonclosing. Additional one-arc checks run through A=35. The two-arc identity check through A=25 has 18,132 admissible words, 5,445 wrapping. |
| two_arc | Complete coprime near-cell remainder through K=511 (312 cells) and far positive remainder through K=23 (57 cells). The ordered-pair sweep performs 13,489,294 second-pair checks with no modular hit, before letter admissibility. A direct small check covers 37,712 endpoint patterns at 32 positive cells through K=16. The same crosscheck module also recomputes 98,274 m=2 block words through K=80. |
| witnesses | Exact selected-prime norm counterexample, noncoprime coordinate loss, wide-spread norm exclusion, degree-one remainder, local false-Q bracket, nonunit scalar residuals, and the literal affine controls. The residual identity is also checked for 1<=p,q<=9. |
| presentations | The unchanged word at 26 specified instances in five coprime cells, including one repeated instance, against all primitive x,y with absolute values at most six and 0<Kx+Ay<=A; nine choices per cell. This is a finite comparison only. |

The shell proof's uniform numerical threshold checks are exact integer
inequalities, including `3^128>2^195` and `4*9^512<10^512`. The two-arc
proof uses `3^511>64*13^4*2^700`. The finite census regenerates its cells;
its saved JSON is a disposable diagnostic rather than a certificate input.

## Implementation and reuse

`util/word_arithmetic.py` constructs rational itineraries and resultants;
`util/transforms.py` tests the actual linear transform and recovery laws.
`util/block_calibration.py` solves the complete m<=2 modular remainder,
retaining gcds when inverses are unavailable. `util/shell_reconstruction.py`
implements the seam identities and exact one-arc comparison.
`util/two_arc_census.py` sweeps ordered endpoint pairs, and
`util/finite_crosscheck.py` compares against direct small word enumeration.
Shared helpers do not make the crosschecks independent reviews.

[[theory/g0_cycles/L1090_full_tail_head_nonvanishing/_index|L1090]],
[[theory/g0_cycles/L1091_adjacent_transform_denominators/_index|L1091]], and
[[theory/g0_cycles/L1092_cycle_jump_complexity_bound/_index|L1092]] run
`transforms`; [[theory/g0_cycles/L1093_one_arc_coprime_shell/_index|L1093]]
runs `shell`; [[theory/g0_cycles/L1094_two_arc_coprime_shell/_index|L1094]]
runs `two_arc`; [[theory/g0_cycles/L1095_one_two_block_calibration/_index|L1095]]
runs `blocks`; [[theory/g0_cycles/L1096_norm_divisibility_without_integrality/_index|L1096]]
and [[theory/g0_cycles/L1097_noncoprime_grouped_coordinate_loss/_index|L1097]]
run `witnesses`. The research entry point also runs `presentations`.


## Geometry, three-block exclusion, and residual targets

The `geometry` section checks the three-branch return at (27,17), parent
coprimality, signed-source and repeated-difference controls, all 6 and 35
anchored words at (5,3) and (8,5), and 1,299 seeded all-cell positivity
samples with A<=60. It includes 867 noncoprime words, 99 near words
(87 noncoprime), and 2,142 near transformed coordinates. This finite
sample checks the identities; L1098 carries their general proof.

The `three_block` section first re-executes convergence from every integer
start 1 through 1024. It then checks all 152,683 candidates from L1099's
finite reduction, K=3,...,1023 and A=bit_length(3^K), with every positive
triple p,q,r at that cell. None has Delta dividing rho. The original gcds
are retained. Another 3,000 seeded triples compare direct and closed
formulas. The Rhin input and the uniform reduction are mathematical
premises on L1099, not established by the checker.

The `residuals` section checks prefix identities and invariant gcds on
2,000 seeded words/cuts; adaptive-pivot identities on all 1,023 odd
integers 3,...,2047, with 1<=a<max(21,b+2) and 1<=M<=20; and the exact
primitive four-block witnesses in `assets/paired_controls.json`. That
asset stores input words, offsets, expected cuts, and exact targets,
selected by a bounded search. The checker reconstructs their complete
actual affine cycles, primitivity, minima, and every target transition;
it does not consume the search output or assert minimality. Both canonical
lifts are tested for the zero witness. The least nonnegative lift supplies
the increase and positive plateau. The repeated 3x+5 control and all eight
signed/multiplier controls are also replayed. None of these affine controls
is presented as a nontrivial original integer 3x+1 cycle.

Each of these three sections normally runs in a few seconds. To select one,
from the repository root run, for example:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/integer_cycle_divisibility/evidence/main.py --section three_block
```

The accepted witnesses suffice; their discovery search is not a premise.
The general deductions are in the linked claim proofs. All new results
retain author standing, with no independent audit or Lean warrant.

## Spacing and rotation witnesses

The `spacing` section uses `util/spacing_controls.py` and the exact inputs
in `assets/spacing_controls.json`, selected by bounded word searches and
then frozen as explicit mathematical witnesses. No discovery search is
required to replay them. It checks the following complete finite domains:

- The source-one primitive far cycle (73,46), its reduced denominator and
  minimum, all 2628 distinct pairs, its actual minimum predecessor and
  contracting-prefix ordering, and every odd-run size bound.
- The far cycle (100,63), all 4950 pairs and its 99 minimum-partner pairs,
  separating the minimum-partner assertion from the all-pairs assertion.
- The near (27,17) witness, all 136 primitive transformed pairs and its
  original spacing failure, retaining the full source labels.
- The near (65,41) witness, all 2080 original pairs and all 820 transformed
  pairs at each of its 41 odd anchors. Both systems pass at the displayed
  anchor; only two anchors pass all transformed tests. Common integer
  coefficient factors are removed before the source-aware comparisons.
- The five rotations of 11010, their exact residue collision energy and
  the autocorrelation equality after translation, with the changed zero
  multiplicity exposed.
- The literal 3x-1 cycles through 5 and 17, the negative 3x+1 cycles
  through -1, -5 and -17, the 5x+1 cycles through 1, 13 and 17, and the
  positive 3x+1 cycle through 1.

The section takes a few seconds and remains active under `python -O`.
L1105, L1106, and L1107 re-execute it through their local entry points.
L1104 has an elementary noncomputational proof and no artificial finite
checker. The spacing results do not establish denominator one or a uniform
integer-cycle exclusion.
