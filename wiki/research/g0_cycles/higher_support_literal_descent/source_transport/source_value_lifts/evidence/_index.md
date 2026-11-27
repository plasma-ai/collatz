---
name: research/g0_cycles/higher_support_literal_descent/source_transport/source_value_lifts/evidence
desc: "Exact replay of formal partitions, all retained cancelling words, native repairs and actual-value band descent."
created: 2026-10-28T15:47:38Z
updated: 2026-10-28T15:47:38Z
---

# research/g0_cycles/higher_support_literal_descent/source_transport/source_value_lifts/evidence

[[research/g0_cycles/higher_support_literal_descent/source_transport/source_value_lifts/_index|..]]

[[research/g0_cycles/higher_support_literal_descent/source_transport/source_value_lifts/evidence/main.py|main.py]]: ...

***

The owner is [[research/g0_cycles/higher_support_literal_descent/source_transport/source_value_lifts/_index]]. All checks are author-recorded. Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/higher_support_literal_descent/source_transport/source_value_lifts/evidence/main.py
```

The full deterministic replay uses Python integers and fractions, the repository
Python environment, and the existing source-transport block-normalform helper.
It takes seconds to tens of seconds. No random sample is treated as a census.
The coverage sample uses seed 230172; its exact 24 inputs and finite outputs
are retained in assets/coverage.json. The other assets retain exact named
controls, all 50 cancelling words and plateau certificates, the 126 expanded
formal outputs, native detours, and value-band trajectories. They were obtained
by exact finite enumeration and are regenerated before comparison.

The runner checks all named formal searches at maximum block length 10 and
height radius 6, then the retained source at length 24; all use at most four
block types. It replays the native repair tests, the bounded coverage sample,
all 817190 positive compositions of (15,24), and all 1035 positive cyclic
classes with 2<=K<=8 and K<=A<2K. The latter checks 1279 strict band-descent
steps. Explicit raising checks and the shared Checker remain active with -O.
Products go only to ignored output/. Cached files never establish success.

The finite formal obstruction uses the separately written plateau argument;
the dyadic-band theorem uses its separately written positive-inverse proof.
No experiment proves ordinary-unit full-determinant admission or L526.
