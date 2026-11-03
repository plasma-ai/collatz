---
name: theory/g0_cycles/L889_central_balanced_carry_envelope
desc: |
  Every rotation-invariant fixed-weight family meets the central balanced
  fiber, with a factor-A counting loss, including repeated words. For
  closing carries this gives a central-fiber consumer and explicit coarse
  norm and entropy bounds. It supplies no signed zero-residue estimate.
tags: []
sources: []
id: L889
statement: |
  Let A=2a>=2, 1<=K<=A, j=floor(K/2), N=binom(A,K),
  Nu=binom(a,j), Nv=binom(a,K-j), p=Nu*Nv/N. Every binary length-A,
  weight-K rotation orbit meets the fiber whose first a bits have weight j.
  Consequently any rotation-invariant family C of binary length-A,
  weight-K words satisfies
  |C intersect fiber|<=|C|<=A*|C intersect fiber|, and p>=1/(a+1).
  For S(w)=sum_(i:b_i=1) 2^i*3^(sum_(h>i)b_h), D=2^A-3^K>0,
  H=#(D divides S(w)), Hc the central-fiber count, Q=D*H/N and
  Qc=D*Hc/(Nu*Nv), this gives p*Qc<=Q<=A*p*Qc, including repetitions.
  In the strip 4/7<K/A<log_3(2), A>=32, put alpha=3^(K-j),
  t=floor(A/4), W=2^t, M=ceil(11A/8). For independent uniform half-words
  u,v of weights j,K-j let X=floor(alpha*S(u)/W), Y=2^(a-t)*S(v),
  Z=floor(S(uv)/W). Then Z=X+Y, their sums are below 2^(M-t), and,
  for every 1<q<infinity with q'=q/(q-1),
  ||law(Z)||_q <= (W/(Nu*Nv))^(1/q')
  <= (a+1)^(1/q')*2^(-A/(5q'))*min(||law(X)||_q,||law(Y)||_q).
  At the different window W0=2^a, put X0=floor(alpha*S(u)/W0),
  Y0=S(v), m=B*ceil(ceil(7A/8)/B) for any integer B>=1. If
  A>=max(128,8B), both laws have Renyi entropy
  log_2(||law(.)||_q^(-q'))>=m/4. Normalize the original dilated carry
  factors by 2^(a+m) and discretize at scale 2^(-m); this gives
  X0/2^m and Y0/2^m. These and their sum lie in [0,1) on that grid.
  No source inverse theorem or signed closing estimate is asserted.
status: proved
tier: 0
lean: Collatz.L889.claim
depends_on: []
created: 2026-10-20T23:19:32Z
updated: 2026-10-20T23:19:32Z
---

# theory/g0_cycles/L889_central_balanced_carry_envelope

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L889_central_balanced_carry_envelope/_proof|_proof]]: Proof of the central rotation cover, its total-count normalization,
the explicit quarter-length coarse envelope and the half-length
entropy bound, with all dilations and no-wrap intervals specified.

***

**Standing.** Author-recorded proof by Plasma AI, tier 0. The count
reduction, coarse envelope and entropy bounds are proved in
[the proof](_proof.md). The declaration named in the
`lean:` field, `Collatz.L889.claim`, exists in the Lean corpus and passes the
axiom audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). No `Fidelity.lean` pins and no independent whole-statement
fidelity audit are retained, and no independent review is retained, so the
card stays author-recorded (tier 0).
The norms use counting measure, with no grid-volume factor.

**Role.** The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/_index|conditional
flattening sketch]] uses the rotation reduction to replace a false demand
for exponential smoothing in every nonsingleton fiber. The factors stay
independent before closure. Selecting a rotation is a counting argument,
not a change to their probability law after closure.

The central quantity has the exact signed interface

\[
 Q_c=\sum_{h=0}^{D-1}
  \widehat\mu_{a,j}(\alpha h/D)
  \widehat\mu_{a,K-j}(2^ah/D).
\]

A bound `Qc<=C(A+K)^d 2^(eta A)` gives the same bound for `Q` with
`d` replaced by `d+1`. Thus it has the precise normalization consumed by
the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/repetition_consumer|total-count
repetition implication]]. The present norm bounds do not prove that signed
bound. They cannot be applied after conditioning on the closing event.

**Evidence.** The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/evidence/_index|finite
exact driver]] checks rotations, repeated words, coarse bins, and the
integer inequalities behind the constants. The all-length conclusions
rest on the proof, not on finite enumeration.

## Roadmap

The stated proposition is proved at author standing. The research sketch
still owes a bound on the actual signed central-fiber functional; neither
positive coarse entropy nor the displayed norm gain supplies it.
