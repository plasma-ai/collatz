---
name: theory/g0_cycles/L2981_three_component_full_norm_cover
desc: "Full two-three norm strictness fails for a valid gap-free depth-one profile with only three components."
tags: []
sources: []
id: L2981
statement: >-
  For every coprime gap-free pair (A,K) with 1<A/K<2, and every nonempty subset I of {1,...,A-K-1} with at most three interval components, the valid primitive positive minimum-rooted unit source with B_t=floor(At/K)-1_I(At mod K) satisfies N_(2,3)(Norm G)<1. Here theta^K=2, F=sum_(t=0)^(K-1) theta^(K B_t-A t), G=F/(theta^A-3), and N_(2,3)(z)=|z|_infinity |z|_2 |z|_3.
status: refuted
tier: 0
depends_on: ["L2968"]
created: 2026-10-28T15:00:00Z
updated: 2026-11-26T21:53:56Z
---

# theory/g0_cycles/L2981_three_component_full_norm_cover

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2981_three_component_full_norm_cover/_refutation|_refutation]]: Full two-three norm strictness fails for a valid gap-free depth-one profile with only three components.

***

**Standing.** Author-recorded, tier 0. The [refutation](_refutation.md) gives the complete stated argument. No independent review, formal verification, claim of priority or resolution of L526 is asserted.

**Dependency roles.** [[theory/g0_cycles/L2968_full_phase_algebra_cofactors/_index|L2968 supplies the actual phase identity, full field norm and dyadic integrality]].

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
