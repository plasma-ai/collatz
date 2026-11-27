---
name: theory/g1_tower/L3531_clock_bounded_signed_packets/evidence
desc: "Exact finite checks of signed packet clocks, coefficients, cancellation, and cyclic zero subsums."
tags: []
sources: []
created: 2026-10-26T17:44:38Z
updated: 2026-10-26T17:52:54Z
---

# theory/g1_tower/L3531_clock_bounded_signed_packets/evidence

[[theory/g1_tower/L3531_clock_bounded_signed_packets/_index|..]]

[[theory/g1_tower/L3531_clock_bounded_signed_packets/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/g1_tower/L3531_clock_bounded_signed_packets/evidence/main.py`.
The checker reconstructs integer banks, verifies exact valuations,
all clock bounds, coefficient products and every nonempty subsum for
the small packets, and tests the actual signed cyclic controls. The
infinite finiteness assertion uses the proof and published Evertse
premise; finite examples do not establish it or an H1 supplier.
