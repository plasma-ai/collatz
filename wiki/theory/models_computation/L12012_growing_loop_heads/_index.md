---
name: theory/models_computation/L12012_growing_loop_heads
title: "Compatible growing loop heads"
desc: "A nonlinear incoming valuation guard constructs smaller unit heads at every ternary depth, but does not cover all switching domains."
tags: []
sources: []
id: "L12012"
statement: "Let y>1 be a positive unit with D=v3(y-1)>=1, u=(y-1)/3^D, and z=1+4^D u. Let rho(D) be the least positive p satisfying 3^(D+p)>2^(2D+p). If v3(4^D u+2)>=rho(D)+1, the smallest halted unit odd ancestor a=A(z) has depth p>=rho(D), satisfies 1<a<y, and the literal word 1^p(10)^D maps a to y. The guard contains an infinite progression for every D. Certification transfers under the earlier-unit premise of L12007; universal coverage is not asserted."
status: proved
tier: 0
depends_on: ["L12009", "L12007"]
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T10:22:37Z
---

# Compatible growing loop heads

[[theory/models_computation/_index|..]]

[[theory/models_computation/L12012_growing_loop_heads/_proof|_proof]]: A nonlinear incoming valuation guard constructs smaller unit heads at every ternary depth, but does not cover all switching domains.

***

**Statement.** Let y>1 be a positive unit with D=v3(y-1)>=1, u=(y-1)/3^D, and z=1+4^D u. Let rho(D) be the least positive p satisfying 3^(D+p)>2^(2D+p). If v3(4^D u+2)>=rho(D)+1, the smallest halted unit odd ancestor a=A(z) has depth p>=rho(D), satisfies 1<a<y, and the literal word 1^p(10)^D maps a to y. The guard contains an infinite progression for every D. Certification transfers under the earlier-unit premise of L12007; universal coverage is not asserted.

**Standing.** Author-recorded, tier 0. The [full argument](_proof.md) has no independent examination or Lean verification. No full Collatz proof or global reserve payment is asserted.

**Dependency roles.** [[theory/models_computation/L12009_incoming_odd_root_coordinates/_index|L12009 defines the smallest halted unit incoming odd ancestor and its exact depth]]. [[theory/models_computation/L12007_compatible_source_mergers/_index|L12007 transfers a literal smaller-unit merger to source certification under its induction premise]].

**How to verify.** Read the proof and run the shared [exact evidence](../../../research/models_computation/nonlinear_divisibility_reserves/source_ordered/growing_mergers/evidence/main.py):

```sh
uv run --no-sync python wiki/research/models_computation/nonlinear_divisibility_reserves/source_ordered/growing_mergers/evidence/main.py
```

The finite replay does not prove the infinite statements without the argument. All checks remain active under python -O; no Lean or external theorem is used.

## Roadmap

The stated result is closed at author standing. The [[research/models_computation/nonlinear_divisibility_reserves/source_ordered/growing_mergers/_index|growing merger sketch retains the all-input coverage and switching gap]]; the three block exclusions and optional floors remain separate.
