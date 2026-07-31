# Lot 2 disjoint verifier

Exact stdlib-only reconstruction of `w_FS` directly from the prose rule.  It
imports no pinned evidence code.  The author obtains `z` from a bit-length
closed form and computes pd through one reverse suffix array.  This leg finds
`z` by monotone binary search on the defining inequality and recomputes every
pd decision on its hostile prefix with a new forward scan of the entire future.
It also checks the strict tail inequality in its equivalent integer-power form
and sums the coefficient-23 appearance ceiling directly.

Baseline rerun from the repository root:

```sh
.fractal/main.collatz.verify_corridor_packages/tmp/venv/bin/python .fractal/main.collatz.verify_corridor_packages/harness/lot2/verify_lot2.py
```

Would-fail input (replace `d_q=6q+24` by `d_q=2q+2`):

```sh
.fractal/main.collatz.verify_corridor_packages/tmp/venv/bin/python .fractal/main.collatz.verify_corridor_packages/harness/lot2/verify_lot2.py --shallow
```

The second command must exit nonzero at a named anchor/gap/H1 predicate; if it
exits zero, this leg is decorative.  Deterministic additional gap probes use
seed `5272061`; all verdict-bearing arithmetic is exact integer or
`fractions.Fraction` arithmetic.

The pinned density check has a separate exact mutation-tooth probe:

```sh
.fractal/main.collatz.verify_corridor_packages/tmp/venv/bin/python .fractal/main.collatz.verify_corridor_packages/harness/lot2/density_gate_probe.py
```

It supplies the exact count `631930/1000000`: the pinned predicate's rational
content accepts it under tolerance `1/100`, although it rounds to `0.631930`,
not the asserted `0.630930`.  A would-fail (non-counterexample) input is:

```sh
.fractal/main.collatz.verify_corridor_packages/tmp/venv/bin/python .fractal/main.collatz.verify_corridor_packages/harness/lot2/density_gate_probe.py --candidate-count=630930
```

The latter exits nonzero because it does not falsify the displayed six-place
claim.
