---
name: theory/models_computation/L5820_packet_shadow_reset/evidence
desc: Exact replay of the reset cylinder, parameterized inverse tails, delayed stems and native control basins.
tags: []
sources: []
created: 2026-10-27T08:00:00Z
updated: 2026-10-27T08:08:01Z
---

# theory/models_computation/L5820_packet_shadow_reset/evidence

[[theory/models_computation/L5820_packet_shadow_reset/_index|..]]

[[theory/models_computation/L5820_packet_shadow_reset/evidence/main.py|main.py]]: ...

***

From the repository root, run

```sh
uv run --no-sync python wiki/theory/models_computation/L5820_packet_shadow_reset/evidence/main.py
```

The entry point checks the exact forward cylinder modulo 1024, one
hundred affine lifts, packets through exponent 96 with three ternary
valuations and three unit lifts, the q=60 progression through exponent
500, and delayed stems through exponent 64. All inverse guards and
common futures are replayed. Complete native trajectories distinguish
the four specified control basins. The run takes seconds and uses
only integers, rational numbers and the shared evidence harness.

This is finite author evidence for the
[[theory/models_computation/L5820_packet_shadow_reset/_proof|algebraic
proof of the uniform productions]], not a proof of global coverage.
