---
name: theory/g0_cycles/L2917_local_maximum_carry_graph/evidence
desc: "Every source through height twelve, exact physical clocks and reset fibers, the ordinary alias path, and signed or changed-multiplier controls."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T22:34:35Z
---

# theory/g0_cycles/L2917_local_maximum_carry_graph/evidence

[[theory/g0_cycles/L2917_local_maximum_carry_graph/_index|..]]

[[theory/g0_cycles/L2917_local_maximum_carry_graph/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L2917_local_maximum_carry_graph/evidence/main.py
```

The checker reconstructs all 8191 odd-multiple-of-three sources
across H=0,...,12. It checks physical valuations, the absence of
an earlier descent state, reset normalization, all defined bulk
rows, the exact exit test, the clock identity and every reset
fiber against v2(Y)^2. For every valid edge it checks that the
first decisive context length exceeds the homogeneous clock. These
are finite checks of the general proof,
not a finite census offered as cycle exclusion.

It also reconstructs the physical alias path through 9, the two
failed bit-count ranks, and the 3x-1 cycles through 5 and 17 and
5x+1 cycles through 13 and 17. All inputs are retained as integers
in the driver; there is no cached success data. Runtime is seconds.
