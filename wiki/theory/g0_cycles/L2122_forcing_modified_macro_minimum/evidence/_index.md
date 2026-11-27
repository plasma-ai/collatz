---
name: theory/g0_cycles/L2122_forcing_modified_macro_minimum/evidence
desc: "A complete four-A permutation census, exact physical lifts, and the comparison-cycle primitive totals."
tags: []
sources: []
created: 2026-10-26T20:13:56Z
updated: 2026-10-26T20:22:06Z
---

# theory/g0_cycles/L2122_forcing_modified_macro_minimum/evidence

[[theory/g0_cycles/L2122_forcing_modified_macro_minimum/_index|..]]

[[theory/g0_cycles/L2122_forcing_modified_macro_minimum/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L2122_forcing_modified_macro_minimum/evidence/main.py
```

The default run is full, without a reduced mode. [main.py](main.py)
loads the shared exact arithmetic from
[the adjacent L2121 evidence](../../L2121_whole_block_transport_lattice/evidence/transport.py)
by a path resolved from its own location. It enumerates all 37820 weak
four-part compositions of 59, verifies 5320 integral cuts, identifies
the unique minimum (0,1,2,56) and excludes one or two cyclic A-runs.
It checks all five nonzero protected transports of that minimum.

The four admissible residue patterns are computed independently. The
program also checks the first eleven members n=59,65,...,119 of the
infinite family; the universal proof is in the text. Both physical
source words are reconstructed from their four stated exponent blocks,
then every valuation, all 1276 distinct positive values, closure,
heights, integral unit U and nonintegral unit S are checked.

The same entry point computes the primitive coprime totals of the
3x-1, negative 3x+1 and 5x+1 comparison cycles. Those controls have no
primitive even-even source, so their satisfaction of that restricted
antecedent is vacuous; it is not selectivity evidence.

All arithmetic is integer or Fraction, with the shared Checker active
under optimized Python. Runtime is under a few seconds, with memory
well below one GiB. It writes nothing and performs no search over the
full physical (638,1012) half cell. This is author evidence only.
