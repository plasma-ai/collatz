# Lot 1 independent reproduction

Run from the repository root:

```sh
python3 .fractal/main.collatz.verify_repair_regrade/harness/lot1/verify.py
```

The counterexample uses exact integer power comparisons. The reproduction
routes are structurally disjoint from the frozen evidence: exponent-distribution
dynamic programming replaces word enumeration, and local valuation-filter
lifting replaces the composed-carry/modular-inverse cylinder formula. The
script names and fires one failing input for every leg.
