---
name: theory/g1_tower/L3591_diffuse_birth_capacity
desc: Fixed vanishing rank weights retain sublinear mass from diffuse independent births, even with lossless transport.
tags: []
sources: []
id: L3591
statement: |
  Let d_i>0, F_j=sum_(i<=j)d_i and d_(r,j) be the decreasing rearrangement
  of the first j lengths. Let 1=w_1>=w_2>=... tend to zero. If
  max_(i<=j)d_i/F_j tends to zero, then B_j=sum_(r<=j)w_r d_(r,j)
  satisfies B_j/F_j tending to zero. Hence for every p>0 and a_j>=F_j,
  B_j-p a_j tends to minus infinity. The formal shortcut-T parity tape
  1^(16+i)0, i>=0, has tending pd depths and satisfies this diffusion
  condition. For this tape and w_r=2^(1-r), B_j=2j+28-28/2^j and
  max_(j>=0)(B_j-F_j/100)=991/5-7/2^183, attained at j=185.
  No infinite positive-integer realization or bound on the actual signed
  reset supplier is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T03:17:04Z
updated: 2026-10-27T03:30:17Z
---

# theory/g1_tower/L3591_diffuse_birth_capacity

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3591_diffuse_birth_capacity/_proof|_proof]]: A fixed-rank tail estimate proves sublinear storage and an exact formal H1 ramp tests the failure at positive phase price.

***

**Standing.** Author-recorded proof, tier 0. The stated finite-dimensional or explicitly constructed conclusion is proved here; no independent review or solution of L527 is claimed.

The complete proof is in [_proof.md](_proof.md). [[research/spine_potential/g1_tower_kill_l527/price_transport/ranked_birth_capacity/_index|The birth-capacity argument places the obstruction at the common-source signed-loss gap]]. The conclusion uses vanishing weights, not summability, and it does not apply to a resource that adds source information or changes its weight sequence with the phase.

**How to verify.** Run `uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/price_transport/ranked_birth_capacity/evidence/main.py`. It checks three weight families, the exact geometric maximum and every position in one hundred formal runs. The formal tape is not substituted for one positive integer orbit.

## Roadmap

The stated lossless-birth obstruction is complete. A live repair must add compatible source capacity or a paid interaction between records; its finiteness and accumulated signed loss remain to be proved.
