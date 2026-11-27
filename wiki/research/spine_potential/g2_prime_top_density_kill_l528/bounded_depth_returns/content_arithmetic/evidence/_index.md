---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/content_arithmetic/evidence
title: Exact checks of complementary returns and P5 structure
desc: Deterministic integer checks of complementary cancellation, deep endpoints, signed graph rank, preperiod content and mechanical P5 bounds.
tags: []
sources: []
created: 2026-10-25T00:50:00Z
updated: 2026-10-25T00:55:46Z
---

# Exact checks of complementary returns and P5 structure

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/content_arithmetic/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/content_arithmetic/evidence/main.py|main.py]]: ...

***

These are finite author checks by Plasma AI for L1020--L1022 and
the supporting research calculations. They are not independent
review. Universal statements, infinite existence and the scope of
the integer exclusions rest on the written proofs.

From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/content_arithmetic/evidence/main.py
```

The only dependencies are Python's standard library and the shared
`tools.Checker` / `evidence_parser` harness. The default runs all
five groups below, without a reduced mode. The expected verdict is
`ALL CHECKS PASS (5 checks)`; each group checks its entire declared
range. Any failed arithmetic obligation raises an exception and
produces a nonzero exit, including under `python -O`. The run is
single-process, normally completes within two minutes, and writes
no files. The counts describe coverage, not the weight of evidence.

## Checked clauses and deterministic inputs

- Complementary P5 forms are checked for all 8190 binary half words
  of lengths one through twelve. Deposits, explicit odd divisors,
  coefficient heights and seed congruences are compared directly.
  Additional half words of lengths 16,32,64,128,512 use
  `random.Random(528403)` for multipliers three and five.
- The same deterministic generator selects 18000 dependency-graph
  cases, 6000 for each hierarchy base 8,16,512. Preperiod a is in
  [0,20000), period p in [1,20000], and comparison length in
  [1,12000). A signed union-find system checks that no retained
  self-comparison is a tautology and that every consistent system
  has rank at least one quarter of its retained equations. Bases
  eight and sixteen test this graph assertion only, not the
  large-separation probability constant used by L1021.
- Deep return words at D=4,8,16,32 are tested on all binary half
  words of lengths one through five, totaling 248 cases. Each case
  constructs a genuine positive integer and checks every literal
  parity step, its affine return, both endpoint depths and reduced
  form divisibility. The seed cylinder includes the next odd run
  to enforce the terminal depth. The formal pd bound is checked
  separately; the finite integer lift's future is not claimed to
  be pd or divergent.
- Eight cases use the correct lattices for 3x-1 and 5x+1. A further
  576 distinct equal-count word-pair cases of lengths two through
  five include 500 contracting cases. Three genuine cycle cases
  through 1 in 3x+1, through 5 in 3x-1, and through 1 in 5x+1
  check zero forms explicitly. This tests the need for divergence
  in the general nonvanishing statement.
- Hierarchy cutoffs use 108 positions near the first twelve copy
  boundaries and 3000 positions from `random.Random(528404)`, with
  scale exponents one through twelve. They check the retained
  equation lower bound and exact probability constants. The
  original-seed surplus bound is checked at t=1,...,99 with
  k=4t+16 and L in {1,2,7,18,28,48,88,1000}, totaling 792 cases.
- All 64770 pairs of preperiods of depth length zero through seven
  and nonempty periods of depth length one through seven check
  the exact content split, suffix-stripping identity and rotation
  invariance. The explicit primitive family W_k is checked for
  k=1,...,100, including its unique cyclic 22 and 33 occurrences.
- All 24576 P5 anchors below 2^17 compare greedy maximal past with
  full backward recursion. The 910 two-branch points and the 16384
  nonzero-modulo-three anchors test the inverse structure and forward
  injectivity. All 1820 predecessor transitions with endpoint below
  2^16 check the full future and past-surplus formulas. Six exact
  future/past witnesses and seven cylinder/terminal-D minima preserve
  the endpoint distinction.
- Mechanical finite words use every rational slope num/den with
  2<=den<=14, 1<=num<den, every intercept rho/den with
  0<=rho<den, and prefix lengths 9,17,33,65,81. All 4550 cases
  check the factor bound, collision inequality and exponent 11/40
  using exact integers. Eighteen constant-slope prefixes of lengths
  one through nine include short and endpoint cases. This grid
  calibrates the proof, which covers all real slopes and intercepts.

The helpers under `util/` are maintained local implementations.
They use no private paths, source acquisition, retained success logs,
or external theorem imports. No finite range establishes the open
arithmetic coverage theorem for all H2 tapes.
