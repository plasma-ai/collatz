---
name: theory/spine_potential/paid_excursion/L9024_conditional_live_ancestry_mean/evidence
desc: "Exact finite carry, collision, complete-block and native-reflection checks for the conditional Haar mean."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T18:33:45Z
---

# theory/spine_potential/paid_excursion/L9024_conditional_live_ancestry_mean/evidence

[[theory/spine_potential/paid_excursion/L9024_conditional_live_ancestry_mean/_index|..]]

[[theory/spine_potential/paid_excursion/L9024_conditional_live_ancestry_mean/evidence/main.py|main.py]]: ...

***

`main.py` reconstructs all 30084 nonempty live words with at most
thirteen odd letters. It checks their full affine carries, positive
least endpoints and sources, and endpoint multiplicities at fixed
length and odd count. Seven complete residue-block tests compare
literal endpoint admission with the exact conditional word masses.
Sign reflection and the all-odd negative cycle remain controls.

The checker uses integers and rational arithmetic, has no external
inputs, and runs in a few seconds. Full and `--quick` have identical
coverage. Its finite coverage does not certify an infinite theorem;
the [proof](../_proof.md) supplies that argument. It creates no output
files and reads no cached success records.
