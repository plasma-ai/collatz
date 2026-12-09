---
name: theory/g1_tower/L3516_controlled_correction_lift
title: Controlled literal lifts from correction images
desc: Bounded rational-base digits and a fixed finite Bezout source price every correction image; small modular images suffice for the prescribed sign guard.
tags: []
sources: []
id: L3516
statement: |
  Use L3515's notation, assume f has nonnegative coefficients, and
  let b>=1. Choose integers beta_d with sum_(d=1..L-J) beta_d f_d=h.
  Write F_d=sum_(i<=d) f_i q^i and
  H_k(L)=sum_(i<=L) [f^k]_i q^i. Define
  C=(2/h) sum_d |beta_d| q^(-d)(b+F_d), c_p=(p+3)/2.
  For any image R=sum_(k=0..D) w_k z^k in L3515's module, put
  B=(1/(1-q)) sum_(k=1..D) (|w_k|/p^L+c_p q^J)
       (b^k+H_k(L)). There is a literal lift with
  E_b=sum_(k,j) |(A_k)_j| q^j
       (b^k+sum_(i<=L-j)[f^k]_i q^i)
      <=(1+C)B+C|w_0|/p^L.
  Its full literal norm W_(L,b)(P)=sum_(i,k) |P_ik|2^i p^(L-i)b^k
  is at most p^L E_b. Adding z-[f]_(<=L)
  gives prescribed coefficient one and full norm at most
  p^L(b+F_L+E_b); E_b<1+F_L gives nonvanishing at every -Z
  with 1<=Z<=b.
  Consequently, for a fixed such infinite f with critical growth
  log2 max_(i<=L) max(1,f_i q^i)=o(L), fixed D and b, and
  J=theta L+O(1), 0<theta<1, correction images with
  max_k |w_k|<=p^L q^J 2^o(L) have lifts with E_b=o(1).
  If their sums with the base image have evaluated order nu and
  liminf nu/L>log2 p, these are good sign-guarded integer
  certificates. The existence of such images for H1 is not asserted.
status: proved
tier: 0
depends_on: [L3515]
created: 2026-10-27T14:37:41Z
updated: 2026-12-09T08:08:24Z
---

# Controlled literal lifts from correction images

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3516_controlled_correction_lift/_proof|_proof]]: Exact rational-base digit choices control each coefficient fiber, and the constant specialization kernel supplies the remaining correction at a stated cost.

***

The [proof](_proof.md) is author-recorded at tier 0. It charges the
entire literal numerator, rather than replacing it by a free evaluated
polynomial. The [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/modular_contact/image_lifts|research page]] states the remaining inhomogeneous image problem and the first tests.
The [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/modular_contact/evidence/_index|portable evidence]] reconstructs all retained lifts without a lattice solver.

In the asymptotic assertion, the finite coefficient gcd stabilizes and
one finite Bezout relation is fixed. Constants may depend on the word,
the trial bank bound and the degree. This is not a uniform rate over all
H1 words. All source arithmetic allows both offset signs and multiplier
five; the displayed sign guard concerns a negative signed bank.

## Roadmap

The stated word-dependent correction-lift pricing and sign-guard criteria are closed at author standing (tier 0; no independent review or Lean formalization). Solving the inhomogeneous image problem and obtaining uniform rates across H1 words in [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/modular_contact/image_lifts|the image-lifts sketch]] remain open.
