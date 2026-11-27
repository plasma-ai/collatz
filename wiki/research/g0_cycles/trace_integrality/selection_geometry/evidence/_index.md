---
name: research/g0_cycles/trace_integrality/selection_geometry/evidence
desc: "Rerunnable exact evidence for maximum-cone witnesses, full signed denominators, finite exceptions, minima and proper-window controls."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T18:23:06Z
---

# research/g0_cycles/trace_integrality/selection_geometry/evidence

[[research/g0_cycles/trace_integrality/selection_geometry/_index|..]]

[[research/g0_cycles/trace_integrality/selection_geometry/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/trace_integrality/selection_geometry/evidence/main.py
```

The default runs every domain in the [[research/g0_cycles/trace_integrality/selection_geometry/finite_tests|finite account]]; there is no quick mode.
Allow ten minutes and four GiB in the prepared environment. Arithmetic is
exact Python integers and fractions. The entry point uses tools.Checker
and evidence_parser, and all helper obligations raise on failure even under
optimized Python. No network, external checkout or scratch input is needed.

The assets contain three exact source words with their forcing/profile
expectations and the declared finite expectations. Every count, target,
quotient and least-rank reduction is recomputed before comparison. Only
disposable output is written under ignored output/. A saved success log
is never read as evidence. The small source witnesses replace replay of
the discovery search; the complete height boxes themselves are replayed.

Helpers use the existing source_arithmetic controls and complete-window
functions, and the source_transport near-source asset, by repository paths.
All such dependencies remain in this tree. The local algebra helper performs
exact rational elimination; it does not assume arbitrary source invertibility.
The entry point regenerates all interdependent outputs in order and propagates
every failed exit. The expectation projection omits bulky derived trace and
profile tables, which are still checked by their producers.

This evidence verifies finite results and instances of L2648. Its written
proof carries the universal cone statement. It does not prove the ordinary
selector, turn heuristic residue counts into a theorem, or award a tier.
