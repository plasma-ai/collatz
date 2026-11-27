---
name: theory/models_computation/source_elimination/L5480_uniform_packet_companion/evidence
desc: "Exact literal regressions, a long-packet witness, and four native control cycles for the parameterized companion."
tags: []
sources: []
created: 2026-10-26T19:36:00Z
updated: 2026-10-26T19:37:10Z
---

# theory/models_computation/source_elimination/L5480_uniform_packet_companion/evidence

[[theory/models_computation/source_elimination/L5480_uniform_packet_companion/_index|..]]

[[theory/models_computation/source_elimination/L5480_uniform_packet_companion/evidence/main.py|main.py]]: ...

***

[main.py](main.py) checks 544 exact guarded sources: l=1 through 32,
64 and 128, and sixteen consecutive allowed C values for each l.
It checks the literal forward and inverse words, positivity, exact meeting,
rank decrease when 3|n, and preservation of signed finite occupation
differences. It independently evaluates the fixed shadow prefix.

The retained l=20 witness in [assets/witness.json](assets/witness.json)
checks that the merger precedes every available forward value or odd
canonical-rank decrease through an odd meeting. Native cycles through 5
and 17 for 3x-1, and through 13 and 17 for 5x+1, are checked in full.
The same proposed unequal clocks fail for both controls at l=1, C=71,
n=1131, p=847. This does not exclude native coincidences at other parameters.

From the repository root, run:

    uv run --no-sync python wiki/theory/models_computation/source_elimination/L5480_uniform_packet_companion/evidence/main.py

The full run uses Python integers and rational arithmetic, takes a few seconds,
and needs no external data. Failure exits nonzero, including under Python
optimization. The universal family follows from the written proof; these
finite checks do not establish global coverage or independent verification.
