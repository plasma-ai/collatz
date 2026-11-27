---
name: theory/g1_tower/L10556_normalized_geometric_grid_inverse
desc: "A normalized geometric-grid polynomial gives a uniformly priced real right inverse."
tags: []
sources: []
id: L10556
statement: "Let F=Q(t), t^20=2, a>=3 odd, q=t^26/a and beta=a/2. For every r>=1 define P_r(X)=product_{k=1-r}^r(X-q^(-k)) and H_r=P_r/P_r(beta). The denominator is nonzero, H_r(beta)=1, and all grid values vanish. There is C_a independent of r such that the power-basis polynomial coefficient one-norm of H_r is at most C_a beta^{-(r-1)}. Therefore f=H_r v is a degree-2r field-coefficient right inverse for any homogeneous graph evaluation module on these nodes, with coefficient norm at most Cprime_a beta^{-(r-1)}||v||, where ||v|| is the power-basis Euclidean norm. No integral membership or denominator removal is asserted."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T22:35:00Z
updated: 2026-10-28T22:41:11Z
---

# theory/g1_tower/L10556_normalized_geometric_grid_inverse

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10556_normalized_geometric_grid_inverse/_proof|_proof]]: A normalized geometric-grid polynomial gives a uniformly priced real right inverse.

***

**Standing.** Author-recorded proof, tier0. No independent verification,
whole-tape proof or strictly weaker keystone ruling is claimed.

The [proof](_proof.md) states the exact scope and qualifications.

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
