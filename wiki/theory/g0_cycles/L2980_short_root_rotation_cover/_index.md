---
name: theory/g0_cycles/L2980_short_root_rotation_cover
desc: "A closed positive rational source defeats both a bounded minimum residue window and every paid unit-rotation repetition test."
tags: []
sources: []
id: L2980
statement: >-
  For every primitive positive minimum-rooted rational unit source with coprime gap-free totals, nonnegative depths n_(At mod K)=floor(At/K)-B_t, depth-mass endpoints LM=3^K sum_r 2^(-n_r)/(6D) and HM=2^A sum_r 2^(-n_r)/(3D), one of the following holds. The least ordinary forward residue R_h, h=min{j>=0:2^j>HM}+4, lies outside [LM,HM]; or some unit p modulo A has A>d_p Lstar, where d_p is the cyclic boundary count of {-p i:b_i=1}, Lstar=ceil(max_(0<=i<A)(A k_i-K i)/K)+min{j>=0:2^j>(2^A/3^K)K 2^A/(3D)}, and k_i counts preceding odd rows.
status: refuted
tier: 0
depends_on: ["L2976", "L2977"]
created: 2026-10-28T15:00:00Z
updated: 2026-11-26T21:53:56Z
---

# theory/g0_cycles/L2980_short_root_rotation_cover

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2980_short_root_rotation_cover/_refutation|_refutation]]: A closed positive rational source defeats both a bounded minimum residue window and every paid unit-rotation repetition test.

***

**Standing.** Author-recorded, tier 0. The [refutation](_refutation.md) gives the complete stated argument. No independent review, formal verification, claim of priority or resolution of L526 is asserted.

**Dependency roles.** [[theory/g0_cycles/L2976_closed_product_depth_mass_height/_index|L2976 supplies the complete-source minimum and phase bounds]]; [[theory/g0_cycles/L2977_rotation_discrepancy_cycle_exclusion/_index|L2977 supplies the interval block discrepancy and repeated-parity contradiction]].

**Conventions.** A shortcut source is one closed cyclic list of labels with
actual rows T_0(x)=x/2 and T_1(x)=(mu*x+c)/2 and parity word b_i.
There are A shortcut rows, K odd rows and positive odd-row exponents e_t;
B_t is the sum of the first t exponents, B_0=0 and B_K=A. Ordinary
means every label is an integer. Unit means mu=3,c=1. Primitive means
no shorter period. Minimum-rooted means x_0 is the minimum and a
minimum odd label. All shifted contexts belong to this same cyclic list.

Gap-free means Lambda=A log 2-K log 3>0 and no integers
0<j<K,b satisfy 0<b log 2-j log 3<Lambda. Here D=2^A-3^K.
Cyclic boundary counts include the seam at residue zero. Rational
source parities are interpreted modulo two with odd denominators.

## How to verify

From the repository root, run:

```sh
uv run --no-sync python wiki/research/g0_cycles/cyclic_lag_minors/height_rotation/evidence/main.py
```

The [[research/g0_cycles/cyclic_lag_minors/height_rotation/evidence/_index|evidence owner]] specifies the exact finite domains, retained inputs and controls. Written arguments supply the universal implications.

## Roadmap

The displayed claim disposition is complete at author standing. The [[research/g0_cycles/cyclic_lag_minors/height_rotation/_index|uniform source-conditioned selection sketch]] remains open at the compatible ordinary-source case.
