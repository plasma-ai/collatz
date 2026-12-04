---
name: theory/g2_divergence/L4884_returning_carry_h2_transport/evidence
title: "Complete ordinary histories and last-departure interfaces"
desc: "Complete ordinary histories and last-departure interfaces."
tags: []
sources: []
created: 2026-10-28T03:35:00Z
updated: 2026-12-04T04:00:12Z
---

# Complete ordinary histories and last-departure interfaces

[[theory/g2_divergence/L4884_returning_carry_h2_transport/_index|..]]

[[theory/g2_divergence/L4884_returning_carry_h2_transport/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python -O wiki/theory/g2_divergence/L4884_returning_carry_h2_transport/evidence/main.py`.
Full and quick modes use the same twelve fixed ordinary originals in
[assets/inputs.json](assets/inputs.json). The checker follows each input to
its first 1 and includes the infinite 1,2 tail in its exact backward depth
calculation. It checks swapped native carries, equal-lag return numerators,
last departures from bands 0,1,7 and the complete-envelope split.

The finite sample contains 3356 paired clocks, 440 selected return
numerators and 9879 last-departure selections; only two selected returns
start after the final original bit. Repeated finite departures do not
establish cofinal recurrence. The extra literal original has 107 bits,
106 input letters and 105 paired steps, reaches carry 9999 and returns to
zero while retaining its full input floor. It eventually reaches 1.
It refutes no source-dependent eventual bound.

Checks use exact integers and fractions, tools.Checker and explicit
exceptions active under `python -O`. They neither evaluate the ineffective
phase constant nor assert a divergent original or an infinite selection.

`assets/README.md` and `util/README.md` describe the files in those
folders.
