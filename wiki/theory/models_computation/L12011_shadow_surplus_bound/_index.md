---
name: theory/models_computation/L12011_shadow_surplus_bound
title: "A fixed-surplus shadow obstruction"
desc: "A positive rational shadow reduces bounded incoming odd surplus to finitely many terminating seeds and bounded terminal loops."
tags: []
sources: []
id: "L12011"
statement: "For a literal halted shortcut word W taking 1<a<n to n, let D=v3(n-1)>=1, p be its odd-letter count, and e=p-D. Then e>=1. If 1<=e<=E and n>=2(3/2)^E, D<=P_E+L_E, where P_E is the maximum first-hit odd count among terminating positive integers c<2(3/2)^E-1 and L_E is the largest nonnegative integer l with (4/3)^l<2(3/2)^E. For e=1 the only smaller-head words are W=110, n=4 modulo 9, a=(8n-5)/9. No fixed odd surplus covers unbounded D."
status: proved
tier: 0
depends_on: ["L12008"]
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T10:22:37Z
---

# A fixed-surplus shadow obstruction

[[theory/models_computation/_index|..]]

[[theory/models_computation/L12011_shadow_surplus_bound/_proof|_proof]]: A positive rational shadow reduces bounded incoming odd surplus to finitely many terminating seeds and bounded terminal loops.

***

**Statement.** For a literal halted shortcut word W taking 1<a<n to n, let D=v3(n-1)>=1, p be its odd-letter count, and e=p-D. Then e>=1. If 1<=e<=E and n>=2(3/2)^E, D<=P_E+L_E, where P_E is the maximum first-hit odd count among terminating positive integers c<2(3/2)^E-1 and L_E is the largest nonnegative integer l with (4/3)^l<2(3/2)^E. For e=1 the only smaller-head words are W=110, n=4 modulo 9, a=(8n-5)/9. No fixed odd surplus covers unbounded D.

**Standing.** Author-recorded, tier 0. The [full argument](_proof.md) has no independent examination or Lean verification. No full Collatz proof or global reserve payment is asserted.

**Dependency roles.** [[theory/models_computation/L12008_joint_initial_odd_obstruction/_index|L12008 gives the necessary strict incoming odd-count inequality]].

**How to verify.** Read the proof and run the shared [exact evidence](../../../research/models_computation/nonlinear_divisibility_reserves/source_ordered/growing_mergers/evidence/main.py):

```sh
uv run --no-sync python wiki/research/models_computation/nonlinear_divisibility_reserves/source_ordered/growing_mergers/evidence/main.py
```

The finite replay does not prove the infinite statements without the argument. All checks remain active under python -O; no Lean or external theorem is used.

## Roadmap

The stated result is closed at author standing. The [[research/models_computation/nonlinear_divisibility_reserves/source_ordered/growing_mergers/_index|growing merger sketch retains the all-input coverage and switching gap]]; the three block exclusions and optional floors remain separate.
