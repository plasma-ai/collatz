---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/canonical_phase/evidence
desc: "Exact witnesses, complete control cells, conductor holes and declared endpoint censuses for the canonical-phase argument."
tags: []
sources: []
created: 2026-10-27T15:58:34Z
updated: 2026-10-27T16:03:19Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/canonical_phase/evidence

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/canonical_phase/_index|..]]

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/canonical_phase/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/canonical_phase/evidence/main.py
```

The driver uses integer and rational arithmetic, the standard-library
Python modules and the shared `tools.Checker`. Every failed obligation
returns nonzero, including under `python -O`. No network, external
program, cached output or private path is required. Allow several minutes
for the full complementary-path censuses; the smaller witness and word
checks are available with `--quick`.

The default checks:

- Every full and half positive composition in $(t,a,d)=(3,5,1)$,
  $(3,5,59)$, $(4,7,1)$ and $(4,7,11)$, including the rational bound,
  all cyclic carries of ordinary sources and all half quotients.
- Three virtual paths specified by signed starts and finite lengths in
  `assets/inputs.json`; their literal valuations, exact phase, nearest
  residue, nonconstant height, primitivity and nonordinary full candidates.
- Five ordinary-path fixtures, the rational $(10,16)$ and $(23,37)$
  word roots and midpoint holes, the forcing-11 hole and the separate
  L1077 padding control. The inputs are local copies of the exact
  mathematical controls named in their provenance field.
- 2352 complete numerator inversions and 6024 signed unit path identities;
  all 119518 half words in the 18 cells through $t=10$, with exact
  conductor-class and missing-point counts.
- All fourteen unit cells through $t=9$, every height; all heights in
  $(10,16)$; heights zero and one only in $(14,23)$; the two changed-forcing
  complementary-pair cells; and the exact 95-slice unit/forcing-eleven
  crossing calibration. The three capped support sizes are recomputed
  directly from binomial coefficients.

`--quick` omits only the final complementary-path census and crossing
calibration bullet. Its reduced coverage is printed. Neither mode checks
an unbounded source exclusion. The theoretical bounds and scope arguments
are proved on their claim pages; checking sampled inequalities is not
their proof. No independent verification tier is claimed.

Required finite inputs live in `assets/inputs.json`; helper arithmetic
lives in `util/`. The driver writes no output files. Its printed counts
and PASS banner are not retained evidence. The
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/canonical_phase/_index|owning argument]] links each result to the precise remaining gap.
