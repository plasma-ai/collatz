---
name: theory/g1_tower/L3482_unsigned_theta_value/evidence
title: Exact theta auxiliary checks
desc: |
  Reconstruct the Gaussian auxiliaries and independently check their
  cancellation window, degree, real signs, dyadic residual order and
  primitive content for the four phases and multiplier-five control.
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T16:03:14Z
---

# Exact theta auxiliary checks

[[theory/g1_tower/L3482_unsigned_theta_value/_index|..]]

[[theory/g1_tower/L3482_unsigned_theta_value/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3482_unsigned_theta_value/evidence/main.py
```

The deterministic checker uses Python integers and the repository's Checker.
It needs no library file, network, symbolic algebra package or saved search.
It checks k=1,2,4,8 for e=5 and multiplier three, k=4 for e=11,17,23,
and k=8,e=5 for multiplier five, always r=3k,m=2k. Runtime is several seconds.
It also rejects a coefficient mutation. The same checks run under Python -O.

The finite checks validate the displayed construction and its arithmetic,
including evaluation of the residual modulo a certified power of two.
They do not replace the infinite argument in the proof or imply a statement
about the signed states, their combination, or any integer orbit.
