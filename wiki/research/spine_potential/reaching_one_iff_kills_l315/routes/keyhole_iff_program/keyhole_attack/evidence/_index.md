---
name: research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/evidence
desc: |
  Exact carry-replacement diagnostics, actual companion mergers,
  complete terminating pd controls, and a longer-word counterexample
  to a false carry-rigidity generalization.
tags: []
sources: []
created: 2026-10-20T15:26:00Z
updated: 2026-10-20T15:35:15Z
---

# research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/evidence

[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/_index|..]]

[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/evidence/main.py|main.py]]: ...

***

Run `main.py` from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/evidence/main.py
```

The adjacent `assets/prefix_mergers.json` retains the complete
terminating words of `492783`, `25839` and `27`, obtained by
direct forward iteration from the named seeds. These finite
words end at `1`, whose future is the proved `10` cycle.
The driver requires all named witnesses and validates the word
domains and lengths before checking their mathematics.
The driver therefore checks the first two seeds' pd property and
selected return against their complete infinite tails. None has
H1. Their use is to test the construction, not the hypothesis of
the conjectured kill.

The equal-length diagnostic enumerates all competing words with
at least as many ones for the twenty prefixes
`1^d 0 1^b 0^g`, `d=4,...,8`, `b=floor((5d+2)/3)`,
`g=1,...,4`. It finds neither a larger same-one-count carry in
the congruence fibre nor any congruent increased-one-count carry.
This finite enumeration proves only those twenty finite results.

The unequal-length grid uses `d=2,...,8`, `b=1,...,6`,
`g=1,...,3`, `q=4,...,10`: 882 exact cases. CRT chooses a
positive seed satisfying both the actual prefix cylinder and
`3^q|4n+3`. Direct iteration checks the full two prefixes and
their common endpoint, in addition to the carry identity.
The universal merger follows from the written algebra.

The driver also checks the elementary first-gap rewrite, the
failed guard at `141`, the alternative companion `4n+1` at
`n=319`, and the 70-letter counterexample to the proposed
no-`00` rigidity. Default and `--quick` have identical
coverage, expected within a few seconds. Dependencies are
stdlib, `tools`, and the adjacent JSON; no files are written.

The universal positive-anchor and single-block counting bounds
have separate entry points beside L827 and L828.
