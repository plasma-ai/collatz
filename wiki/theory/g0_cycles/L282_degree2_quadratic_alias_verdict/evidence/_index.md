---
name: theory/g0_cycles/L282_degree2_quadratic_alias_verdict/evidence
desc: |
  Machine evidence for L282: the full decision layer re-implemented
  from scratch -- registered basis, lex branch tree, float-finder /
  exact-Motzkin-reconstruction split, independent certificate
  re-verification, and provenance pins to the recorded verdict table.
  The default decides all sixteen instances; --quick decides the four
  m = 0 instances K <= 4.
tags: []
sources: []
created: 2026-07-23T19:03:50Z
updated: 2026-10-22T06:00:06Z
---

# theory/g0_cycles/L282_degree2_quadratic_alias_verdict/evidence

[[theory/g0_cycles/L282_degree2_quadratic_alias_verdict/_index|..]]

[[theory/g0_cycles/L282_degree2_quadratic_alias_verdict/evidence/main.py|main.py]]: ...

***

`main.py` is the whole warrant: deterministic, exits 0 = green,
by default decides all sixteen instances at documented cost, and
`--quick` the m = 0 band K <= 4.
