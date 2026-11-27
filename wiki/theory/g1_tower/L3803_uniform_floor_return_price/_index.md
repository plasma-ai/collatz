---
name: theory/g1_tower/L3803_uniform_floor_return_price
desc: An effective return-price bound is uniform in the number of positive floor edges and retains its total-clock dependence.
tags: []
sources: []
id: L3803
statement: |
  Let a=log2(3), theta=49/1000 and h>=2. Suppose an r-edge cycle
  m_0=m_r=b consists of positive integers m_i,C_i prime to six and integer
  D_i,K_i>=h satisfying 2^K_i m_(i+1)=3^D_i m_i+C_i and
  C_i^1000<=2^(951K_i). Put N=sum K_i, S=sum D_i and kappa=min K_i.
  Then Lambda=1-3^S/2^N>ln(2)/(720 S^13.3), and
  Lambda<=sum_i 2^(-theta K_i)/m_(i+1).
  Some edge satisfies theta K_i+log2 m_(i+1)
  <log2 r+13.3 log2 S+log2(720/ln(2)). Consequently
   theta kappa<14.3 log2 N-log2 h+c_star,
  where c_star=log2(720/ln(2))-13.3 log2(a)<1.19.
  If the r terminal banks are distinct, also
   theta kappa<13.3 log2 S+log2 H_r+log2(720/ln(2)),
  where H_r=sum_(k=1)^r 1/k. [map: shortcut T normalized path]
status: proved
tier: 0
depends_on: [L328]
created: 2026-10-28T12:50:00Z
updated: 2026-10-28T13:04:48Z
---

# theory/g1_tower/L3803_uniform_floor_return_price

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3803_uniform_floor_return_price/_proof|_proof]]: An effective return-price bound is uniform in the number of positive floor edges and retains its total-clock dependence.

***

The [proof](_proof.md) establishes the stated scope. This is an
author-recorded result, tier 0, with no independent review or formal
verification. It does not settle L527 or L3797.

**Dependency role.** [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 supplies the effective irrationality measure specialized to p=N and q=S]].

The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/_index|word-return and center-selection approach]] explains
how the result constrains the open one-integer argument. Its
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/evidence/_index|portable finite evidence]] checks the identities
and controls without asserting any infinite realization.

## Roadmap

The stated result is closed at author standing. The cofinal selection and
arbitrary-length per-bank minimum-clock obligations remain open.
