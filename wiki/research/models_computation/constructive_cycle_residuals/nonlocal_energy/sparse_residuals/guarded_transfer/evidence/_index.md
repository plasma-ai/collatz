---
name: research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/evidence
desc: "Self-contained original inputs and optimized-Python-safe full replays for guarded residuals."
tags: []
sources: []
created: 2026-10-28T20:20:00Z
updated: 2026-10-28T20:25:41Z
---

# research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/evidence

[[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/_index|..]]

[[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/evidence/main.py|main.py]]: ...

***

This is author evidence for L9660--L9663 and the finite tests of the
[guarded-transfer sketch](../_index.md). Run from the repository root:

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
uv run --no-sync python -O \
wiki/research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/evidence/main.py
```

The full default run takes about 25 minutes, uses one computational
process at a time and fits within 4 GiB. Its dependencies are the
standard library, NumPy and the repository's tools package. There is
no reduced default and no cached-success premise. The entry point
uses the shared Checker; all mathematical obligations in its modules
use explicit exceptions and remain active under optimized Python.
Disposable JSON and logs go only to ignored output/.

## Inputs and provenance

[assets/near_critical_word.json](assets/near_critical_word.json) is the
complete 15601-letter positive rational source found by a bounded-word
search with a steep valley and long high regions. Its exact entries,
not a random seed, specify the mathematical witness. The checker
rebuilds its full original denominator and all rotations and maximal
quotients. The retained 41-letter word is read from
[the shared input](../../evidence/assets/local_word.json). The
compressed shadow is specified by the exact parameters n=2119641,
t=360180 and its displayed affine formula. No expanded-coordinate
cache or unretained search output is required.

## Checked clauses and coverage

* replay_integer.py reconstructs the source by forward composition and
  exhausts the support-three, height-two odd family by exact integer
  interval and congruence coverage. replay_pairs.py checks every pair
  by exact gap clusters and complete divisibility tails.
* verify.py supplies a second author implementation of both complete
  decisions. Each floating coordinate enclosure is verified by integer
  cross-products; all derived intervals round outward. Candidate norm
  predicates use full integers. checks.py compares this decision with
  brute force on sixty small sources and three truncation levels.
* controls.py checks native and terminal controls, one-block witnesses,
  the unique-factor scale and the quad's unequal two-adic valuations.
  balanced.py regenerates the quad, balanced unit, literal vector and
  dual vector, checks their images and costs, and tests the difference
  lattice identity on finite examples.
* transfer_test.py counts the exact zero fibre separately from the
  strict band and checks the coherent source cylinder.
* guarded_orbit.py tests complete finite orbit minima and constructs
  the guarded fixture certificates. guarded_short.py searches all
  source channels with a justified height filter; guarded_replay.py
  repeats all 49292 channels through depth 137 without that filter
  and re-evaluates both regenerated literal vectors on a second
  reconstruction of the original source.
* local_division.py checks 420 source-window divisions and both literal
  costs. guarded_source_checks.py checks actual channel transitions
  and the full-denominator compressed shadow without expanding it.
* guarded_tests.py records the two-channel point counterexample and
  all 3264 cyclic representative tests. horizon_test.py reruns the
  stated 240 finite tests with deterministic generation seed 111381.

The arithmetic model is exact Python integers/rationals, apart from
the certified enclosures in the second bounded decision and
non-decisional decimal summaries. Modular arrays in that checker use
signed 64-bit arithmetic with explicit range checks; no full numerator
is truncated into those arrays. The original-denominator integer
implementation does not use floating-point filters.

The full author replay reports `ALL CHECKS PASS (25 checks)` under
optimized Python. Its outcomes are no PS and no PS_3 on the retained word,
two strict pair-sum band events after 80266 zero events, first guarded
band at q_164+1 and depth 137, literal mass of 345 bits, and all stated
finite horizon tests passing. These are author computations. The
mathematical coverage reductions remain at author standing; success
does not independently verify them or prove universal selection,
integer-cycle exclusion, or the full conjecture.
