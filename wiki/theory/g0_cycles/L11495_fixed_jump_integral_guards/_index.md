---
name: theory/g0_cycles/L11495_fixed_jump_integral_guards
title: "Complete integer guard enumeration at a fixed smooth jump"
desc: "For charts F=-b+rho(t+a), G=-d+sigma(t+c), with a,b,c,d in P of L11491, at positive integer x,y, with positive integer prime-to-six contents and sigma/rho=3^k/2^h, h,k>0, all nondegenerate coincidences are covered by the finite divisor compiler in the proof. For (h,k)=(8,5),(19,12),(65,41),(84,53),(485,306),(1054,665), none has both x,y>304641, including degenerate anchor cases."
tags: []
sources: []
id: L11495
statement: "For charts F=-b+rho(t+a), G=-d+sigma(t+c), with a,b,c,d in P of L11491, at positive integer x,y, with positive integer prime-to-six contents and sigma/rho=3^k/2^h, h,k>0, all nondegenerate coincidences are covered by the finite divisor compiler in the proof. For (h,k)=(8,5),(19,12),(65,41),(84,53),(485,306),(1054,665), none has both x,y>304641, including degenerate anchor cases."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T04:33:15Z
---

# Complete integer guard enumeration at a fixed smooth jump

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L11495_fixed_jump_integral_guards/_proof|_proof]]: Author-recorded argument, precise premises, and exact computational reduction.

***

The enumeration has no height or arbitrary slope cutoff. It addresses one
fixed-jump coincidence. It does not exclude schedules with several switches,
different contents, or other smooth jumps.

## Standing and verification

Author-recorded, tier 0. No independent review or formal verification is
claimed. The proof records its external premises and finite reductions.
Run the shared exact evidence from the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/native_boundary_occupation/evidence/main.py
```

The [evidence contract](../../../research/g0_cycles/native_boundary_occupation/evidence/_index.md)
states coverage and limitations. Passing it does not verify the analytic proof
or its published premises.

## Roadmap

The stated proposition has a complete author-recorded argument in
[_proof.md](_proof.md). The
[[research/g0_cycles/native_boundary_occupation/_index|research sketch explains its role and the remaining output supplier]].
