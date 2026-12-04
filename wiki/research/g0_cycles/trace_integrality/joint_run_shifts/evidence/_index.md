---
name: research/g0_cycles/trace_integrality/joint_run_shifts/evidence
desc: "Deterministic exact replay of run-shift rank inequalities, complete profile domains, full certificates and bounded least-source tests."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T15:10:20Z
---

# research/g0_cycles/trace_integrality/joint_run_shifts/evidence

[[research/g0_cycles/trace_integrality/joint_run_shifts/_index|..]]

[[research/g0_cycles/trace_integrality/joint_run_shifts/evidence/main.py|main.py]]: ...

[[research/g0_cycles/trace_integrality/joint_run_shifts/evidence/projection.py|projection.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/trace_integrality/joint_run_shifts/evidence/main.py
```

The full deterministic check requires the prepared Python environment,
SymPy and a C++17 compiler (`clang++` or `g++`). Allow ten minutes and
four GiB; the measured full replay takes about seven seconds. The
compiled helper and all generated JSON files go to ignored `output/`.
The entry point always regenerates its finite domains and does not use
cached success. Its explicit Checker obligations remain active under
optimized Python and fail with a nonzero exit.

The mathematical owners are
[[theory/g0_cycles/L2674_positive_inverse_run_descent/_index|the conditional rank theorem]],
[[theory/g0_cycles/L2675_complementary_run_rank/_index|the complementary-rank counterexample]],
[[research/g0_cycles/trace_integrality/joint_run_shifts/full_profiles|the complete profile experiments]],
and [[research/g0_cycles/trace_integrality/joint_run_shifts/supply_limits|the bounded supply tests]].
The written infinite-family proof, the complete polynomial criterion
consumed from L2672, and the universal ordinary-source gap remain
separate from finite author replay. No independent review is claimed.

* `util/common.py` computes exact numerator polynomials, rotated states,
  prefix sums and primitive word periods.
* `util/controls.py` exhausts the full (2,3) and (7,11) minus and negative
  control cells and the five-map (3,7) cell. It replays the full five-map
  filter (Y+8)/10 and the b=59 simultaneous-legality counterexample.
* `util/complements.py` reconstructs the specified tails-(2,3,4)
  counterexample and both complete virtual-source certificates.
  `assets/complement_witness.json` retains the exact source and target
  states, coefficient vectors and denominators; fresh reconstruction
  must agree with the whole witness.
* `util/joint_profiles.py` enumerates all unit-height supports of size
  two and three at the specified K=30 source, then all 243 three-choice
  whole-pair profiles. It reconstructs all 49 admitted full coefficient
  vectors, verifies the fixed-source value and derivative criterion,
  and replays the complete forcing and cofactor of the displayed strict
  witness. `assets/joint_witness.json` retains that witness in full.
* `util/rank_checks.py` reconstructs every rational target both by the
  positive inverse and by rotated numerators in the nine listed run
  families. It checks positivity, literal rows, exact scalar admission,
  primitive rank, the exact rank inequalities, and the sufficient peak
  bound. It reconstructs full coefficient certificates for the one
  eligible admitted K=30 profile and all 31 eligible K=34 profiles.
  Four mechanical controls test the absence of eligible peaks; only
  the (17,27) run family is exhaustively enumerated.
* `util/source_census.cpp`, orchestrated by `util/least_sources.py`,
  checks all 667 odd forcings b<=2000 prime to three, odd starts
  <=1000000 and periods through 40. Python independently verifies
  every returned source and its exact bound ensuring global leastness.
  The 112 unreturned forcings carry only the stated finite exclusion.
* The same compiled helper exhausts the 1955670 primitive necklaces in
  the 36 positive-determinant cells K<=14, K<A<2K. Python checks the
  Mobius necklace counts and independently enumerates all compositions
  through K=7. `util/least_summary.py` compares both extrema separately
  and prepares all 73 possible least words. An exhaustive odd-start
  check through b covers every missing A'>=2K' competitor, leaving 44
  denominator-least sources. Required domains are constants in the
  checker, not inferred from a saved output file.
* `util/lattices.py` computes full signed (2,3) relation lattices at
  (17,27),(19,31),(29,46),(41,65), verifies exact orders and modular
  relations, and uses the determinant bound to exhaust the second
  successive minimum. The consequence concerns exactly two prefix
  height changes in {-1,+1}, not arbitrary heights or more terms.

Python integers and Fractions are exact. The C++ search uses unsigned
64-bit trajectory values with checked overflow in the forcing scan,
and 128-bit arithmetic for its leastness bounds. The bounded cell and
outside searches stay below 64-bit range: K<=14, A<28, and the
corresponding trajectory bounds are below 3^14 times a fixed multiple
of 2^28. Any compiler or helper failure propagates through the entry
point. The two assets are mathematical witnesses generated by the
specified exact constructions, not verification reports.


The [[research/g0_cycles/trace_integrality/joint_run_shifts/period_projection|signed projection construction]]
has a focused entry point, `evidence/projection.py`, also included in the
full `main.py` run. Its helpers `util/projection_profiles.py` and
`util/projection_refits.py` reconstruct all 243 nearest pair shifts,
all 3125 wider displacement choices and 2625 distinct legal words,
their full-filter and rank counts, the compact period-six filter,
all cofactor coordinates, nine exact fifth valuations, the two coprime
transplants, the dense period-31 repair, and the period-17 prime-71
failure. Seven literal minus, negative and five-map controls test all
proper numerator subsums. No output file is consumed as evidence.
