---
name: research/g0_cycles/sdw_ceiling_anatomy_l116/flat_cycle_exclusion/evidence
desc: |
  Exact finite checks of the flat-ceiling crossing, control cycle run
  starts, and three dense bounded-run rational fixtures. No universal
  integer cycle exclusion or published computation is certified.
tags: []
sources: []
created: 2026-10-26T19:44:28Z
updated: 2026-10-26T19:48:35Z
---

# research/g0_cycles/sdw_ceiling_anatomy_l116/flat_cycle_exclusion/evidence

[[research/g0_cycles/sdw_ceiling_anatomy_l116/flat_cycle_exclusion/_index|..]]

[[research/g0_cycles/sdw_ceiling_anatomy_l116/flat_cycle_exclusion/evidence/main.py|main.py]]: ...

[[research/g0_cycles/sdw_ceiling_anatomy_l116/flat_cycle_exclusion/evidence/verify/_index|verify/]]: Focused implication ruling and its exact reading scope for flat-cycle exclusion.

***

From the repository root run

```sh
uv run --no-sync python wiki/research/g0_cycles/sdw_ceiling_anatomy_l116/flat_cycle_exclusion/evidence/main.py
```

Default and `--quick` run the same finite scope, ordinarily within one minute.
The driver uses integer and rational arithmetic throughout, with explicit
nonzero failure behavior and the repository's `Checker` protocol.

The logarithm enclosure is derived directly from the atanh series and a
geometric remainder. It certifies the constants, the two neighboring integers
at the crossing for both `K=137500000000` and `K=137500000001`, the different
crossing of the looser `15.3 log2 K` ceiling, the derivative sign needed to
exclude all larger K below the crossing, and the linear `1.7095m` floor at
the stated minimum. It also checks the numerical implication from N1(16).

The six explicit control orbits are encoded in the entry point. Every edge,
least period and run-start set is checked. The all-odd fixed point is recorded
as having no run starts, rather than given an artificial circuit count.

For the dense family the exact inputs are `t=64,96,128` and the construction
in [the family proof](../dense_family.md). The code computes the integer
numerator and denominator, replays every rational rotation using integer
numerators, verifies exact valuations and the least odd period, and checks
spread, run counts and nonintegrality. It retains no large binary data:
these formulas regenerate every input deterministically.
The flat t=64 fixture also checks failure of the proposed reduction to
seventeen circuit defects or two signed unit seam moves of a balanced word.
Those failures are on rational words, not on the integer-only target.

These calculations do not prove FCE, audit the Barina or Hercher
computations, or verify Rhin's original proof. The universal dense-family
spread estimate is the written argument, not an extrapolation from three
samples. The separate existing L116 and L4 entry points were also rerun
within the focused examination; their finite scope is recorded in
[the report](verify/ruling.md).
