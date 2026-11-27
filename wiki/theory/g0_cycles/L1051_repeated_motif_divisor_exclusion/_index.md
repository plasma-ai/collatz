---
name: theory/g0_cycles/L1051_repeated_motif_divisor_exclusion
desc: "A nonunit carry identity excludes a repeated-motif family with unbounded block count."
tags: []
sources: []
id: L1051
statement: "For integers h,p>=1 and q>=0, let V=(1^(h-1),3) and w=V^p 1^q, where powers denote word repetition. With rho and Delta the 3x+1 cycle numerator and conductor, Delta>0 implies Delta does not divide rho. For q>=1 the identity (2^(h+2)-3^h)rho-(3^h-2^h)Delta =3*2^h*2^((h+2)p)*(3^q-2^q) reduces a putative integer cycle to K=hp+q<340 using the qualified L328 measure; the finite remainder is exact."
status: proved
tier: 0
depends_on: ["L328"]
created: 2026-10-24T10:53:50Z
updated: 2026-11-26T21:53:56Z
---

# theory/g0_cycles/L1051_repeated_motif_divisor_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1051_repeated_motif_divisor_exclusion/_proof|_proof]]: Argument and exact scope for L1051.

[[theory/g0_cycles/L1051_repeated_motif_divisor_exclusion/evidence/_index|evidence/]]: Exact executable author evidence for L1051.

***

A pivot need not be a unit for the forward implication
$\Delta\mid\rho\Rightarrow\Delta\mid M\rho$.
This identity uses that fact to exclude a family with unbounded number
$m=p$ of blocks. It supplies no exclusion for arbitrary interleaving.

**Standing and dependency.** Author-recorded, tier 0. [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328's effective two-logarithm measure]] supplies
the effective lower bound used in the finite reduction. The telescope and
finite arithmetic are derived here; no priority over repeated-block
identities is asserted.

**Controls.** The three-block words $(3,3,3,1,1)$ and $(1,3)^3 1^2$
give nonzero residual 5, with the latter having every block length at least
two. Conversely $(3,1,1)$ has $\Delta=5$, $\rho=49$, so
$\Delta\mid5\rho$ does not imply $\Delta\mid\rho$.
The sign controls violate positive conductor, and the multiplier-5 controls
violate the fixed multiplier-3 premise.

Read [_proof.md](_proof.md) and run [the exact remainder](evidence/_index.md).

## Roadmap

This family is excluded at author standing. [[research/g0_cycles/uniform_gcd_cycle_exclusion/_index|the uniform cycle-exclusion sketch]] retains the open
residual-sum estimate for unrestricted word order.
