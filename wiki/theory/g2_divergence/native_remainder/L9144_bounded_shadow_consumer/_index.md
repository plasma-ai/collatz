---
name: theory/g2_divergence/native_remainder/L9144_bounded_shadow_consumer
title: L9144 Bounded rational shadows control one ordinary remainder
desc: Bounded shadow denominators force divergence; bounded joint height also bounds every future one-run and supplies cofinal pd times.
tags: []
sources: []
id: L9144
statement: |
  Let r>=2 be an ordinary shifted source whose entire S-orbit has binary
  blocks M_0=1101110 and M_1=1110110, where S(z)=3z/2 on even z and
  (z+1)/2 on odd z. Write s_i for its symbols, c_i=172-36s_i, and
  F_w(z)=(243^L*z+C_w)/128^L for any L-block word, with C_empty=0.
  Fix R=(13r-c_0)/128 and T_N=7(N-1). For each N>=2 select 1<=L_N<=N,
  put j=N-L_N, w=(s_j,...,s_(N-1)), a_N=(128^j*(-C_w/(243^L_N-128^L_N))
  -C_(s_0,...,s_(j-1)))/243^j, A_N=(13a_N-c_0)/128, and
  w_N=S^(T_N)(A_N), using reduced-numerator parity on odd-denominator
  rationals. If den(w_N)<=C for all N, for a finite C>=1, then the
  literal ordinary orbit S^t(R) tends to infinity. If also ht(w_N)<=C
  for every N, where ht(P/Q)=max(|P|,Q) in lowest terms with Q>0, then
  v2(S^t(R))<=W(C) for every t>=0, where
  W(C)=14+ceil(max((7/2)(ceil(log_3(2C))+log_3 C),log_(3/2)(2C^2))).
  Consequently its complete envelope D(t)=sup_(u>=0)(3v2(S^(t+u)(R))-2u)
  is at most 3W(C), and it has cofinal pd times D(t)=3v2(S^t(R)).
  The original R-1 is positive and smaller than r-1.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T10:30:00Z
updated: 2026-10-28T10:43:46Z
---

# L9144 Bounded rational shadows control one ordinary remainder

[[theory/g2_divergence/native_remainder/_index|..]]

[[theory/g2_divergence/native_remainder/L9144_bounded_shadow_consumer/_proof|_proof]]: Native congruence guards, an exact close-shadow bound, rational separation at shadow changes, and two complementary bounds for every one-run.

***

This is a conditional theorem about one fixed positive ordinary output.
Its [[theory/g2_divergence/native_remainder/L9144_bounded_shadow_consumer/_proof|proof]]
uses rational certificates only to estimate that output's actual parities.
It never substitutes a shadow orbit for the smaller integer's orbit.

**Standing.** Author-recorded, tier 0; no independent review or formal
verification. The
[[theory/g2_divergence/native_remainder/L9143_joint_shadow_height/_index|original-height supplier SH]]
is open. If SH holds for all finite prefixes of one fixed infinite
ordinary source, their least representatives are at most $r$, so this
theorem applies with $C=r$. There is no limit of changing CRT originals.

The [[research/g2_native_remainder/height_suppliers/evidence/_index|finite evidence]]
checks the exceptional denominator residues, close-shadow and change
inequalities, and both one-run estimates. It tests implications of the
proof, not its infinite height hypothesis. The arithmetic controls are
treated in the proof: negative forcing blocks the $3x-1$ growth inference,
and the proposed positive remainder is absent for the five multiplier.

## Roadmap

The conditional implication has an author proof. Prove the fixed-original
height supplier or find a counterexample; separately construct an appropriate
shadow family for arbitrary H2. Neither obligation is discharged here.
