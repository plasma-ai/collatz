---
name: theory/g0_cycles/L9053_compatible_boundary_substitutions/evidence
desc: "Six common-map cores and ten state bridges, with exact whole-word composition checks."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T10:08:14Z
---

# theory/g0_cycles/L9053_compatible_boundary_substitutions/evidence

[[theory/g0_cycles/L9053_compatible_boundary_substitutions/_index|..]]

[[theory/g0_cycles/L9053_compatible_boundary_substitutions/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L9053_compatible_boundary_substitutions/evidence/main.py
```

The checker certifies all six 121-cores, ten two-state cores, and both
unbounded-edge coefficients. It tests all 216 three-block lists with
one-run lengths1,...,6, and all 1110 lists of one through three
blocks on {1,2,3,4,7,11,13,14,15,21}. Exactly662 of the latter
admit a closed state parse. Selected tails make D positive; complete
numerators, gcds, all rotations, repeated presentations and original
primitive ranks are independently replayed. Native signed and
multiplier-five cycles are retained, as is the exact r=7 first-return
count failure of the121-map. These finite tests supplement
the unbounded identities, without promoting the author tier.
No external input or output; a few seconds and less than1 GiB.
