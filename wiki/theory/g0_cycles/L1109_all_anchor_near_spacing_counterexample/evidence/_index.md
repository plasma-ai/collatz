---
name: theory/g0_cycles/L1109_all_anchor_near_spacing_counterexample/evidence
title: "L1109 exact evidence"
desc: "The exact (27,17) all-anchor witness and complete canonical near-cell minimality census through length 27."
tags: []
sources: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T19:43:35Z
---

# L1109 exact evidence

[[theory/g0_cycles/L1109_all_anchor_near_spacing_counterexample/_index|..]]

[[theory/g0_cycles/L1109_all_anchor_near_spacing_counterexample/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/g0_cycles/L1109_all_anchor_near_spacing_counterexample/evidence/main.py
```

The exact (27,17) all-anchor witness and complete canonical near-cell minimality census through length 27.

The entry point re-executes the
[[research/g0_cycles/all_anchor_near_spacing/evidence/_index|shared
exact evidence and its retained inputs]], using integers and rational
arithmetic. It imports no private file or discovery code and reads no
cached success. All failures remain active with `python -O`.

`--quick` omits the finite minimality and uniqueness census. It retains
the full counterword replay, but does not check that additional clause.

The witness checks take a few seconds; the complete finite census takes
about half a minute on a typical development machine. These are author
checks, not independent verification or a Lean warrant. Finite samples
of a uniform algebraic identity do not replace its proof.
