---
name: research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/evidence
desc: "Exact complete-source reconstruction, fixed-core exhaustion, symbolic counterfamilies, finite ordinary lifts, conductor failures and the retained denominator domain."
tags: []
sources: []
created: 2026-10-27T15:44:50Z
updated: 2026-12-04T04:00:12Z
---

# research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/evidence

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/_index|..]]

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python -O wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/evidence/main.py
```

The default run checks everything below, normally in a few minutes.
`--quick` skips only the complete denominator-domain calculation. Python
uses integers and `Fraction`, with explicit exception checks and the shared
`Checker`; optimization cannot disable the obligations. Full mode also
requires `cc` with unsigned 128-bit integers. It compiles the retained C
source into disposable `output/` storage and executes it afresh. No
network, Lean, private paths or cached success data are used.

The finite mathematical inputs in `assets/sources.json` are 400 selected
height/exponent/flag triples, discovered by a deterministic search. The
checker reconstructs the entire paired rational return, determines its
least clearing forcing, and checks every ordinary inverse phase and
original primitive rank. `assets/relocations.json` contains four further
exponent-word counterexamples. These assets are mathematical witnesses,
not stored pass summaries; no discovery search is needed to verify them.

The entry point checks:

- L2354: 400 complete primitive changed-forcing sources, 680 differing
  groups, 3197 mean phases, exact Gaussian identities, and 2517 interior
  ternary-unit phases. Largest actual denominator: 195 bits.
- L2355: 160 uniform-proof certificates, 16 direct subgroup comparisons,
  primality and exact orders for 5, 17, 257 and 65537, all six pair
  witnesses, and failure of all four triples and their union. The guarded
  H37 divisor and full H31 divisor retain separate source scopes.
- L2356: all derived height and ones-tail candidates for exactly 245
  distinct cores, 2,630,040 cylinders, no qualifying event. The largest
  derived height cutoff is 288 and length cutoff 488.
- L2357: 20 symbolic constructions, every odd integral phase and exact
  terminal numerator, including the additive-two example with $H=2^{67}$.
- L2358: 28 finite ordinary windows and 822 pair phases from 14 inputs,
  twelve extracted from the complete source fixtures; every inverse step,
  grid, actual denominator, root and cut spacing is checked. None closes
  its sum. Six clock-compatible paddings fail both full conductors.
- L2359: four symmetric positive controls, four retained failures and the
  compact height-three relocation witness, with full rational closure.
- Additional diagnostics: nine complete seed unions with exact shortest
  distances, eight incoming ternary preloads, 55 source-conditioned core
  cutoffs, the free-conductor one-phase lattice, seven literal changed-map
  cycles and the local paired transition.

The full C calculation closes every seed orbit union for all 33,332 odd
$d$ prime to three in $5\le d\le100000$. It uses an injective bitmap for
small odd ternary units and exact 128-bit hash keys for larger states.
Every seed reaches a previously marked state. Arithmetic overflow or
state-cap exhaustion is an error, never an assumed closure. Orders are
computed exactly through 64; otherwise their lower bound is 65 and the
accepted numerator valuation is at most 126. The actual computed maximum
is 27, first attained at $d=46949$. All denominators pass the doubled
bound; the only single-order-plus-one failures are 127, 5461 and 8191.
All 9622 denominators whose primes are one modulo four pass that stronger
finite test. There are 1,216,558,367 computed transitions and the largest
state is 10754074805711. These are finite results only; L2357 disproves
the corresponding universal additive repair despite this finite success.

Written proofs supply all infinite claims, including fixed-core exhaustion
outside the derived finite ranges. Neither the finite controls nor their
successful replay prove a uniform supplier, construct a forcing-one high
seed event, or settle E_min.

`assets/README.md` and `util/README.md` describe the files in those
folders.
