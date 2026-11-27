---
name: theory/g0_cycles/L2335_primitive_width_valuation_ceiling/evidence
desc: "A retained primitive signed path and exact cycle controls, checked edge by edge."
tags: []
sources: []
created: 2026-10-26T20:22:00Z
updated: 2026-10-26T20:22:00Z
---

# theory/g0_cycles/L2335_primitive_width_valuation_ceiling/evidence

[[theory/g0_cycles/L2335_primitive_width_valuation_ceiling/_index|..]]

[[theory/g0_cycles/L2335_primitive_width_valuation_ceiling/evidence/main.py|main.py]]: ...

***

The exact counterexample input is `assets/width_witness.json`: every
signed state and exponent from seed 695 to output 42215 at denominator
26777. The checker verifies the entire path, not only its aggregate endpoint.
It checks all numerator coprimalities, the length, exponent total, full affine
identity, and failure of actual height divisibility.

`assets/control_cycles.json` holds eight literal sign/multiplier cycles with
their primitive totals. Every edge, cycle closure, and coprimality of the
totals is reconstructed. These are exact input witnesses, not cached success
summaries. The data were obtained by finite exact trajectory calculation.

From the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L2335_primitive_width_valuation_ceiling/evidence/main.py
```

Default and `--quick` run the same complete checks, normally in less than a
second, using Python integers and the repository evidence harness. No local
scratch input is required. A witness failure returns nonzero, including under
Python optimization. The retained cycles lie outside even-even primitive
coverage; their preservation does not prove that missing bridge.
