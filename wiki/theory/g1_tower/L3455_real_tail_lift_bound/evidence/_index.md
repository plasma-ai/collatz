---
name: theory/g1_tower/L3455_real_tail_lift_bound/evidence
desc: Complete finite source kernels, exact real-tail inequalities and actual coefficient lifts for the binary and burst repairs.
tags: []
sources: []
created: 2026-10-27T11:51:44Z
updated: 2026-10-27T11:51:44Z
---

# theory/g1_tower/L3455_real_tail_lift_bound/evidence

[[theory/g1_tower/L3455_real_tail_lift_bound/_index|..]]

[[theory/g1_tower/L3455_real_tail_lift_bound/evidence/main.py|main.py]]: ...

***

The assets retain the source coefficients, full contact bases where needed,
ordinary image lifts and the source-aligned replacements. The driver
regenerates each source from its definition, verifies full integral kernel
membership and completeness, and checks exact Gauss reduction, finite-tail
identities, common precision and paid gains. All comparisons use integer
or rational arithmetic. Floating-point logs are not inputs.

The binary sources use the definition retained with L3450. The irregular
burst and rational control definitions are in L3453's shared exact routines.
The burst files are also used by L3456 to certify the cost of every lift of
a selected image. Retained success banners or discovery outputs are not used.

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3455_real_tail_lift_bound/evidence/main.py
```

These are author checks, not an independent verification. The default run
takes a few seconds for this finite collection on the development machine.
The `--quick` option runs the same finite checks. The driver writes no
success cache and returns a nonzero exit status on a failed check, including
under Python optimization.
