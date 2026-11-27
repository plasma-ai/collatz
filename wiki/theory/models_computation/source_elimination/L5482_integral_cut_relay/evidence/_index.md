---
name: theory/models_computation/source_elimination/L5482_integral_cut_relay/evidence
desc: "Exact guards, local companions, signed boundaries and native control cycles for the integral-cut relay."
tags: []
sources: []
created: 2026-10-26T21:00:00Z
updated: 2026-10-26T21:10:14Z
---

# theory/models_computation/source_elimination/L5482_integral_cut_relay/evidence

[[theory/models_computation/source_elimination/L5482_integral_cut_relay/_index|..]]

[[theory/models_computation/source_elimination/L5482_integral_cut_relay/evidence/main.py|main.py]]: ...

***

[main.py](main.py) checks s in {2,3,4,6,12,24}, h in
{1,2,3,4,8,16,32}, and three consecutive allowed C for each pair:
126 guarded choices. Both b=1 and b=floor(s/2) are checked. It verifies
the actual words, positive inverse guards, equality of meetings, the local
contraction and a signed occupation boundary with an unchanged weight.
It also checks the small rank limitation, the native nontransfer example
and all four complete control cycles.

From the repository root:

    uv run --no-sync python wiki/theory/models_computation/source_elimination/L5482_integral_cut_relay/evidence/main.py

The run takes a few seconds, uses only exact integer and rational
arithmetic, and exits nonzero on failure even under Python optimization.
The infinite statement rests on the written proof. No global selection or
independent verification is asserted.
