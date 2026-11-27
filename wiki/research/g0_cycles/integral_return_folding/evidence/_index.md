---
name: research/g0_cycles/integral_return_folding/evidence
desc: "Exact finite replay of affine pools, inverse inputs, binary target witnesses and strip counts."
tags: []
sources: []
created: 2026-10-27T12:31:02Z
updated: 2026-10-28T01:24:51Z
---

# research/g0_cycles/integral_return_folding/evidence

[[research/g0_cycles/integral_return_folding/_index|..]]

[[research/g0_cycles/integral_return_folding/evidence/binary_descent.py|binary_descent.py]]: ...

[[research/g0_cycles/integral_return_folding/evidence/coupled_cycles.py|coupled_cycles.py]]: ...

[[research/g0_cycles/integral_return_folding/evidence/endpoint_folds.py|endpoint_folds.py]]: ...

[[research/g0_cycles/integral_return_folding/evidence/global_folds.py|global_folds.py]]: ...

[[research/g0_cycles/integral_return_folding/evidence/lookback_five.py|lookback_five.py]]: ...

[[research/g0_cycles/integral_return_folding/evidence/lookback_folds.py|lookback_folds.py]]: ...

[[research/g0_cycles/integral_return_folding/evidence/main.py|main.py]]: ...

[[research/g0_cycles/integral_return_folding/evidence/reverse_windows.py|reverse_windows.py]]: ...

[[research/g0_cycles/integral_return_folding/evidence/source_targets.py|source_targets.py]]: ...

[[research/g0_cycles/integral_return_folding/evidence/strip_entropy.py|strip_entropy.py]]: ...

[[research/g0_cycles/integral_return_folding/evidence/window_calculus.py|window_calculus.py]]: ...

***

From the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/integral_return_folding/evidence/main.py
```

The default run checks the following complete finite domains using
integer and rational arithmetic:

- All 32767 ordinary odd minima from 3 through 65535, and all 32767
  period candidates in the one-exit remainder. The log ceiling is
  computed by the exact bit length of 3^K.
- All 7350 base maps and all 1,113,840 induced maps. Every positive
  target composition at the specified lengths and totals is generated;
  I,J,Z are then imposed in order.
- All compatible ordered slope pairs in both pools, with target lengths
  and totals determined exactly by the ratio of the affine slopes.
  Complete weighted relations decide the named defect strings.
- The full 10200-map induced pool whose two outputs have at most two
  exits, and all five grouped atoms I(UV)^n Z with 0<=n<=4 in the base
  pool. These are the exact finite scopes, not all induced bases or n.
- All twelve contracting boxes q in {5,7,13,17,19,31}, scale in {2,8},
  with every source and target prefix retained and a strict affine
  domination check on the whole interval x>=65537.

All exact inputs are mathematical constants in `main.py` and `util/core.py`.
No external assets, cached pool or search log are required. The target
decoder is checked against complete small composition tables, including
nonword numerals. Failed obligations exit nonzero under optimized Python.

Allow several minutes and 2 GiB for the full run. `--quick` explicitly
omits only the complete induced pool and its phase graph; it cannot
verify those conclusions. The infinite one-exit comparison inherits
L2921, whose analytic proof is not part of this finite replay.

The [selection account](../selection.md) states the quantifiers that the
finite tests decide and the ordinary-source coverage they leave open.
This is author evidence, not an independent verification record.

The separate `global_folds.py` entry point checks the complete twenty-case
single-transposition construction, the 43-map base-parent obstruction,
and the exact high-minimum rational countermodel. Its input rows are in
`assets/single_transposition_rows.json`; the source-coverage and unbounded
arguments are in [[research/g0_cycles/integral_return_folding/global_folds|the
global folding account]].

The `binary_descent.py` entry point enumerates all binary words in the
77 positive-conductor cells with K<=20 and K<A<2K. It verifies all 206
gcd classes and the complete same-total targets in
`assets/binary_targets.json`. The
[[research/g0_cycles/integral_return_folding/binary_descent|binary
descent account]] states the remaining unbounded conjecture.

The `strip_entropy.py` entry point independently counts positive paths
in 400 exact rational-rotation instances and checks the disjoint-edge
formula. The
[[research/g0_cycles/integral_return_folding/strip_entropy|strip entropy
account]] proves the separate irrational asymptotic and states the
limited scalar-input consequence. Neither infinite argument is inferred
from the finite checks.

Both additional entry points run with the same command form as
`main.py`; their default and `--quick` modes check their entire stated
finite domains.

The `window_calculus.py` entry point replays the corrected left-extension
domain, twelve simultaneous maps, exact shortcut criterion and retained
counterexamples in the [window account](../window_calculus.md).
The separate `reverse_windows.py` entry point enumerates six complete
backward layers from its four terminal states, checking every retained
inverse transition against forced forward parities. Its 232117-state
result is a finite first test, not an unbounded boundary theorem.
Both modes check the same six layers; allow a few minutes and 1 GiB.

The `source_targets.py` entry point checks the exact260-source resonant
interface in `assets/resonant_targets.json`, all fifteen one-state phase
choices, the denominator11 lagged guard, and the complete finite rank
trap. The six larger full-gcd counterexamples and their primitive-power
or three-exit repairs are in `assets/source_target_witnesses.json`.
Every stated one/two-exit exclusion is enumerated completely; the
first three-exit failure is checked over the full composition domain.
Default and `--quick` have identical scope; allow a few seconds and
256 MiB. See the [source-conditioned account](../source_conditioned_targets.md)
for the admission criterion and the exact formal/ordinary distinction.

The `lookback_five.py` entry point recompiles the retained C++17 exact
classifier with signed-integer overflow checks into ignored `output/`.
It recomputes the memory-four and memory-five endpoint classes, checks
them against the mathematical core data, independently replays every
core with rational affine arithmetic, and repeats the183 bounded
mu323 extension tests. An already installed C++17 compiler is required;
the driver installs nothing. Default and `--quick` have identical full
scope; allow two minutes and1 GiB. A bounded escape is only a failed
first test. The [finite-memory account](../finite_memory_folds.md)
states the exact completeness class and the limits on its conclusion.

The shared `util/return_certificates.py` supplies literal affine and
context checks for L2456-L2458 and the native comparison cycles.
L2459 owns its complete count-separation and landing remainders in
its own evidence directory. These finite checks do not award an
independent verification tier to the associated infinite arguments.
