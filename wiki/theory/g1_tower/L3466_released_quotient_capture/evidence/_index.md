---
name: theory/g1_tower/L3466_released_quotient_capture/evidence
desc: Exact coefficient lifts, source normalization, full-content controls, threshold identities, rational one-norm certificates and formal primitive-renewal tests.
tags: []
sources: []
created: 2026-10-27T20:00:00Z
updated: 2026-10-27T20:12:53Z
---

# theory/g1_tower/L3466_released_quotient_capture/evidence

[[theory/g1_tower/L3466_released_quotient_capture/_index|..]]

[[theory/g1_tower/L3466_released_quotient_capture/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3466_released_quotient_capture/evidence/main.py
```

The default is the complete check, normally a few minutes. Arithmetic
is integral or rational; it uses the declared repository environment and
the exact quotient helpers of L3461 and L3453 and the retained original
positive realizer at L3456. No LP solver is needed.
The retained `assets/l1_certificates.json` contains five families of
rational primal and dual vectors discovered by a numerical LP search.
The entry point reconstructs the source constraints from their named
inputs, checks every primal equality and dual inequality, and verifies
equal objectives. Cached verdicts are not inputs.

Coverage includes twelve fully released binary, burst, cycle and digit
windows; the raw/reset coefficient identity on five actual orbits;
nine moved threshold examples and an original-cut identity; the scaled
norm and common-three-content counterexamples; and the three cyclic
controls. It checks all five captured one-norm certificate families,
their finite-tail bounds and independent-row lower bounds. It also
regenerates seven mixed-rank cuts of the bounded-multiplier tape and
sixteen guarded candidates at four critical-tape cuts.
The original and moved full-image precision checks reconstruct the same
retained bank, keeping common image precision separate from a selected
row's higher precision.

The last two schedules are formal words, not infinite positive integer
orbits. Their finite tests support only the stated source interfaces and
primitive directions. The released asymptotic determinant/capture theorem
rests on the written proof. Auxiliary normalization, threshold, content
and slow-schedule statements are in
[[research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/source_branch_bounds|the source-branch argument]].
The complete entry propagates every failure through `Checker`, including
under optimized Python. Disposable regenerated products go to `output/`.
