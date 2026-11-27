---
name: research/g0_cycles/nonaffine_words/native_traces/evidence
desc: "Exact native period exclusions, supplied pair-sum targets, trace failures, a rational terminal and a specified 200-row census cross-check."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T01:49:30Z
---

# research/g0_cycles/nonaffine_words/native_traces/evidence

[[research/g0_cycles/nonaffine_words/native_traces/_index|..]]

[[research/g0_cycles/nonaffine_words/native_traces/evidence/main.py|main.py]]: ...

[[research/g0_cycles/nonaffine_words/native_traces/evidence/trace_folds.py|trace_folds.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/native_traces/evidence/main.py
```

The driver uses standard-library integers and rational numbers, the
shared Checker, and the three exact JSON inputs beside it. Full and
`--quick` have identical coverage. Runtime is normally a few minutes;
no floating point, network, compiler, external census executable, or
private file is needed. A missing return or exhausted guard fails the
check, including under Python optimization.

- `minus_sources.json` holds the five words used by
  [[theory/g0_cycles/L2827_minus_linked_period_minima/_index|the complete native least-period obstruction]].
  Literal phases, both half divisibilities, and every possible
  shorter-period minimum are recomputed. The proof pays the exact
  finite bound and the prefix sieve's completeness.
- `plus_sources.json` holds 164 explicit native half sources, one
  original phase pair for each, its seed, transient length and target
  word. Every target is reconstructed by actual integer iteration
  and has strictly smaller primitive period. Every normalized
  half-trace is decoded and followed; the stated 14 rank and 13
  period successes are checked. The input came from exploration
  of native cycles; no exhaustive discovery-range claim is made.
- The terminal word in the code is the exact witness of
  [[theory/g0_cycles/L2828_positive_pair_conductor_obstruction/_index|the positive-pair obstruction]].
  All 105 seeds close and fail rank descent. The prime, exact order,
  minus-one exponent, and all required small modular residues are
  independently recomputed by integer arithmetic.
- `sampled_census.json` holds 200 specified forcings and their proposed
  complete least-period rows through odd period 93. These are a
  reproducible sample, selected without replacement with seed 2827
  from the odd integers at most 99997 coprime to three. Every row is
  recalculated by the exact minimum method; 46 rows have no
  nontrivial cycle through that cap. This is a finite cross-check,
  not a replay or certification of the full discovery census.

The positive equal-clock grammar at conductor 186793 tests that the
trace decoder accepts a genuine supplied fold. Direct scans test the
prefix sieve on small forcings, and the forcing-251 period-40 cycle
tests the nonempty larger-period branch. The smallest sign controls
test rejection of fixed endpoints.

The [[research/g0_cycles/nonaffine_words/native_traces/_index|owning argument]]
keeps ordinary coverage, termination on arbitrary inputs, and
nontrivial rank descent as separate open requirements. Passing these
finite checks supplies no independent verification tier.

The [[research/g0_cycles/nonaffine_words/native_traces/folds|cyclic trace and barycentric construction]]
has a separate exact entry point:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/native_traces/evidence/trace_folds.py
```

It uses the same arithmetic helper and exact inputs in its source.
Full and `--quick` again have identical coverage, normally under one
minute and below 1 GiB. Its four checks cover:

- the 1168 invariant-mass words among all 85433 primitive necklaces
  in the ten specified cells, including every forward row, conductor
  bound, and decorated inverse; the direct 15-to-5 fold and the
  forcing-59 counterexample when the coprimality guard is removed;
- every reanchored three-block trace on the rational controls,
  the two explicit 186793-cancelling seeds, the forcing-13 trace
  failure and its repairs, and the original sign-control counts;
- the prime-44835377399 odd-order subgroup and its entire possible
  native determinant range through period 41, with a literal source
  proving the class nonempty; the existence of a least-maximum
  member is mathematical, not an enumerated numerical minimum;
- all 5313 native half sources generated in the ten stated carry
  collision cells, with an actually closed nontrivial lower-rank
  pair-seed target for each. A capped seed is skipped, never accepted
  as a target, and failure to find a different closing witness fails
  the source check.

The general proof of
[[theory/g0_cycles/L2829_cyclic_barycentric_desubstitution/_index|the barycentric criterion]]
is separate from these finite tests. No test asserts ordinary coverage
or termination for untested seeds. All failures remain nonzero under
Python optimization.
