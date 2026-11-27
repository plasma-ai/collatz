---
name: theory/models_computation/L5112_no_affine_burst_rank/evidence
desc: "Direct integer replay of the fixed-unit upward return from 41 to 167 and all four control cycles."
tags: []
sources: []
created: 2026-10-26T06:09:39Z
updated: 2026-10-26T06:09:39Z
---

# theory/models_computation/L5112_no_affine_burst_rank/evidence

[[theory/models_computation/L5112_no_affine_burst_rank/_index|..]]

[[theory/models_computation/L5112_no_affine_burst_rank/evidence/main.py|main.py]]: ...

***

`main.py` embeds the seven exact rows printed in the proof, reconstructs
each by shortcut iteration, and checks their concatenation and endpoint
addresses. A search for upward returns to a fixed odd unit found the path;
replaying that search is unnecessary to verify it. The four control cycles
are reconstructed with their actual multipliers and offsets.

Run the command on the claim card from the repository root. Expected runtime
is a few seconds or less. All arithmetic is integral, checks survive Python
optimization, and no external inputs or generated outputs are used. The
finite witness forces a negative slope by telescoping; the contradiction
with a lower bound is the separate elementary argument in the proof.
