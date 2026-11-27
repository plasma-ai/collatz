---
name: theory/g1_tower/L10555_primitive_polynomial_evaluation_kernel
desc: "Evaluation at an odd half-integer has an exact primitive polynomial kernel."
tags: []
sources: []
id: L10555
statement: "Let O=Z[t], t^20=2, a>=3 odd, beta=a/2, D>=1, and let M_D consist of vectors f in O[X]^3 of degree at most D satisfying fixed homogeneous F-linear evaluation conditions at finitely many nodes x_k in F=Q(t), all different from beta. Then ker(ev_beta on M_D)=(2X-a)M_{D-1}. In power-basis Euclidean coefficient norm, (a-2)||g||<=||(2X-a)g||<=(a+2)||g||. If b_i is any integral basis of this kernel and kappa=(sum_i||b_i||)/2, every v in ev_beta(M_D) admits an integral preimage of norm at most sqrt(mu(v)^2+kappa^2), where mu(v) is its minimum real preimage norm."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T22:35:00Z
updated: 2026-10-28T22:41:11Z
---

# theory/g1_tower/L10555_primitive_polynomial_evaluation_kernel

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10555_primitive_polynomial_evaluation_kernel/_proof|_proof]]: Evaluation at an odd half-integer has an exact primitive polynomial kernel.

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
