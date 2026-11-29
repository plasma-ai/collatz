---
name: theory/g0_cycles/L2976_closed_product_depth_mass_height
desc: "Product closure and ordered depth mass give minimum and phase height bounds without substituting the exact rational minimum."
tags: []
sources: []
id: L2976
statement: >-
  Let a positive closed shortcut source have odd multiplier mu>=3, positive forcing c, A shortcut rows, K odd rows and minimum m, with D=2^A-mu^K>0. Then m<c K 2^A/(mu D). For mu=3,c=1, suppose gcd(A,K)=1 and the minimum-rooted odd prefix sums are B_t=floor(At/K)-n_(At mod K), n_r>=0. Put M=sum_(r=0)^(K-1) 2^(-n_r). Then 3^K M/(6D)<m<2^A M/(3D)<=K 2^A/(3D). If k_i counts odd rows before shortcut phase i, x_i<(2^A/3^K)(3^k_i/2^i)(2^A M/(3D)). Literal clearing (x,c)->(q x,q c) scales these bounds by q.
status: proved
tier: 0
lean: Collatz.L2976.claim
depends_on: []
created: 2026-10-28T15:00:00Z
updated: 2026-11-27T17:30:59Z
---

# theory/g0_cycles/L2976_closed_product_depth_mass_height

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2976_closed_product_depth_mass_height/_proof|_proof]]: Product closure and ordered depth mass give minimum and phase height bounds without substituting the exact rational minimum.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) gives the complete stated argument. The declaration named in the `lean:` field, `Collatz.L2976.claim`, exists in the Lean corpus and passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no native_decide). No `Fidelity.lean` pins and no independent whole-statement fidelity audit of that declaration are retained, so the tier stays as recorded. No independent review, claim of priority or resolution of L526 is asserted.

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
