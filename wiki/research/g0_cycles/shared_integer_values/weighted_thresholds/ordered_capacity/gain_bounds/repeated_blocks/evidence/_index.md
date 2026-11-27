---
name: research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/repeated_blocks/evidence
desc: "Default-full exact replay of the decorated rational counterexample, endpoint lattices, run valuations and positive descent estimates."
tags: []
sources: []
created: 2026-10-29T20:32:00Z
updated: 2026-10-29T23:55:35Z
---

# research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/repeated_blocks/evidence

[[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/repeated_blocks/_index|..]]

[[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/repeated_blocks/evidence/main.py|main.py]]: ...

***

## How to verify

From the repository root run:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/repeated_blocks/evidence/main.py
```

The default runs all eight check groups, using integer arithmetic,
fractions and outward integer intervals. It uses explicit exceptions
through the repository's `Checker`; checks remain active under `-O`.
Failure gives a nonzero exit. Diagnostic `output/results.json` is
ignored and is never read as evidence. No network, external solver,
expanded long word, Lean installation or additional package is needed.
Allow tens of seconds on one CPU; memory is bounded by the compressed
schedule and small block calculations.

## Inputs, dependencies and finite coverage

`assets/decorated_blocks.json` contains the eight explicit block words
and schedule parameters; `assets/small_word.json` contains the explicit
306-letter diagnostic. The words are fixed witnesses, not search
completeness claims. All reported thresholds and bounds are recomputed.

- `util/witness.py` verifies the complete compressed construction in
  [[theory/g0_cycles/L10337_window_repeat_energy_supplier/_index|L10337]],
  including primitivity, positive noninteger source enclosure, exact
  height, all cyclic windows, every expanding repeat of total length
  at most one period, every-record steepness and failed integer
  occupancy. It checks the square-free algorithm against all 9841
  ternary words of lengths zero through eight before the long input.
  The reduction to 6659 local repeat checks is proved on the claim page.
- `util/energy.py` covers all 64 ordered block pairs, with 1600 full
  triples, 2944 ascent-cofactor comparisons and 1040 initial-energy
  comparisons. The proof transfers lower-source checks to actual
  rational sources and includes partial first and last runs. It also
  checks all eight large-gain prefixes, 43 named ordinary triples and
  the unit/offset-five calibration. No arbitrary integer bound follows.
- `util/quotients.py` replays all eight native controls, the two
  normalized offset-five counterexamples and the offset-59 control.
  It checks all 15,871 two-block splits over exponents 1, 2, 3 and
  word lengths two through seven with $2^E>3^K$, including 60 coarse
  denominator cancellations. The exact general denominator and endpoint
  congruence theorem is proved in
  [[theory/g0_cycles/L10336_repeated_block_lattice/_index|L10336]].
- `util/junctions.py` checks the signed shared-endpoint identities on
  the eight native controls, and 2595 positive two-descent states
  with $1\le a,b\le12$, $2\le e,f\le7$, even $W$.
  [[theory/g0_cycles/L10339_three_run_positive_size/_index|L10339's general bound]]
  is symbolic, not extrapolated from these cases.
- `util/runlaw.py` checks 6589 eligible finite states for multipliers
  3 and 5 and offsets $-1,1,5,59$, with $0\le a\le30$ and odd
  $v<80$. It includes zero-length runs, eight native cycles, four
  complete 1024-residue logarithmic permutations and 216 ordinary
  local types at lifts 0, 1 and 7. The logarithmic series retains
  guard precision and rejects a comparison at its precision ceiling.
  The exact infinite statement is
  [[theory/g0_cycles/L10338_exact_run_valuation/_index|L10338]].
- `util/small_word.py` checks all 321 expanding repeats of the fixed
  306-letter diagnostic, its steep records and 49 failed windows.
  This example explains why retaining the windows was necessary.
- `util/common.py` replays repeated-block identities on the native
  controls and ordinary paths from 27, 31, 703, 9663 and 1410123943.
  The check that L10323's old witness fails a repeated-run charge
  uses its retained dip enclosure; its offset-clearing comparison
  explicitly consumes L10327's denominator bound $q>2^{527}$.
  It does not claim to recompute that large denominator.

`util/blocks.py` supplies shared affine and finite repeat operations.
The compressed interval helper is imported by repository-relative
resolution from `theory/g0_cycles/L10323_literal_window_cost/evidence/util/certificate.py`;
its protected prefix and suffix are checked against that claim's
`evidence/assets/blocks.json`. These files are retained in the same
tree. The new witness and energy checks recompute their own interval
certificate and do not assume the earlier witness's success output.

The purely formal coefficient proof
[[theory/g0_cycles/L10340_linear_run_energy_sum/_index|L10340]]
has no computational premise. All closed claims remain author tier 0.

## Roadmap and limitations

The evidence establishes the displayed witnesses and finite domains.
It proves no untested canonical valuation case, no ordinary
least-cycle flatness, no arbitrary-run bound and no flat integer
exclusion. A future independent review must check the compression,
partial-run coverage and prose implications as well as rerun the code.

The default also calls `util/first_cost.py`, which certifies all 270 full adjacent-run pairs at the lower affine source 1543209887. [[theory/g0_cycles/L10348_local_first_cost_envelope/_proof|Monotonicity and partial-run coverage]] transfer its exact bound U<10^(-34) to all larger sources and eligible subruns. This additional group does not infer an ordinary integer theorem from a rational witness.
