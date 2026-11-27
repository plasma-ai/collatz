---
name: theory/g0_cycles/L2723_full_u_expanded_cut_obstruction/evidence
desc: "All-pair exact checks of the enlarged full-U obstruction and its strict weighted and three-point repairs."
tags: []
sources: []
created: 2026-10-28T16:25:57Z
updated: 2026-10-28T16:25:57Z
---

# theory/g0_cycles/L2723_full_u_expanded_cut_obstruction/evidence

[[theory/g0_cycles/L2723_full_u_expanded_cut_obstruction/_index|..]]

[[theory/g0_cycles/L2723_full_u_expanded_cut_obstruction/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L2723_full_u_expanded_cut_obstruction/evidence/main.py
```

The only input is `assets/word.json`, a complete word obtained by replacing
integer U-path segments and relocating compatible self-loop edges while
optimizing a finite cut objective. Discovery is not part of the proof.
The checker evaluates direct closed-word sums, all four stated pair families,
the named repairs, the entire source path and both conductors' equations.

It uses the standard library, `tools.Checker`, `tools.evidence_parser`, and
the exact formulas in
`wiki/research/g0_cycles/full_u_weighted_selection/evidence/util/model.py`.
All dependencies are retained in the corpus. It writes no files, takes under
a minute and less than 512 MiB, and remains effective under optimization.
It is an author check, with no weighted-tail or universal coverage claim.
