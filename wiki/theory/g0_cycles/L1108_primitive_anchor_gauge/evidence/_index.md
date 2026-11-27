---
name: theory/g0_cycles/L1108_primitive_anchor_gauge/evidence
title: "L1108 exact evidence"
desc: "Finite samples of the coefficient-level gauge identity and its integer controls; the general statement rests on the algebraic proof."
tags: []
sources: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T19:43:35Z
---

# L1108 exact evidence

[[theory/g0_cycles/L1108_primitive_anchor_gauge/_index|..]]

[[theory/g0_cycles/L1108_primitive_anchor_gauge/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/g0_cycles/L1108_primitive_anchor_gauge/evidence/main.py
```

Finite samples of the coefficient-level gauge identity and its integer controls; the general statement rests on the algebraic proof.

The entry point re-executes the
[[research/g0_cycles/all_anchor_near_spacing/evidence/_index|shared
exact evidence and its retained inputs]], using integers and rational
arithmetic. It imports no private file or discovery code and reads no
cached success. All failures remain active with `python -O`.

Default and `--quick` both retain all coverage for this claim. They omit
only the separate finite minimality census carried by L1109.

The witness checks take a few seconds; the complete finite census takes
about half a minute on a typical development machine. These are author
checks, not independent verification or a Lean warrant. Finite samples
of a uniform algebraic identity do not replace its proof.
