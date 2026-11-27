---
name: theory/g1_tower/L3458_dilated_odd_index_persistence/evidence
desc: Exact finite dilation controls for odd seven, changed future tolls, bounded-coefficient positive pairs and their paid bounds.
tags: []
sources: []
created: 2026-10-27T11:51:44Z
updated: 2026-10-27T11:51:44Z
---

# theory/g1_tower/L3458_dilated_odd_index_persistence/evidence

[[theory/g1_tower/L3458_dilated_odd_index_persistence/_index|..]]

[[theory/g1_tower/L3458_dilated_odd_index_persistence/evidence/main.py|main.py]]: ...

***

The default driver reconstructs complete integer kernels for k=2,3,5,8,
including released contacts below k and the boundary c=k. It checks the
positive pair, its coefficient-derived precision, the exact norm inequality,
and actual positive finite realizers with a changed next gap. The universal
odd-factor persistence and norm growth are proved in the proof page;
the observed boundary removal of seven is only a finite check.

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3458_dilated_odd_index_persistence/evidence/main.py
```

These are author checks, not an independent verification. The default run
takes a few seconds for this finite collection on the development machine.
The `--quick` option runs the same finite checks. The driver writes no
success cache and returns a nonzero exit status on a failed check, including
under Python optimization.
