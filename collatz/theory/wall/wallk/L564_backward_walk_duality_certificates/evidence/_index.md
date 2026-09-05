---
name: theory/wall/wallk/L564_backward_walk_duality_certificates/evidence
desc: |
  Machine evidence for L564: the walk bijection by brute force over
  every residue class modulo 3^tau, the threshold-pruned census with
  the left-extension pin and representative monotonicity asserted on
  every edge, the retained counts and four per-depth minima with word
  witnesses, and the stem/off-stem closed forms rebuilt from the
  definition alone.
tags: []
sources: []
created: 2026-07-27T12:31:08Z
updated: 2026-09-05T00:54:50Z
---

# theory/wall/wallk/L564_backward_walk_duality_certificates/evidence

[[theory/wall/wallk/L564_backward_walk_duality_certificates/_index|..]]

[[theory/wall/wallk/L564_backward_walk_duality_certificates/evidence/main.py|main.py]]: ...

***

- **Definitional layer.** The census recursion
  `g_{as} = g_s + 3^|s| 2^(-A_{as})` is checked against the summand rule for
  `c_w` on every binary word to the cross-check depth, and the walk `W` is run
  on **every** residue class modulo `3^tau`: the surviving count is exactly
  `2^tau` and `gamma` of the reversed read letters returns the class. This
  verifies clause (1) in both directions rather than word-side only.
- **Census.** A depth-first threshold-pruned enumeration. Every edge asserts
  that the child class is a unit, that it satisfies the left-extension pin, and
  that its representative is at least the parent's — the three facts clause (2)
  rests on. Per depth it prints the retained count, `min(all)`, `min off-stem`,
  `min odd off-stem`, and `min odd off-stem restricted to prefix-drift-
  subcritical c_0 = 2 words`, each with a word witness, and marks any value that
  would exceed the threshold as undetermined rather than reporting it.
- **Certificate.** The run prints the least depth from which every off-stem
  class exceeds the threshold, the deepest off-stem word at or below it, and the
  retained count at depths 55 and beyond.
- **Witnesses and closed forms.** Each deep minimum in the claim statement, and
  each of the four closed forms of clause (3), is rebuilt from the bare
  definition of `c_w` and one modular inverse — a code path that shares nothing
  with the enumeration.

Quick mode (`--quick`) runs the census at `Y = 10^6` to depth 35, well under a
second, and is enough to exhibit the whole structure including the
two-stems-only tail. Full mode runs at `Y = 5*10^9` to depth 56, a few
minutes, and is what certifies clause (4) and the minima table through
`tau = 53`. Both modes print every number the claim states and mirror the full
transcript to `output/census_table_quick.txt` / `output/census_table_full.txt`
— generated tables with no independent evidentiary weight.

The finite minima and witness table is retained at
`assets/census_table_full.txt` as an input to the walk-survival reformulation
checks. Retaining that input does not certify the computations that produced it.
