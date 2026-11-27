---
name: theory/g1_tower/L3281_three_phase_higher_jets/evidence
desc: |
  Exact primitive pencils check the packet lower bounds at every Hasse
  order, with multiplier and sign controls and a concavity counterexample.
tags: []
sources: []
created: 2026-10-26T11:30:00Z
updated: 2026-10-26T11:34:50Z
---

# theory/g1_tower/L3281_three_phase_higher_jets/evidence

[[theory/g1_tower/L3281_three_phase_higher_jets/_index|..]]

[[theory/g1_tower/L3281_three_phase_higher_jets/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3281_three_phase_higher_jets/evidence/main.py
```

The script constructs fresh exact rational determinant pencils with
L3000's reusable constructor, computes their primitive coefficient
content, and evaluates every Hasse derivative at a sufficiently precise
compatible seed. It compares these values with both the partial-packet
bound and the uniform `k ell_n` bound. Full mode tests all shifts at
orders 7 and 14, selected shifts at orders 21 and 28, and both offset
signs for multipliers 3 and 5. Quick mode keeps orders 7 and 14 and
selected control shifts. All checks use the repository Checker and
remain active under optimized Python.

The exact order-14 minimum profile also tests that the losses have
increments 349 and then 350 at orders three and four. Thus the exact
loss profile need not be concave. The proved concavity applies only to
the explicit upper bound Gamma. These finite checks do not prove the
all-order inequality, cofinal full rank, or arithmetic escape.
