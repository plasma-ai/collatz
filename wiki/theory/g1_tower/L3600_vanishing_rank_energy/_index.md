---
name: theory/g1_tower/L3600_vanishing_rank_energy
desc: Finite multiplication envelopes for vanishing rank weights, with an exact paid reset inequality and an explicit rank-shift loss.
tags: []
sources: []
id: L3600
statement: |
  Assume Evertse (1984), Theorem 2, through L3580. Let
  1=w_1>=w_2>=...>=0 with w_r tending to zero, let s>=0 be an integer,
  and let kappa>0. If ell_r(z) are the lengths of the binary one-runs
  of z>=0 in decreasing order, padded with zeros, put
  E_(w,s)(z)=sum_r w_r(ell_r(z)-s)_+ and
  Psi_(w,s,kappa)(M)=sup_(a>=0)(E_(w,s)(3^a M-1)-kappa*a).
  For each positive odd integer M this supremum is finite and attained.
  Write w^+_r=w_(r+1) and
  W(M)=Psi_(w,s,kappa)(M)-Psi_(w^+,s,kappa+2)(M), which is finite and
  nonnegative. If positive odd integers B,m',A and integers k>=1,
  o,d>=0 satisfy 2^k m'=3^o B+A, then
  Psi_(w,s,kappa)(3^d m')-Psi_(w,s,kappa)(B)
  <=W(m')-(k-s)_++log2(A)+kappa*(o+d)+2.
  The same definition for w^+ is used without renormalizing its first
  weight. No effective low-price exponent cutoff or amortization of W
  is asserted.
status: proved
tier: 0
depends_on: [L3580]
created: 2026-10-26T19:37:28Z
updated: 2026-10-26T19:37:28Z
---

# theory/g1_tower/L3600_vanishing_rank_energy

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3600_vanishing_rank_energy/_proof|_proof]]: Fixed-rank tail domination proves finiteness, and weighted run insertion gives the paid reset law.

[[theory/g1_tower/L3600_vanishing_rank_energy/evidence/_index|evidence/]]: Exact finite checks of weighted subtraction and rank insertion; no numerical certification of infinite exponent tails.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) constructs a
finite resource without assuming a positive density of zero digits in powers
of three. Its rank-shift loss remains an arithmetic obligation in an orbit
argument. It does not prove L527.

**Dependency role.**
[[theory/g1_tower/L3580_priced_resonance_resource/_index|L3580 supplies the
fixed-bank bound on every individual binary run]], using the published Evertse
inequality at fixed dimension. No constant uniform in dimension is consumed.

**How to verify.** Read the complete proof and run the
[[theory/g1_tower/L3600_vanishing_rank_energy/evidence/_index|finite tests of
the subtraction and rank-insertion inequalities]]. Those tests do not certify
the infinite exponent tail; the proof supplies that part.

## Roadmap

The stated construction and conditional reset inequality are proved at author
standing. The
[[research/spine_potential/g1_tower_kill_l527/gap_energy/_index|whole-target
energy argument]] still needs subcritical accumulation of the displayed loss
along one fixed positive integer H1 orbit.
