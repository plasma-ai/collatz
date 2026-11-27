---
name: theory/g0_cycles/L11057_weighted_context_occupancy/evidence
desc: "Exact reciprocal enclosures and context thresholds on nine retained rational full-U block orders, with a native multiplier control."
tags: []
sources: []
created: 2026-10-28T23:40:00Z
updated: 2026-10-28T23:44:47Z
---

# theory/g0_cycles/L11057_weighted_context_occupancy/evidence

[[theory/g0_cycles/L11057_weighted_context_occupancy/_index|..]]

[[theory/g0_cycles/L11057_weighted_context_occupancy/evidence/main.py|main.py]]: ...

***

`main.py` reads the nine exact block orders retained in
[[theory/g0_cycles/L11056_local_context_minimum/evidence/_index|L11056's evidence]],
at its `assets/orders.json`. It reconstructs all rational boundary phases,
checks the monotone prefix error and exact closing error, and encloses each
reciprocal with dyadic width $2^{-100}$ before summing. It checks both sides
of the occupancy estimate, the band collision, and the harmonic-packing
threshold. All nine controls have threshold length zero; their ordinary S
is absent. These tests do not reach the difficult large-minimum regime.

The native accelerated $5x+1$ cycle $13,33,83$ checks that positive closure
has product slope below one. It does not inherit the literal block congruence.

Run from the repository root:
`uv run --no-sync python -O wiki/theory/g0_cycles/L11057_weighted_context_occupancy/evidence/main.py`.
The driver uses exact integers and gmpy2 rationals, writes no files and takes
about a minute with a 4 GiB memory ceiling. It is finite author evidence;
the infinite inequalities and the role of ordinary spacing are in the proof.
