---
name: theory/g1_tower/L3181_weighted_carry_ceiling
desc: A weighted coefficient norm bounds carry certificates on one positive integer orbit with distinct states; a finite valuation bit gives a nonzero integer lower bound.
tags: []
sources: []
id: L3181
statement: |
  For a positive shortcut-3x+1 orbit put y_t=x_t+1 and Y=y_0. Let
  E_j count the even steps before the (j+1)st odd step, t_j=j+E_j,
  E_(-1)=0, c_j=2^E_j-2^E_(j-1), and f(q)=sum c_j q^j. For
  P=sum_(i=0)^n p_i q^i in Z[q], put B=[Pf]_(<=n), theta=2/3,
  Lambda=3^n(YP(theta)+B(theta)), and
  D=sum_(i=0)^n |p_i|2^i3^(n-i). If the states y_t for t<=t_n
  are distinct, then |Lambda|<=D Y(t_n+1) and
  2^(t_n+1)<=3^n Y(t_n+1). In particular a finite exact valuation
  v_2(Lambda)=nu gives Y(t_n+1)>=2^nu/D. For fixed Y, cofinally
  many nonzero certificates with nu-log_2 D-log_2(n+1) tending
  to infinity are impossible. [map: positive shortcut 3x+1]
status: proved
tier: 0
lean: Collatz.L3181.claim
depends_on: []
created: 2026-10-26T12:16:26Z
updated: 2026-11-24T18:27:42Z
---

# theory/g1_tower/L3181_weighted_carry_ceiling

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3181_weighted_carry_ceiling/_proof|_proof]]: Positive carries dominate earlier normalized orbit values, and distinct positive integer states bound the accumulated even-step product.

***

**Standing.** Author-recorded proof, tier 0. The
[proof](_proof.md) derives the norm from positive orbit values and keeps
the original integer fixed. It does not assert existence of certificates
with the required margin. The declaration named in the `lean:` field,
`Collatz.L3181.claim`, exists in the Lean corpus and passes the axiom
audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). No `Fidelity.lean` pins and no independent
whole-statement fidelity audit are retained, so the tier stays as
recorded (tier 0).

The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/_index|primitive-image sketch]]
uses this ceiling as an alternative to bounding both affine coefficients.
Its all-H1 short-vector supplier remains open. A finite residue can
certify a nonzero valuation; it cannot substitute for the integer orbit.

## How to verify

Read the orbit-value and telescoping-product arguments in the proof.
They require no computation. The linked research evidence checks finite
word certificates, not the universal supplier.

## Roadmap

The stated conditional bound has no open proof step. Obtaining its
cofinal margin on every hypothetical integer H1 orbit is a separate gap.
