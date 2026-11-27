---
name: research/g0_cycles/recursive_denominator_targets/source_conditioned_bounds/phase_local_intervals/evidence
desc: "Exact replay of phase-pair minima, actual excursions, residue floors, weighted past counts and controls."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T17:34:41Z
---

# research/g0_cycles/recursive_denominator_targets/source_conditioned_bounds/phase_local_intervals/evidence

[[research/g0_cycles/recursive_denominator_targets/source_conditioned_bounds/phase_local_intervals/_index|..]]

[[research/g0_cycles/recursive_denominator_targets/source_conditioned_bounds/phase_local_intervals/evidence/main.py|main.py]]: ...

***

This is author evidence for the refutation of
[[theory/g0_cycles/L12360_binary_first_floor_coverage/_index|L12360]]
and finite applications of
[[theory/g0_cycles/L12361_paid_orbit_band_descent/_index|L12361]].
The latter's general conditional theorem has a written proof; finite
tests do not establish its uniform supplier. No independent examination
or tier promotion is claimed.

The `excursions` section also checks the finite obligations supporting
[[theory/g0_cycles/L12768_large_raw_seed_excursion/_index|L12768's complete raw-pair and excursion witness]],
[[theory/g0_cycles/L12769_paid_seed_conductor_transport/_index|L12769's conductor examples]],
[[theory/g0_cycles/L12770_adaptive_dyadic_floor_criterion/_index|L12770's exact floor examples]],
[[theory/g0_cycles/L12771_weighted_cyclic_past_packing/_index|L12771's weighted-packing inputs]],
and [[theory/g0_cycles/L12772_weighted_past_localization_failure/_index|L12772's two localization failures]].
The universal statements have separate written proofs; their finite
checks are not universal source-coverage claims.

## Reproduce

From the repository root, using the declared project environment:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/recursive_denominator_targets/source_conditioned_bounds/phase_local_intervals/evidence/main.py
```

The full run takes about three minutes on a contemporary workstation and
uses one process within a 4 GiB ceiling. It requires Python's standard
library and the repository's shared `Checker` and `evidence_parser`.
All required checks use explicit raising guards and run under `-O`.
All deciding arithmetic is integer or `Fraction`; logarithms in output
are diagnostic only. Failure is a nonzero exit. Disposable results go
only to ignored `output/` and are never read as evidence.

The optional `--section fixed`, `--section retained`, `--section local`,
`--section excursions` and `--section guarded` each perform only their
named partial coverage. The default runs all five and reports every
failure. The fixed `guarded` replay takes a few seconds or less.

## Exact inputs and provenance

- `assets/mod6_word.json` is the literal 306-letter modulus-six
  counterexample. It was found by a bounded same-cell swap search with
  seed 41029. The discovery score and search log are not evidence;
  the retained word is reconstructed from its literal exponents.
- `assets/mod12_word.json` is the literal 15,601-letter modulus-twelve
  counterexample. It comes from a two-drift binary word with seed 64002
  followed by two seam mutations with seed 65029. All-pairs checking
  replaces the exploratory subset score.
- `assets/local_samples.json` retains every word in the four finite
  sample cells: 400, 200, 60 and 6 words. Each cell used a fresh
  seed-seven sampler of the prescribed positions of twos. Literal
  words remove dependence on replaying the random generator.
- `assets/drift_samples.json` retains twelve two-drift inputs, generated
  with seeds 64001 through 64006 in each of two cells. Their
  modulus-twelve success is a finite first test, not a sampling law.

Canonical inputs reused without duplication are:

- `wiki/research/g0_cycles/integral_return_folding/evidence/assets/binary_targets.json`:
  all 206 source presentations in 77 cells, including 38 repetitions.
- `wiki/research/g0_cycles/recursive_denominator_targets/complete_source_carries/variable_height_carries/evidence/assets/binary_pair_word.json`:
  the earlier 306-letter size-only obstruction.
- `wiki/research/g0_cycles/recursive_denominator_targets/source_conditioned_bounds/evidence/assets/native_cycles.json`:
  found native cycles, from which the 306 primitive-presented binary
  records and their 22 reduced native records are reconstructed.

The fixed nonbinary input is the literal word $111111324$.
No input is a checksum, cached success receipt or private path.

`excursions` also uses the source obtained by interchanging zero-based
positions 15517 and 15576 of `assets/mod12_word.json`. This exact
two-swap specification is part of the input, not a search instruction.
The small source words $122$, $11222$, $113$ and $1^{17}2^{24}$
are literal inputs in the checking code. The `guarded` section uses the
literal $1^7 2^{10}$ source and zero-based pairs $(3,14)$ and $(2,12)$,
with the expected transient and loop words printed in
[[research/g0_cycles/recursive_denominator_targets/source_conditioned_bounds/phase_local_intervals/guarded_returns|the guarded return failure and repair]].

## Checked clauses and limits

`fixed` recomputes the full divisor, every cyclic row, gcd,
primitivity, positivity, and all 46665 pairs of each small source.
For the large source, `util/pairs.py` computes the longest repeated
factor $R=46$, applies the proved $2\cdot4^R$ divisor bound, and
checks the 417595 pairs inside an exact numerical distance window.
The other pairs have first-floor ratio at least sixteen. The actual
minimum below sixteen therefore covers all 121687800 pairs.
`util/phases.py` separately scans the cyclic prefix tree and residue
classes. Exact agreement is an author cross-check, not independent
review. The same section reconstructs the coupled source floors,
actual $311$ return error and $3112$ orbit band at unchanged forcing.

`retained` checks all original numerator and gcd repetition factors,
both residue-floor successes on every retained source, the finite
155-band count with a 256-step cap, and the three stress-source bands.
It reconstructs nine native signed, multiplier-five and unit controls,
including three deliberately relaxed-rank examples that really trap
an existing control cycle.

`local` cross-checks the two pair algorithms on all 282 labeled
primitive positive binary words of length at most nine with $A<2K$;
checks all 762 past-residue cases at lengths one through seven for
$c=-1,1,5$; reconstructs binary packing on the 306 found records;
enumerates all 497 primitive necklaces in $(16,26)$; and replays all
literal local and two-drift samples. These finite checks give no
globally exhaustive native census and no asymptotic independence law.

`excursions` recomputes the two-swap source's full 121687800-pair
coverage with 418443 direct checks and the proved omitted-pair bound.
It checks its actual $131$ near return and first eleven-step subunit
crossing, the unswapped source's crossing, all 206 retained initial
subunit witnesses with 38 complete repetition payments, and weighted
past packing on 413 primitive-reduced inputs. It replays all odd starts
through 31 reaching one and the exact constants used in the written
nonbinary packing argument. The conductor/floor part checks 1070 arcs
of 22 retained native binary records, two exact eventual returns with
their full ranks, the nonbinary unit seed, both adaptive floor values,
and both local-occupancy failures. None of these 22 native binary inputs
meets the minimum guard $m\ge33c$; that subsample has zero guarded coverage.
It preserves the signed, negative, multiplier-five and positive-unit
controls and the excluded $22$ boundary. These finite checks support
the companion research derivations; neither ordinary supplier is proved.

`guarded` reconstructs the separate primitive source $1^7 2^{10}$,
whose actual minimum exceeds $33c$, and both specified paid seeds.
It checks the 45-step transient and 68-step higher-rank return of one
seed, the five-step transient and 17-step strict same-cell return of
the other, each exact valuation, primitive ranks, unchanged conductors,
full-gcd preservation for the strict target, and every intermediate
complete-divisor identity. It also replays the three small return-rank
and unit witnesses, eight native controls and the $22$ boundary.
It checks these fixed witnesses, not all seeds or their eventual orbits.
