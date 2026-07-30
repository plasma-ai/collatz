# Lot 1 independent attack harness

This harness attacks the frozen reset-toll ceiling page using exact integers and
`fractions.Fraction` only.

The verdict carrier is structurally disjoint from the author's evidence. The
author enumerates positive shortcut-\(T\) orbits forward and scans their
anchors. Here, admissible hops are generated backwards from the hop equation,
and the ceiling's quantifier seam is tested directly in the max-plus anchor
ledger on infinite periodic words. A small forward scan appears only as
corroboration.

From the repository root, after creating the node-local Python 3.13.12 venv:

```sh
VENV_PY="$PWD/.fractal/main.collatz.verify_seam_chain/tmp/venv-lot1/bin/python"
"$VENV_PY" \
  .fractal/main.collatz.verify_seam_chain/harness/lot1/verify_lot1.py \
  --max-depth 10 --max-gap 12 --max-next-depth 10 --max-mantissa 255 \
  --actual-max-seed 2000 --step-cap 20000
```

Every bound is explicit on the command line. The script prints, for each leg,
an exact input or mutation that would make it fail. It exits nonzero if a
counterexample disappears, a mutation is accepted, the reverse enumeration is
empty, or a bounded actual-orbit scan hits its cap.
