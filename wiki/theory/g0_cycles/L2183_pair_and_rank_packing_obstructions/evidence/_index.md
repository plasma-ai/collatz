---
name: theory/g0_cycles/L2183_pair_and_rank_packing_obstructions/evidence
desc: >-
  Exact finite reconstruction of both packing counterexamples, their
  stronger tuple witnesses, 65 calibration words and six integer controls.
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-12-04T04:00:12Z
---

# theory/g0_cycles/L2183_pair_and_rank_packing_obstructions/evidence

[[theory/g0_cycles/L2183_pair_and_rank_packing_obstructions/_index|..]]

[[theory/g0_cycles/L2183_pair_and_rank_packing_obstructions/evidence/main.py|main.py]]: ...

***

From the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L2183_pair_and_rank_packing_obstructions/evidence/main.py
```

The default run checks every finite clause of L2183 using exact integers
and fractions, including all 3003 comparisons between the 78 pair sums
on the twelve-rank prefix. Exact zeros are counted separately. Runtime
is a few seconds and memory is below 256 MiB. No optional search range
or cached success supplies a proof clause.

The input `assets/packing.json` retains the literal words and tuple
positions found by finite searches. The 65 calibration rows come from
four specified length-and-total cells; they form a retained sample,
not an exhaustive classification or a probabilistic premise. Every
calibration row is reconstructed and checked both as a pairwise ghost
and as a four-value failure. The six controls use their literal maps.

The all-width digit theorem L2182 has a separate noncomputational proof;
this entry point does not verify it or a uniform adaptive selector.

`assets/README.md` describes the files in `assets/`.
