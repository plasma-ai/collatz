---
name: theory/g0_cycles/L7917_cyclic_correction_compatibility/evidence
desc: "Block, completion and packet witnesses on the retained source words, including every cyclic boundary."
tags: []
sources: []
created: 2026-10-27T20:00:00Z
updated: 2026-10-27T20:17:14Z
---

# theory/g0_cycles/L7917_cyclic_correction_compatibility/evidence

[[theory/g0_cycles/L7917_cyclic_correction_compatibility/_index|..]]

[[theory/g0_cycles/L7917_cyclic_correction_compatibility/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python wiki/theory/g0_cycles/L7917_cyclic_correction_compatibility/evidence/main.py

The default is the full check, also valid under python -O. It uses the
repository tools package and Python standard library, with exact integers
and fractions. Expected runtime is below a minute on a current workstation.
The shared implementations and source words are under
`wiki/research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/evidence/`. No private paths or cached output are inputs.

The checker reports failure by nonzero exit. These are author checks of the
declared finite domains and witnesses, not an independent verification or
a proof of an open source-to-target implication. The argument and exact
coverage are stated on [[theory/g0_cycles/L7917_cyclic_correction_compatibility/_proof|the proof page]] and in the
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/cyclic_compatibility|compatibility account]].
