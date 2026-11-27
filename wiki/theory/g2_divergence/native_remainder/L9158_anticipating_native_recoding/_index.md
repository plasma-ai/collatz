---
name: theory/g2_divergence/native_remainder/L9158_anticipating_native_recoding
title: L9158 One-symbol anticipation pays a smaller binary output
desc: A 17/32 affine recoding with a symbol-dependent intercept is a literal smaller H2 output; an arbitrarily shrinking uniformly bounded family would exclude the binary language.
tags: []
sources: []
id: L9158
statement: |
  Suppose the positive ordinary source z_i=S^(7i)(r) has blocks
  M_0=1101110 and M_1=1110110, with symbols s_i. Then
  W_i=(17z_i-60+20s_i)/32 are integers, 2<=W_0<r, and
  W_i=S^(7i)(W_0). The output words for transitions 00,01,10,11 are
  0111110,0111011,1110110,1110011, respectively. This output diverges
  and has all one-runs at most five, hence cofinal bounded-depth pd times.
  It satisfies S^4(W_i)=(17z_(i+1)-76)/36.
  More generally, suppose there exist universal recodings indexed by j
  with d_j-symbol future state w, M_j=128^d_j,
  W_i=(A_j z_i+B_j(w_i))/M_j, 0<alpha_j=A_j/M_j<1,
  integer W_i on every source cylinder, and legal seven-letter five-one
  output deposits on every state transition. If alpha_j tends to zero,
  no positive ordinary infinite M_0/M_1 source exists.
  Every such finite-state recoding has -7<B_j(w)/M_j<1; for a fixed
  positive source, alpha_j<1/r is a sufficient contradiction price.
  Neither the existence of the shrinking family nor binary extraction
  from arbitrary H2 is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T20:43:00Z
updated: 2026-10-28T21:03:33Z
---

# L9158 One-symbol anticipation pays a smaller binary output

[[theory/g2_divergence/native_remainder/_index|..]]

[[theory/g2_divergence/native_remainder/L9158_anticipating_native_recoding/_proof|_proof]]: A 17/32 affine recoding with a symbol-dependent intercept is a literal smaller H2 output; an arbitrarily shrinking uniformly bounded family would exclude the binary language.

***

The [[theory/g2_divergence/native_remainder/L9158_anticipating_native_recoding/_proof|proof]]
records the stated conditional scope.

**Standing.** Author-recorded, tier 0. No independent examination or formal
verification is claimed. This result does not prove L528 or supply an
infinite chain of native returns.

**Research role.** The
[[research/g2_native_remainder/transported_defects/_index|transported-defect argument]]
explains how this result changes the source-payment problem and what remains
unproved.

**How to verify.** Read the proof and run the
[[research/g2_native_remainder/transported_defects/evidence/_index|exact finite controls]]:

    uv run --no-sync python wiki/research/g2_native_remainder/transported_defects/evidence/main.py

The executable checks the stated finite witnesses and arithmetic identities.
The analytic proof, rather than a finite search, supports the infinite
conditional statements.

## Roadmap

The stated result is closed at author standing. The research argument retains
the original-dependent renewal and future-height obligations.
