---
name: theory/g1_tower/L1462_joint_carry_evaluation/evidence
desc: |
  Exact finite evidence for joint carry lattices and endpoint grouping gains,
  including direct shortcut controls and repeated-depth seed identities.
tags: []
sources: []
created: 2026-10-25T01:12:06Z
updated: 2026-10-25T01:19:08Z
---

# theory/g1_tower/L1462_joint_carry_evaluation/evidence

[[theory/g1_tower/L1462_joint_carry_evaluation/_index|..]]

[[theory/g1_tower/L1462_joint_carry_evaluation/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L1462_joint_carry_evaluation/evidence/main.py
```

The same command with `python -O` retains every check. There is no reduced
mode or required input file. The deterministic full run normally takes
under a second. Dependencies are the prepared project and python-flint.
It uses integers, rational numbers, and exact polynomial determinants;
no certificate comparison uses floating point.

The entry point checks the two retained counterexamples, 500 fixed-seed
sampled actual tapes (482 rank-two joint instances), 4,715 prefix restarts
with initial bank divisible by 3, every partition on those finite tapes,
80 pairs of endpoint gains, six actual signed cyclic controls, nine seed
identities modulo 2^220, and 18 finite moment determinants. It verifies
actual tapes again by shortcut iteration. Witness depths, seeds and the
deterministic sample seed are in `util/finite.py`; there are no private
inputs or cached success files. Every failed obligation raises a nonzero
exit through the shared Checker, even under optimization.

These finite checks support L1462 and L1463 and the seed decomposition
used in the related research page. Their general statements rest on the
written proofs. No infinite H1 realizer or uniform arithmetic supplier is
inferred from the census. The entry point writes no files.
