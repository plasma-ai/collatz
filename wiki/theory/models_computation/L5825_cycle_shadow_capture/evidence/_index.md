---
name: theory/models_computation/L5825_cycle_shadow_capture/evidence
desc: "Literal packet, symbolic-cylinder, delayed-stem and native-basin checks with exact integer endpoints."
tags: []
sources: []
created: 2026-10-27T12:45:00Z
updated: 2026-10-27T13:12:19Z
---

# theory/models_computation/L5825_cycle_shadow_capture/evidence

[[theory/models_computation/L5825_cycle_shadow_capture/_index|..]]

[[theory/models_computation/L5825_cycle_shadow_capture/evidence/main.py|main.py]]: ...

***

The entry point replays both short families through r=3204 and r=801,
the third family through r=4096, and the delayed family at r=4,292,580,1156.
It checks actual forward branches, inverse guards, the shadow head, and an
independent forward replay from each smaller endpoint to its meeting.
The largest third-family original has 12292 bits. The four native control
basins are computed to their actual cycles. Runtime is seconds and all
arithmetic is exact. The infinite statements follow from the symbolic guards
and transfer identities, not from the finite replay range.
