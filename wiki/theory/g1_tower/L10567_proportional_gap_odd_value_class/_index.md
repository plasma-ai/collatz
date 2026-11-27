---
name: theory/g1_tower/L10567_proportional_gap_odd_value_class
desc: An explicit nonempty parity class has an exact nonzero original-bank value on two cofinal order progressions.
tags: []
sources: []
id: L10567
statement: For a in {3,5}, eta in {1,-1}, and the safe source lattice of L3693 with m=floor(18h/5), D=floor(h/6), let Lambda(v)=c1 rho-c0. On h=12+300j, j>=0, the outer-window character ell(v)=v0+v1+v4+v7 modulo 2 satisfies Lambda(v)=2^w ell(v) modulo 2^(w+1), with w=2563+108752j+1117610j^2. On h=18+300j use ell(v)=v0+v1+v2+v5+v8 and w=5112+152380j+1117610j^2. Each ell is nonzero on the integral descent lattice, so its odd class is a nonempty coset and every member has exact valuation w. If at unbounded such orders that class has representatives with w-log2(|c1|+|c0|) tending to infinity, the compatible bank rho is irrational. No useful-height existence assertion is made.
status: proved
tier: 0
depends_on:
- L3693
created: '2026-10-29T00:00:00Z'
updated: 2026-10-29T11:25:45Z
---

# theory/g1_tower/L10567_proportional_gap_odd_value_class

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10567_proportional_gap_odd_value_class/_proof|_proof]]: An explicit nonempty parity class has an exact nonzero original-bank value on two cofinal order progressions.

***

**Standing.** Author-recorded auxiliary result, tier 0. No independent verification,
strict-keystone ruling, fixed-tape exclusion or whole-pillar conclusion is asserted.

[[theory/g1_tower/L10567_proportional_gap_odd_value_class/_proof|The proof]] gives the precise construction and limitations.

**Dependency roles.** [[theory/g1_tower/L3693_proportional_gap_asymmetric_windows/_index|L3693 supplies the safe integral sources, descent projection and original weights]].

## How to verify

Read the proof and its named premises. From the repository root, run:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/main.py --odd-descent-only
```

[[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|The evidence contract]] states the finite domain,
exact arithmetic, retained witnesses and limitations. The uniform arguments
remain author-recorded proofs; finite replay does not promote their standing.

## Roadmap

The stated auxiliary result is complete. The useful cofinal coefficient bound
for the prescribed odd class remains open in
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/odd_descent|the affine polynomial sketch]].
