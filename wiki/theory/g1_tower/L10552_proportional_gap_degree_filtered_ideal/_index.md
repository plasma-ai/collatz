---
name: theory/g1_tower/L10552_proportional_gap_degree_filtered_ideal
desc: "The residual ideal can force a degree increase in the specified polynomial basis."
tags: []
sources: []
id: L10552
statement: "Let F=Q(t), O=Z[t], t^20=2. For a polynomial row basis E_i over F with independent leading rows, residuals delta_i under a homogeneous evaluation condition at x, and d=min_{delta_i nonzero}deg(E_i), put I=sum O delta_i and I_low=sum_{deg(E_i)=d}O delta_i. Any O[X]-combination of degree at most d has residual gamma in I_low, hence for nonzero gamma, [I:gamma O]>=[I:I_low]. For the exact degree-aware ten-node mixed graph at h=6, a=3 and5, with pivot rule in the proof, five stages k=-2,0,1,3,4 have [I:I_low]>2^127 even after removing the 2a part. This concerns combinations in that basis, not all integral polynomial vectors in its F[X]-span."
status: proved
tier: 0
depends_on:
- L10549
created: 2026-10-28T22:35:00Z
updated: 2026-10-28T22:41:11Z
---

# theory/g1_tower/L10552_proportional_gap_degree_filtered_ideal

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10552_proportional_gap_degree_filtered_ideal/_proof|_proof]]: The residual ideal can force a degree increase in the specified polynomial basis.

***

**Standing.** Author-recorded proof, tier0. No independent verification,
whole-tape proof or strictly weaker keystone ruling is claimed.

The [proof](_proof.md) states the exact scope and qualifications.

## Dependency roles

[[theory/g1_tower/L10549_proportional_gap_mixed_source_interpolation/_index|L10549 supplies the compressed mixed graph including its A correction]].

## How to verify

Read the proof and its named premises. The exact finite checks run from the
repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/main.py --joint-completion-only
```

[[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|The evidence page states the checked domains, arithmetic, runtime and limits]].
Finite cases do not establish an asymptotic estimate.

## Roadmap

The stated auxiliary result is closed at author standing.
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/joint_completion|The research argument states its role and the remaining cofinal gap]].
The fixed tape and L527 remain open.
