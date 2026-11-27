---
name: theory/g0_cycles/L2979_three_component_profile_exclusion
desc: "A gap-free depth-one profile with at most three interval components is excluded under the explicit minimum bound, with a complete finite remainder."
tags: []
sources: []
id: L2979
statement: >-
  Let K>1 and A be coprime positive integers with 1<A/K<2 and Lambda=A log 2-K log 3>0. Assume no 0<j<K and integer b have 0<b log 2-j log 3<Lambda. Let I be a subset of {1,...,K-1} with at most three interval components, and let B_t=floor(At/K)-1_I(At mod K), B_K=A. Suppose every exponent B_(t+1)-B_t is positive and the resulting positive closed unit source is rooted at its minimum m. If m<(2^18433/3)K^(17/3), the source is not ordinary. For K<262144 no minimum-height hypothesis is needed.
status: proved
tier: 0
depends_on: ["L2968", "L2976"]
created: 2026-10-28T15:00:00Z
updated: 2026-11-26T21:53:56Z
---

# theory/g0_cycles/L2979_three_component_profile_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2979_three_component_profile_exclusion/_proof|_proof]]: A gap-free depth-one profile with at most three interval components is excluded under the explicit minimum bound, with a complete finite remainder.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) gives the complete stated argument. No independent review, formal verification, claim of priority or resolution of L526 is asserted.

**Dependency roles.** [[theory/g0_cycles/L2968_full_phase_algebra_cofactors/_index|L2968 supplies the actual phase identity, full field norm and dyadic integrality]]; [[theory/g0_cycles/L2976_closed_product_depth_mass_height/_index|L2976 supplies the complete-source minimum and phase bounds]].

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
