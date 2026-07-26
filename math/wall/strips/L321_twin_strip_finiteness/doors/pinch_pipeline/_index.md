---
name: wall/strips/L321_twin_strip_finiteness/doors/pinch_pipeline
desc: |
  The pipeline "near-critical pinch + integrality force
  periodic-core structure, which schedule rigidity then kills" is
  vacuous at its first arrow: every periodic or
  eventually-periodic-core word drifts off-critical at rate
  o L3 - m != 0 per period (3^o != 2^m by parity) and exits every
  strip of width o(N) — the pinch class contains no periodic cores
  to rigidify. The repaired rigidity target is the width-L3
  mechanical/Sturmian stratum, needing an effective irrationality
  measure for L3. Walled.
tags: []
sources: []
status: walled
created: 2026-07-24T03:20:00Z
updated: 2026-07-24T03:20:00Z
---

# wall/strips/L321_twin_strip_finiteness/doors/pinch_pipeline

[[wall/strips/L321_twin_strip_finiteness/doors/_index|..]]

***

**The route.** Show that the near-critical pinch (defect
O(log N / N)) plus integrality force periodic-core structure on any
surviving word; then schedule rigidity (L260) kills the periodic
cores, closing the face.

**Why it cannot work.** The pipeline is vacuous at its first arrow.
A word with an eventually periodic core, period m letters with o
ones, drifts delta by exactly o L3 - m per period, and o L3 - m is
never zero: 3^o = 2^m is impossible by parity. So |delta| grows
linearly along the core and every periodic or
eventually-periodic-core word exits every strip of width o(N) —
proved as clause (v) of
[[wall/strips/L321_twin_strip_finiteness/_index|L321]] (see
[_proof.md](../../_proof.md)). The pinch class contains NO periodic
cores to rigidify, so the rigidity engine can never receive the
handoff: what schedule rigidity kills, the pinch never contains.
The walling brick is that drift clause, a theorem; both known twin
cycles exhibit it on schedule (drifts +2 L3 - 3 and +7 L3 - 11 per
period, certified positive by 3^2 > 2^3 and 3^7 > 2^11).

**The repaired target.** What actually lives at the bottom of the
pinch is not periodic: the boundary stratum at width exactly L3 is
the mechanical/Sturmian words of slope 1/L3 — zero-entropy,
aperiodic, and untouched by any periodic-core argument. Rigidifying
THAT stratum at all scales is the surviving formalization target,
and it needs an effective irrationality measure for L3 (a certified
lower bound on |o L3 - m| decaying polynomially in m); with one,
the per-scale near-periodicity pricing of the CF-ladder kind (L261)
extends to the all-scale statement. That target carries no claim
weight here; it is named so the walled route's residue is not lost.
