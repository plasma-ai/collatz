---
name: theory/g1_tower/L3456_integral_lift_phase_bound/evidence
desc: Full-kernel rational dual certificates, tested real-weight failures, actual positive realizers and affordable source-row repairs.
tags: []
sources: []
created: 2026-10-27T11:51:44Z
updated: 2026-10-27T11:51:44Z
---

# theory/g1_tower/L3456_integral_lift_phase_bound/evidence

[[theory/g1_tower/L3456_integral_lift_phase_bound/_index|..]]

[[theory/g1_tower/L3456_integral_lift_phase_bound/evidence/main.py|main.py]]: ...

***

The driver recomputes the rational Gram inverse and dual basis from
`assets/burst_dual.json`. It divides the kernel basis by 2-3X and checks
that the result is the full primitive lower-degree contact kernel before
using its duals. Every lower certificate therefore covers all integral lifts.

The source-aligned rows and the released lift are retained in the L3455
assets. The five strengthened penalties and their coefficient representatives
are in `assets/adaptive.json`; their reduction and exact lower costs are
rechecked. `assets/realizers.json` retains complete positive integer banks,
depths, gaps and clocks. Every shortcut letter and reset identity is checked.
No claim depends on a finite passing census or an infinite integer realizer.

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3456_integral_lift_phase_bound/evidence/main.py
```

These are author checks, not an independent verification. The default run
takes a few seconds for this finite collection on the development machine.
The `--quick` option runs the same finite checks. The driver writes no
success cache and returns a nonzero exit status on a failed check, including
under Python optimization.
