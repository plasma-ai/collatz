---
name: theory/g1_tower/L8883_h1_source_ratio_exclusion
title: "H1 excludes bounded complete-source ratios"
desc: "An explicit complete-source ratio corollary of the ordinary linear-envelope exclusion, with the original integer bank reconstructed and shallow runs retained."
tags: []
sources: []
id: L8883
statement: |
  For a complete formal word product_j 1^{d_j}0^{g_j}, d_j,g_j>=1,
  put S_j=sum_(i<j)d_i, G_j=sum_(i<j)g_i, C_j=2^{G_j}(2/3)^{S_j},
  F_j=1+sum_(i=1)^j C_i(1-2^{-g_(i-1)}), and
  R_j=(1+sum_(i=1)^j C_i)/((j+1)C_j).
  If the complete tape has H1 with attained discounted future maxima
  and R_j is bounded, its dyadic source
  1+sum_(j>=1)2^{G_(j-1)}(2^{g_(j-1)}-1)(2/3)^{S_j}
  is not a negative ordinary integer. Equivalently, every positive
  integer H1 realization must have limsup R_j=infinity.
status: proved
tier: 0
depends_on: [L3500]
created: 2026-10-28T02:39:35Z
updated: 2026-10-28T02:52:42Z
---

# H1 excludes bounded complete-source ratios

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L8883_h1_source_ratio_exclusion/_proof|_proof]]: An explicit complete-source ratio corollary of the ordinary linear-envelope exclusion, with the original integer bank reconstructed and shallow runs retained.

***

**Dependency role.**
[[theory/g1_tower/L3500_h1_linear_anchor_envelope/_index|L3500 supplies the
existing linear run-start envelope exclusion]], including its balanced-source
consequence. This claim records the more general source-ratio corollary
and the explicit negative-bank reconstruction; it does not claim a new
linear-height theorem.

The shortcut map is $T(n)=(3n+1)/2$ for odd $n$ and $T(n)=n/2$
for even $n$. Here $d_j,g_j\ge1$ include every odd and even run. The initial finite even
prefix can be removed by an exact integer iterate. Present domination means
that $3v_2(x+1)$ attains the maximum of
$3v_2(T^k(x)+1)-2k$ over $k\ge0$. On a formal tape the depth $d(t)$ is the number of consecutive ones
starting at $t$, or zero at a zero. Its pd condition is
$3d(t)\ge3d(u)-2(u-t)$ for every $u\ge t$. H1 means that every depth
bound is eventually exceeded at all pd times. Future discounted maxima
are assumed attained.

The conclusion is a necessary condition on one ordinary integer orbit,
not a count of independently chosen finite realizers. In particular it
excludes $C_j$ bounded above and below by positive constants. It leaves
sources with unbounded $R_j$ unresolved.

**Standing.** Author-recorded proof, tier 0. No independent review or
Lean proof is claimed. The [proof](_proof.md) contains the full argument.

The [[research/spine_potential/g1_tower_kill_l527/branching_specialization/_index|branching specialization sketch]] explains the
role of this statement and the gaps separating it from L527. The
[[research/spine_potential/g1_tower_kill_l527/branching_specialization/evidence/_index|portable evidence]] replays finite tests;
it does not prove an infinite assertion.

## How to verify

Read the argument and its stated scope. From the repository root run

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/branching_specialization/evidence/main.py
```

## Roadmap

The stated proposition has no remaining proof gap at its recorded
standing. Its limitations and the remaining whole-target obligations are
explicit in the linked research sketch.
