---
name: theory/g0_cycles/L2978_bounded_boundary_large_cycle_exclusion
desc: "Under the explicit minimum-height premise, at most fourteen parity-rotation boundaries exclude all coprime periods K>=2^24 without a gap-free assumption."
tags: []
sources: []
id: L2978
statement: >-
  Let a primitive nontrivial positive ordinary unit 3x+1 shortcut cycle have A rows, K odd rows, gcd(A,K)=1 and minimum m<(2^18433/3)K^(17/3). Set J={-K i mod A:b_i=1}, and let d be its number of cyclic boundaries. Then K>=2^24 and d<=14 cannot both hold. The minimum bound is an explicit hypothesis; no gap-free or depth-one assumption is made.
status: proved
tier: 0
depends_on: ["L2977"]
created: 2026-10-28T15:00:00Z
updated: 2026-11-26T21:53:56Z
---

# theory/g0_cycles/L2978_bounded_boundary_large_cycle_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2978_bounded_boundary_large_cycle_exclusion/_proof|_proof]]: Under the explicit minimum-height premise, at most fourteen parity-rotation boundaries exclude all coprime periods K>=2^24 without a gap-free assumption.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) gives the complete stated argument. No independent review, formal verification, claim of priority or resolution of L526 is asserted.

**Dependency roles.** [[theory/g0_cycles/L2977_rotation_discrepancy_cycle_exclusion/_index|L2977 supplies the interval block discrepancy and repeated-parity contradiction]].

**Conventions.** A shortcut source is one closed cyclic list of labels with
actual rows T_0(x)=x/2 and T_1(x)=(mu*x+c)/2 and parity word b_i.
There are A shortcut rows, K odd rows and positive odd-row exponents e_t;
B_t is the sum of the first t exponents, B_0=0 and B_K=A. Ordinary
means every label is an integer. Unit means mu=3,c=1. Primitive means
no shorter period. Minimum-rooted means x_0 is the minimum and a
minimum odd label. All shifted contexts belong to this same cyclic list.

## How to verify

From the repository root, run:

```sh
uv run --no-sync python wiki/research/g0_cycles/cyclic_lag_minors/height_rotation/evidence/main.py
```

The [[research/g0_cycles/cyclic_lag_minors/height_rotation/evidence/_index|evidence owner]] specifies the exact finite domains, retained inputs and controls. Written arguments supply the universal implications.

## Roadmap

The displayed conditional conclusion is complete at author standing. The [[research/g0_cycles/cyclic_lag_minors/height_rotation/_index|uniform source-conditioned selection sketch]] remains open at the compatible ordinary-source case.
