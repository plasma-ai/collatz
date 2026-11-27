---
name: research/spine_potential/g1_tower_kill_l527/coherent_carry/evidence
desc: Exact source cells, depth-payment witnesses, repeated defects, late pd completions, primitive floors and full-future relay panels.
tags: []
sources: []
created: 2026-10-29T16:53:56Z
updated: 2026-10-29T21:40:10Z
---

# research/spine_potential/g1_tower_kill_l527/coherent_carry/evidence

[[research/spine_potential/g1_tower_kill_l527/coherent_carry/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/coherent_carry/evidence/main.py|main.py]]: ...

***

From the repository root, run:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/coherent_carry/evidence/main.py
```

The driver uses Python integers and fractions with the repository's
`Checker`; it has no external data inputs or scratch dependencies.
It normally takes seconds. The default checks 180 adjacent cells for
each of five integer words, five expanding formal words and one
subcritical word, at five original ceilings: 9900 cells. `--quick`
reduces this to 40 cells per word and ceiling, or 2200 cells. Both
modes check the same named witnesses without reduction.

The boundary checks cover nested precision, integer/source-residue
equivalence, all extension and discarded-quotient terms, jump sizes,
and denominator changes in
[[theory/g1_tower/coherent_carry/L12607_full_height_cells/_index|L12607]].
Complete odd-bank transitions are also composed over two and three
blocks, retaining their exact carries and lift digits.

The driver reconstructs the two rational completions of
[[theory/g1_tower/coherent_carry/L12608_real_cell_integrality/_index|L12608]]
from their exact fractions, including the integer-entry witnesses.
The infinite survival follows from the proof on that card, not from
the finite trace. It reconstructs the source-27 one-, two-, and
three-block countercells of
[[theory/g1_tower/coherent_carry/L12609_unpaid_floor_variation/_index|L12609]]
using full future pd flags from the reached $1,2$ cycle.

Additional exact fixtures preserve the saturated relay
$d=d'=9,u=73,u'=37$, the $3x-1$ and $5x+1$ cycles, the rational
$-1/11$ control, and the source-seven affine zero. The source-height
ceiling's integer numerical certificates and the first-shallow-pd
height-law counterexamples are checked too. These
checks do not establish a uniform relay exclusion or L527, and
confer no independent verification tier.

The helper `util/depth_payment.py`, called by this entry point in both
modes, retains the additional phase-payment witnesses. It checks all
40962 canonical dual updates through word length eleven, binary phase
transport on sources 1 through 10000, and the six specified resonance
sources. It reconstructs
[[theory/g1_tower/coherent_carry/L12611_virtual_phase_budget/_index|L12611's source-103561 counterexample]]
with all phases below the proved exact cutoff, and the delayed-energy
repair family at exponents 60, 78, 96, 114, 150 and 204.

For actual-word potentials it follows the finite named orbits from
1, 7, 27, 6471, 103561, 837799 and $2^{65}-1$. Every local potential
is evaluated by its proved $2b$-odd-letter cutoff, independently of
those orbits' eventual convergence. The checks cover the stronger
height and marginal-contact bounds, full odd/even prices, earliest
endpoint monotonicity, telescoping, and original-source contact
divisibility in
[[theory/g1_tower/coherent_carry/L12612_actual_word_phase/_index|L12612]].
Nine retained pd packets cover one, two and three blocks for each of
the three potentials. The formal-word test checks the first 10000
clocks, the exact $N=103$ failure and the incompatible initial source
cell of
[[theory/g1_tower/coherent_carry/L12614_relaxed_depth_payment/_index|L12614]].
The proofs, not these finite samples, establish its infinite failure
and L12612's general identities. Neither mode proves the open
original-height odd bill.

The helper suite called by util/complete_word_checks.py runs in
full in both modes. It uses only standard-library integers and
fractions. Expected total runtime is under one minute on an
ordinary workstation; no infinite search or convergence premise
is used. Every finite orbit panel has a fixed stopping cap and
fails if a claimed convergent trace does not close.

- util/source_payment.py compares the clock and odd-count
  cutoffs on states 1 through 8191, and the endpoint bound at
  180 prefixes of ten named sources. It checks the fresh-depth
  moment identity for odd sources below 2048 and Mersenne
  sources of bitlength 1 through 256, the source-27 triangular
  reserve failure, and the odd-depth family from 7 through 63.
  It checks the rational free-window inequality at indices
  65 through 127 and reconstructs all native controls.
- util/periodic_defects.py retains complete source pullbacks
  through ten levels of both regular repeated words, with
  original ceiling 64. The first exclusions are at levels 5
  and 4 respectively. Eight three-run cells have starting
  depths 3, 4, 5, 8, 16, 32, 64 and 128. A 64-run ramp
  checks squares of period at most 120; the infinite repeated-span
  bound is proved in the research page. There are 4096 real
  floor checks for head and memory indices up to 64 and 64
  separate word-valuation checks on actual finite realizers.
- util/quotient_payment.py checks 22593 expanding blocks
  between at most eight successive odd-run heads, over odd
  sources below 2048. It reconstructs the source-27 late pd
  witness, including the complete future to clock 70. It
  constructs the depth 1, 2 and 3 three-run completions to
  powers of two; the explicit halving tail avoids a long
  simulated convergence search. The source-95 predecessor
  checks entry to 91 after the original bitlength.
  One integer source, of bitlength 2276, realizes 66 whole
  ramp runs: 992 block cells, 992 exact denominator checks
  and 31 adjacent primitive gcd checks use this same source.
  A separate fixed real shadow supplies 4096 primitive
  floor checks. It is not assigned the integer valuations.
- util/relays.py reconstructs the whole future of each
  odd source below $2^{17}$, deduplicates relays by their
  first pd head state, and runs the directed saturated
  panel through depth 20. Each trace must reach 1 within
  20000 clocks. The counts and three exact maximizing
  ratios stated in the native interface are checked again.

All obligations remain active under optimized Python.
These checks support the named finite facts in
L12616--L12621; the written proofs supply all unbounded-index
conclusions. Finite integer realizers whose height depends
on the horizon are never treated as one infinite source.
