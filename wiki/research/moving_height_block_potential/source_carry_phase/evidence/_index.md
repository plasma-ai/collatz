---
name: research/moving_height_block_potential/source_carry_phase/evidence
desc: |
  Exact constants, native finite counterexamples, complete reveal checks and explicitly diagnostic phase comparisons.
tags: []
sources: []
created: 2026-10-29T03:40:00Z
updated: 2026-12-04T04:00:12Z
---

# research/moving_height_block_potential/source_carry_phase/evidence

[[research/moving_height_block_potential/source_carry_phase/_index|..]]

[[research/moving_height_block_potential/source_carry_phase/evidence/main.py|main.py]]: ...

[[research/moving_height_block_potential/source_carry_phase/evidence/produce.py|produce.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/moving_height_block_potential/source_carry_phase/evidence/main.py
```

The same command with `--phase reference`, `--phase reveal`, or
`--phase prefix`, `--phase tail`, `--phase terminal`, or `--phase carry_moment`
selects that construction. The default runs all six.
`--samples` additionally repeats the optional million-source OH diagnostic
at heights 75 and 90. Generated JSON and text go to ignored `output/`;
none is an input or a cached warrant. Checks remain active with `python -O`.

**Exact scope.** Rational constants for the reference and bank; all suffix
integers for k=1 through 10 for each sign (177144 total); the complete
h=20,k=13 positive fibre with radical enclosures; original-source affine
identities through sixteen boundaries; exact local/reflected reveal
failures; residue-extension identities through h=10; fixed-count carry
means and prefix tails through h=12; and the explicit native truncation
family at m=3,9,24,25,50,100,1000. The eight originals and five controls
are literal inputs in the code. The original x and cumulative carry are
retained across every boundary.

The tail phase freshly compiles the native census and exhausts all
33,554,432 height-26 odd originals; its counts and maximizing source are
checked against the retained observation before the relative counterexample
is used. It also checks the two complete killed-reference radical
certificates, the loose-reference atoms and their rational constants,
the coalescing h=33 witnesses, and the D15 witness. The compiler must
support unsigned `__int128`; `CC` defaults to `cc`. The compiler and
executable outputs stay in ignored `output/`. Odd-edge input guards bound
the integer arithmetic; the stored W sums are only long-double diagnostics.

The terminal phase checks all 28,413 native source/split cases at heights
1 through 8 for 3x+1, 3x-1 and 5x+1; 24,933 satisfy the width certificate.
Among 32,368 proposed small-height cases it finds 1,332 isolated candidates,
accepts exactly 756 native words and rejects 576 false paths. It checks the
shifted-grid formula, the unbounded excess formulas at q=1,2,4, the native
periodic family through r=1000, all seven original sources and all five
controls through 32 boundaries or absorption, and the three complete
terminal-class radical certificates. Every original-source affine carry
is retained. These finite tests support the written general arguments;
they do not prove an all-height signed estimate.

**Diagnostic scope.** Complete small-height guarded and odd reveal sums,
Fourier transforms, adjacent-pair factor values and large-height prefix
character evaluations use floating arithmetic and are labelled diagnostics.
Only the separate rational/radical checks certify the strict finite
inequalities in the pages. Optional sampling uses the stated deterministic
source generator and seed; there is no confidence or unseen-tail bound.

**Carry-moment scope.** The carry-moment phase reconstructs the 737/895
compressed-state collision, 54 unbounded-language instances, the x97
rejection, the Bellman initial-norm countermodel, and all retained
original/control block replays. It tests the exact interval recurrence
through length 10 and balanced native words through height 14 for
multipliers 3,5 and both signs, with larger exact balanced counts through
height 2000. These counts are explicitly unconditional on the guarded
core or a positive second payoff.

The same phase compiles `util/native_cost.cpp` using a C++17 compiler
supporting unsigned `__int128` (`CXX`, default `c++`). It freshly counts
the entire native populations at heights 20,22,24,26,28. The height-22
results are cross-checked against `util/source_norm.py`, a separate
Python enumeration. It checks the coarse height-22 and fine height-28
maximum-cost failures, finite quadratic and p=33/32 costs, and the
complete height-20 signed moment increments. All payoff comparisons,
radical bounds and acceptance thresholds are certified with integers
and rational outward enclosures. No census output is an input to a later
fresh run.

`util/moment_norm.py` checks the conditional all-height normalization
constants and the full-carry Bellman coefficient. `util/carry_reveal.py`
checks unchanged-source carried increments on complete heights 4,8,12,
the retained conditional cells at heights 75,90, and the minus-sign
height-8 population. It reconstructs the x27 contraction failure and
checks the rational terminal identity on all seven original sources and
all five native controls. The general identities and first-boundary norm
have written proofs in the
[[research/moving_height_block_potential/source_carry_phase/carry_moments|carry-moment argument]].
Uniform native signed transport is not among the checked conclusions.
This phase takes roughly a minute on one CPU and uses less than 1 GiB;
compiler and generated products remain in ignored `output/`.

**Claim ownership.** This construction owns the shared evidence for
[[theory/models_computation/moving_height_blocks/L11478_residue_reference_bound/_index|L11478]],
[[theory/models_computation/moving_height_blocks/L11479_native_reveal_reduction/_index|L11479]],
[[theory/models_computation/moving_height_blocks/L11480_carry_prefix_characters/_index|L11480]],
[[theory/models_computation/moving_height_blocks/L12156_terminal_carry_reconstruction/_index|L12156]],
[[theory/models_computation/moving_height_blocks/L12157_terminal_relaxation_overcount/_index|L12157]],
[[theory/models_computation/moving_height_blocks/L12158_loose_reference_tail_bound/_index|L12158]],
[[theory/models_computation/moving_height_blocks/L12159_killed_reference_unit_domination/_index|L12159]],
[[theory/models_computation/moving_height_blocks/L12160_terminal_class_unit_domination/_index|L12160]],
[[theory/models_computation/moving_height_blocks/L12161_native_survivor_prefactor/_index|L12161]].
The carry-moment phase also owns the exact checks for
[[theory/models_computation/moving_height_blocks/L12335_compressed_carry_acceptance/_index|L12335]],
[[theory/models_computation/moving_height_blocks/L12336_maximum_cell_payment/_index|L12336]],
[[theory/models_computation/moving_height_blocks/L12337_moment_high_reduction/_index|L12337]], and
[[theory/models_computation/moving_height_blocks/L12338_first_boundary_carry_norm/_index|L12338]].
The unbounded statements follow from their written proofs. No finite
checker proves HIGH, OH, CORE2, NW32, D16 or Collatz. No independent
verification tier is claimed.


## Retained census observations and optional diagnostics

`assets/native_census_observations.json` preserves exact count observations
at heights 3 through 34, their maximizing sources and diagnostic W sums.
The default tail check freshly replays height 26 only. The other rows are
author-recorded observations, not newly verified merely by reading them.
To recompute a chosen height, run:

```sh
uv run --no-sync python wiki/research/moving_height_block_potential/source_carry_phase/evidence/produce.py --kind census --height 26
```

The producer compares all exact counts, first-descent maxima and cap counts
with the corresponding retained row. Its supported integer domain is
1<=h<=40; a supported height is not a promise of practical runtime. Large
heights require dedicated machine time. A cap or arithmetic failure aborts
the check rather than being treated as a successful finite population.

`assets/merger_census_observations.json` contains the one-edge donor counts
at h=14,18,22,24,26. Replay one with `--kind merger --height 14`.
These count sources with neither boundary descent nor the specified donor
through depth 24; no unbounded opportunity law is inferred.
`assets/deep_sources_h33.json` retains the 51-source height-33 panel with
first descent at least 11. `--kind deep --height 33` recomputes its complete
population and compares the list. It is a substantial optional census,
not part of the default checks. No absence of a small-modulus pattern
refutes a general structural theorem.

`--kind independent`, `--kind thinning` and `--kind onset` reproduce the
explicit independent-particle and constant-factor models described in
[[research/moving_height_block_potential/source_carry_phase/absolute_completion|absolute completion]].
They write to ignored `output/discovery/`. These producers are optional
diagnostics, not verification entry points or native probability bounds.

`util/README.md` describes the files in `util/`.
