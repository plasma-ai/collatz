---
name: theory/g0_cycles/L2914_unguarded_integral_return_fold/evidence
desc: "Exact checks of the integer fold, boundary path, mechanical tile grammar, context-edit bound, effective tail, and comparison-map controls."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T21:02:16Z
---

# theory/g0_cycles/L2914_unguarded_integral_return_fold/evidence

[[theory/g0_cycles/L2914_unguarded_integral_return_fold/_index|..]]

[[theory/g0_cycles/L2914_unguarded_integral_return_fold/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L2914_unguarded_integral_return_fold/evidence/main.py
```

The deterministic checker uses integer and Fraction arithmetic. It
reconstructs literal ordinary PR, PPR and VR paths, including the exact threshold
endpoint, the two rational controls, all cyclic gap lists through five gaps,
all mechanical tilings through length 15 with coprime counts in the stated
frequency interval, the complete five-window effective tail inputs and the literal
3x-1 and 5x+1 controls. It reads no cached output. Runtime is seconds.
The written proof supplies the infinite construction and induction;
the checks do not verify Rhin's source proof or the published period floor's
computational inputs, or assert independent standing.
