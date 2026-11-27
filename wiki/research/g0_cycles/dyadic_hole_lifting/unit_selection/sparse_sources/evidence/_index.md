---
name: research/g0_cycles/dyadic_hole_lifting/unit_selection/sparse_sources/evidence
desc: "Exact inputs and an optimization-proof replay of all declared sparse-source support classes."
tags: []
sources: []
created: 2026-10-27T11:09:00Z
updated: 2026-10-27T11:13:11Z
---

# research/g0_cycles/dyadic_hole_lifting/unit_selection/sparse_sources/evidence

[[research/g0_cycles/dyadic_hole_lifting/unit_selection/sparse_sources/_index|..]]

[[research/g0_cycles/dyadic_hole_lifting/unit_selection/sparse_sources/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```
uv run --no-sync python -O wiki/research/g0_cycles/dyadic_hole_lifting/unit_selection/sparse_sources/evidence/main.py
```

The entry point rebuilds all literal sources, checks the 675-form fixed-window
examples, all ordinary pairs of the large source, low bounded families,
mixed triangle and corrected bounded families, projective collisions,
complete phase pencils at 87 anchors, and the required integer controls.
It also replays the strict witnesses on the two smaller sparse sources.

`assets/source190537.json`, `source15601.json` and `source79335.json`
are exact exponent words, not output summaries. They were constructed by
inserting a climb of one-runs separated by twos and a descent with exponents
three through six at the maximum of the retained W1 word. The words themselves
fix the inputs; no random search must be reproduced. `small_witnesses.json`
contains coefficient vectors and two actual triangle presentations; every
value is re-evaluated from literal rows.

The driver uses standard Python integer/rational arithmetic, `tools.Checker`,
and a C11 compiler with `unsigned __int128` on a little-endian host.
Expected runtime is about ten minutes, memory below 1 GiB and output below
300 MiB. Every mathematical comparison is exact or uses an outward integer
interval. Descriptive floating-point minima do not decide any check.
All binaries, serialized source arrays, collision records and JSON reports
are regenerated under ignored `output/`. They are never standalone warrants.

The C loops test only the exact supplied modular obligations. Python replays
include deliberately inserted zeros and projective collisions. No exhausted
precision, unresolved comparison or distinct key collision is silently
accepted. Failure propagates to a nonzero exit, including under `python -O`.
This is author evidence for L2307-L2309, not independent verification and
not a proof of any full-source supplier.
