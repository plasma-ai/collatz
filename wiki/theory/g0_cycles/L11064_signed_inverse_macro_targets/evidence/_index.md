---
name: theory/g0_cycles/L11064_signed_inverse_macro_targets/evidence
desc: "Six exact returning target words and checks of the signed inverse lattice, ordinary local admission, rational closure and native controls."
tags: []
sources: []
created: 2026-10-29T05:25:07Z
updated: 2026-10-29T05:35:49Z
---

# theory/g0_cycles/L11064_signed_inverse_macro_targets/evidence

[[theory/g0_cycles/L11064_signed_inverse_macro_targets/_index|..]]

[[theory/g0_cycles/L11064_signed_inverse_macro_targets/evidence/main.py|main.py]]: ...

***

Run [main.py](main.py) from the repository root:

    uv run --no-sync python -O wiki/theory/g0_cycles/L11064_signed_inverse_macro_targets/evidence/main.py

The inputs are [assets/targets.json](assets/targets.json), containing
six explicit positive words, and the literal source template at
`wiki/theory/g0_cycles/L11060_anticycle_conductor_resonance/evidence/assets/template.json`.
The words are construction witnesses; the checker does not rely on
the search that found them. Standard-library exact integer and rational
arithmetic checks every word, signed source transport, the boundary
residue and target valuations. Local source blocks include counts
zero through twenty and both signs of the forcing. Selected complete
rational orders check target seams and do not exhibit an ordinary source.
Native signed and multiplier control cycles are replayed.

The run takes a few seconds, writes no files and fails explicitly under
Python optimization. The owning proof's concatenation argument supplies
arbitrary order of the three stated patterns; finite controls alone
would not establish that conclusion. There is no independent review.
