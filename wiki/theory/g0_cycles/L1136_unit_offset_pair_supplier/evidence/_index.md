---
name: theory/g0_cycles/L1136_unit_offset_pair_supplier/evidence
desc: >-
  Recompute the complete bipartite all-weight counterexample, exact transport, positive four-sum and small-block calibration.
tags: []
sources: []
created: 2026-10-24T20:05:22Z
updated: 2026-10-24T20:09:18Z
---

# theory/g0_cycles/L1136_unit_offset_pair_supplier/evidence

[[theory/g0_cycles/L1136_unit_offset_pair_supplier/_index|..]]

[[theory/g0_cycles/L1136_unit_offset_pair_supplier/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L1136_unit_offset_pair_supplier/evidence/main.py
```

The full default uses the canonical L1057 word and its certified log helpers,
L1134's residue and envelope implementation, and L1135's generalized
weighted-pair remainder. It covers both orientations of every normalized
anchor/original comparison, each infinite tail under the written source
premises, independent defining rotation sums, literal-forcing identities,
the displayed four-sum and all eight integer controls. It also reconstructs
the one- and two-block finite remainder and checks its exact tail inequalities.
Expected runtime is about two minutes on one core. No discovery output is
read. `--quick` omits all-weight absence and does not establish the
refutation. Logs under ignored `output/` are not evidence inputs.
