---
name: theory/g1_tower/L3650_proportional_gap_normalization
desc: Original-bank normalization and the twenty-mode period-ten source for the proportional-gap tape.
tags: []
sources: []
id: L3650
statement: |
  Let a>2 be odd, eta in {1,-1}, d_i=10+i and
  g_i=ceil(3(11+i)/10). Set q=a/2, S_i=i(i+19)/2,
  G_i=sum_(t<i)g_t and R_i=S_i+G_i. The affine reset sequence
  y_0(M)=2^10 M, y_(i+1)=q^d_i 2^(-g_i)y_i+eta(1-2^(-g_i))
  has compatible dyadic bank
  rho=-eta 2^(-10) sum_(i>=0)(2^g_i-1)2^G_i q^(-S_(i+1)).
  A positive integer realizing every reset must have the same original bank M=rho.
  With nu=q^10/8 and B the shift m -> m-10, its ten-step source
  in y_m=q^(10m+45)2^(-3m-21)y_(m-10)+u_m is annihilated by
  F_0(B)=product_(e=0..9)(1-nu^e B)(1-nu^e B/8).
  The twenty exponential modes in this scalar source presentation are distinct
  and nonzero. No minimality over other presentations is asserted.
status: proved
tier: 0
lean: Collatz.L3650.claim
depends_on: []
created: 2026-10-26T23:01:58Z
updated: 2026-11-06T20:43:05Z
---

# theory/g1_tower/L3650_proportional_gap_normalization

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3650_proportional_gap_normalization/_proof|_proof]]: Derivation of the fixed dyadic bank, period clocks, source operator and tail expansion.

***

**Standing.** Author-recorded proof; no independent examination. The
[proof](_proof.md) retains the multiplier and sign, the correct bank chart,
and the original bank throughout. The declaration named in the `lean:`
field, `Collatz.L3650.claim`, exists in the Lean corpus and passes the
axiom audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, so the
card stays author-recorded (tier 0). This is a normalization lemma, not
the exclusion of the specified tape.

**Context.**
[[theory/g1_tower/L3162_convex_tail_normalization/_index|L3162 develops the same reset chart and compatible bank for multiplier 3 and toll +1 on arbitrary tapes]];
this proof derives the chart, the reset equation and the same-bank
condition M=rho for every odd a>2 and both signs, and consumes no result
of L3162.
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/_index|The proportional-gap sketch uses these coordinates to define its auxiliary polynomials]].
Its evidence checks the clock identities, bank congruences, and sign and
multiplier controls.

## Roadmap

The normalization is closed at author standing. A useful bound on the
ordinary norms of the resulting auxiliary polynomials remains open.
