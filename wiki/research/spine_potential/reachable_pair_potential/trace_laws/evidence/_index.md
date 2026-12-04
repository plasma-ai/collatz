---
name: research/spine_potential/reachable_pair_potential/trace_laws/evidence
desc: "Exact guarded paths, rational affine laws and scoped floating diagnostics."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:30:52Z
---

# research/spine_potential/reachable_pair_potential/trace_laws/evidence

[[research/spine_potential/reachable_pair_potential/trace_laws/_index|..]]

[[research/spine_potential/reachable_pair_potential/trace_laws/evidence/exact_repairs.py|exact_repairs.py]]: ...

[[research/spine_potential/reachable_pair_potential/trace_laws/evidence/main.py|main.py]]: ...

[[research/spine_potential/reachable_pair_potential/trace_laws/evidence/press_positive.py|press_positive.py]]: ...

[[research/spine_potential/reachable_pair_potential/trace_laws/evidence/stopped_law.py|stopped_law.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/reachable_pair_potential/trace_laws/evidence/main.py
```

The default full run and `--quick` have the same coverage. Python integers
and Fraction check the complete mod-9 laws, the mod-27 and mod-729
cumulative counterexamples, singleton pair paths, changing-center identities,
61,440 matched-power source steps and the ordinary minus/five cycles.
The original-source first-hit census completes every source through 65536,
retaining its depth, odd count and full physical maximum; source-only and
confined laws are kept separately. NumPy binary64 FFTs and positive folds
through depth 11 are explicitly exploratory. Period tails have analytic
formulas, but floating roundoff is not certified. Expected runtime is seconds.

`main.py` uses the shared Checker and propagates every failed obligation,
including under Python optimization. Its three local modules retain the
exact formulas and witnesses; outputs are disposable and ignored. No
success cache is a premise, no external data is needed, and no finite census
establishes L529. The [[research/spine_potential/reachable_pair_potential/trace_laws/_index|owning construction distinguishes its closed identities from the remaining limit]].
