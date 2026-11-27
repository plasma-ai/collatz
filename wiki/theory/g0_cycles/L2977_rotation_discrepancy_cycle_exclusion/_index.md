---
name: theory/g0_cycles/L2977_rotation_discrepancy_cycle_exclusion
desc: "An arbitrary-depth parity rotation supplies a paid height and repeated-word exclusion criterion."
tags: []
sources: []
id: L2977
statement: >-
  Let a primitive positive closed shortcut source have odd integer multiplier mu>=3, positive odd integer forcing c, A rows and 0<K<A odd rows, with D=2^A-mu^K>0. For any 0<p<A coprime to A let J={-p i mod A:b_i=1}, d its number of cyclic boundaries, and C the sum of the partial quotients of p/A=[0;a_1,...,a_s] with a_s>=2. Put E=ceil(3dAC/(2K)), H0=c K 2^A/(mu D), and L=E+min{h>=0 integer:2^h>(2^A/mu^K)H0}. If A>dL, the source is not ordinary. No gap-free, coprime-total or profile-depth assumption is required.
status: proved
tier: 0
depends_on: ["L2976"]
created: 2026-10-28T15:00:00Z
updated: 2026-11-26T21:53:56Z
---

# theory/g0_cycles/L2977_rotation_discrepancy_cycle_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2977_rotation_discrepancy_cycle_exclusion/_proof|_proof]]: An arbitrary-depth parity rotation supplies a paid height and repeated-word exclusion criterion.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) gives the complete stated argument. No independent review, formal verification, claim of priority or resolution of L526 is asserted.

**Dependency roles.** [[theory/g0_cycles/L2976_closed_product_depth_mass_height/_index|L2976 supplies the complete-source minimum and phase bounds]].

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

The displayed claim disposition is complete at author standing. The [[research/g0_cycles/cyclic_lag_minors/height_rotation/_index|uniform source-conditioned selection sketch]] remains open at the compatible ordinary-source case.
