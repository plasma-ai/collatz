---
name: theory/g1_tower/L3294_phase_kink_pade
desc: |
  A strict phase kink gives normal monic Pade approximants and an exact
  all-tail nonvanishing radius for every fixed ramp phase length.
tags: []
sources: []
id: L3294
statement: |
  Let h,n>=1 and K>=n be integers with h dividing K. Let c>=3 be odd,
  q=c/2, phi(hb+s)=hb(b+1)/2+s(b+1) for 0<=s<h,
  H(w)=sum_(j>=0)q^(-phi(j))w^j and R(w)=sum_(s<h)(w/q)^s.
  The matrix B=(q^(-phi(K+j-i)))_(0<=j,i<n) has nonzero determinant
  of 2-adic order n phi(K). There is a unique monic polynomial Q_K
  of degree n such that P_K=[Q_K H]_(<K) and F_K=Q_K H-P_K have
  ord_0 F_K>=K+n. In fact ord_0 F_K=K+n,
  v2([w^(K+n)]F_K)=phi(K), and
  v2([w^(K+n+t)]F_K)>=phi(K)+(K/h+1)t for all t>=1.
  Thus every nonzero w in Q_2 with v2(w)>-(K/h+1) satisfies
  v2(F_K(w))=phi(K)+(K+n)v2(w). Moreover
  Q_(K+h)(w)=q^n Q_K(w/q) and
  F_(K+h)(w)=q^n(w/q)^h F_K(w/q).
status: proved
tier: 0
depends_on: []
created: 2026-10-27T02:30:00Z
updated: 2026-10-27T02:41:47Z
---

# theory/g1_tower/L3294_phase_kink_pade

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3294_phase_kink_pade/_proof|_proof]]: A supporting line at the strict phase kink isolates the determinant
diagonal; an augmented minor bounds every later remainder coefficient.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is an
exact convex-assignment and Schur-complement argument. It proves
normality and nonvanishing, with no ordinary coefficient-height estimate.
No independent examination is recorded.

The [shared finite evidence](../../../research/spine_potential/g1_tower_kill_l527/normalized_tail/pade_images/evidence/_index.md)
reconstructs 48 parameter cases, the later coefficient bounds,
covariance, the original-bank pullback, and sign and multiplier controls.
The universal conclusion rests on the proof, not on the sampled orders.

**Controls and integrality.** The statement holds also for c=5. Changing
the sign of a bank does not affect it. A constant-depth cyclic series
has different coefficients and need not have the strict phase kink.
No ordinary integer seed is assumed or excluded here.

## Roadmap

[[theory/g1_tower/L3295_adjacent_pade_image/_index|L3295]] uses the
same determinant minor to prove the rank of the partial-Pade image.
The [[research/spine_potential/g1_tower_kill_l527/normalized_tail/pade_images/_index|adjacent-image argument]]
retains the failed monic height tests and the separate cofinal height gap.
