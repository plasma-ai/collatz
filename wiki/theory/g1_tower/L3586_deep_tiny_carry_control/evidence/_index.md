---
name: theory/g1_tower/L3586_deep_tiny_carry_control/evidence
desc: Exact CRT witness, all future pd scores through termination, and a certified high-price maximum.
tags: []
sources: []
created: 2026-10-26T22:40:00Z
updated: 2026-10-26T22:42:33Z
---

# theory/g1_tower/L3586_deep_tiny_carry_control/evidence

[[theory/g1_tower/L3586_deep_tiny_carry_control/_index|..]]

[[theory/g1_tower/L3586_deep_tiny_carry_control/evidence/main.py|main.py]]: ...

***

From the repository root, run:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3586_deep_tiny_carry_control/evidence/main.py
```

The default run checks the witness with h=256,L=1024 and the two
additional finite calibrations L=896,1280. It constructs both congruences,
checks every prescribed parity, and certifies the last anchor against its
complete future through the 1,2 tail. It then checks all earlier pd times
through the middle exit. The high-price maximum has a proved decreasing
tail bound; the low-price quantity is only an explicit candidate lower
bound. The three terminating sources are not infinite H1 orbits. Runtime
is a few seconds and the memory requirement is small.

All inputs are constructed deterministically in the retained program.
It uses exact integers and rational arithmetic, has no external data
dependency, writes no result files, and remains effective under Python -O.
