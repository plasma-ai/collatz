---
name: theory/models_computation/L7974_finite_phase_memory_boundedness
desc: |
  L7974: An infinite native U/V integer trajectory with one fixed finite phase rule for its corrections is bounded.
tags: []
sources: []
id: L7974
statement: |
  Let t_0 belong to [1,4/3), choose V when t_n<9/8 and U
  otherwise, and multiply the phase by 32/27 or 8/9 respectively.
  Let (z_n) be an infinite integer trajectory of the native U,V maps
  of L7972. Suppose there are nonnegative integers r,s,N with N>=r
  and one function f on the length-(r+s+1) driver factors such that,
  for every n>=N, the correction c_n in Q_n z_(n+1)=p_n z_n+c_n
  equals f(w_(n-r),...,w_(n+s)). Here (p_n,Q_n) is (8,9) for U
  and (32,27) for V, and c_n belongs to the native digit set.
  Then the integer sequence (z_n) is bounded in absolute value.
status: proved
tier: 0
depends_on: [L7972]
created: 2026-10-28T04:10:00Z
updated: 2026-10-28T04:18:14Z
---

# theory/models_computation/L7974_finite_phase_memory_boundedness

[[theory/models_computation/_index|..]]

[[theory/models_computation/L7974_finite_phase_memory_boundedness/_proof|_proof]]: Exact finite-jump decomposition and repeated-block divisibility exclude nonzero drift for one infinite integer trajectory.

***

**Standing.** Complete author-recorded argument, tier 0; no independent
or formal verification. The [proof](_proof.md) decomposes a finite phase
rule into a signed drift and a bounded term. Repeated phase blocks and
ordinary integer divisibility exclude nonzero drift.

**Dependency role.**
[[theory/models_computation/L7972_native_a_return_maps/_index|L7972 supplies the native maps, digit sets and exact critical phase]].
No confined-rank theorem or provisional infinite-fibre argument is used.

The fixed finite rule is an additional hypothesis. Allowing its window to
increase with time does not satisfy the statement. This is not a proof of
native termination, logarithmic lifetime, original Collatz boundedness,
or original-endpoint coverage. The core fixed points remain permitted.

**How to verify.** Read the proof, then from the repository root run:

```sh
uv run --no-sync python wiki/research/record_depth_duality/evidence/main.py --correction-memory-only
```

The exact rational decomposition and phase-comparison checks are described
in the [[research/record_depth_duality/evidence/_index|finite evidence account]].
They test the constructions; the proof supplies the infinite conclusion.

## Roadmap

The stated restricted boundedness is proved at author standing.
[[research/record_depth_duality/annular_cycles/correction_memory|The correction-discrepancy construction]]
retains the open passage from an actual source to a useful phase rule and
the cumulative cost of exceptions.
