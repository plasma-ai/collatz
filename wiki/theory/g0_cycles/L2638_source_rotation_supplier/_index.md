---
name: theory/g0_cycles/L2638_source_rotation_supplier
desc: "A two-level profile between a source and its own rotation supplies an integral smaller-maximum target when its residual order is proper, including full prime powers."
tags: []
sources: []
id: L2638
statement: |
  Let e be the primitive exponent word of length K of one positive
  literal integer mx+b cycle, where m>=3 is odd and b is odd.
  Put D=2^sum(e)-m^K and
  E=abs(D)/gcd(abs(D),abs(b)). Let f be a nonidentical rotation of e,
  with normalized profile f_i=e_i+r_i-r_(i+1), min(r)=0, whose values
  are exactly {0,H}, H>=2. Write w_i=2^(sum_(j<i)e_j) m^(K-1-i),
  W=sum_(r_i=H) w_i and Q=E/gcd(E,W). Then E divides (2^H-1)W.
  For each integer h with 0<h<H the positive exponent word v=(1-h/H)e+(h/H)f
  has a literal positive integer target iff Q divides 2^h-1. Every
  such target has maximum strictly below the source maximum and lower
  original primitive-period/maximum rank. In particular
  gcd(E,2^H-1) dividing 2^h-1 is sufficient from source integrality
  alone. An integral interior target exists iff ord_Q(2)<H, with
  ord_1(2)=1. A least nontrivial ordinary 3x+1 source therefore cannot
  have such a two-level rotation profile with H=2.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T11:24:14Z
---

# theory/g0_cycles/L2638_source_rotation_supplier

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2638_source_rotation_supplier/_proof|_proof]]: A two-level profile between a source and its own rotation supplies an integral smaller-maximum target when its residual order is proper, including full prime powers. Proof and scope.

***

A two-level profile between a source and its own rotation supplies an integral smaller-maximum target when its residual order is proper, including full prime powers.

**Standing.** Author-recorded proof, tier 0. No independent examination or
Lean warrant is claimed. The general ordinary-source descent remains open.



**Verification.** Read [_proof.md](_proof.md). The
[[research/g0_cycles/trace_integrality/source_descent/evidence/_index|shared exact evidence]] states its finite
domains, controls and limitations. From the repository root, run
`uv run --no-sync python -O wiki/research/g0_cycles/trace_integrality/source_descent/evidence/main.py`.
The written argument carries the uniform statement; finite counts do not.

## Roadmap

The stated proposition is complete at author standing. The
[[research/g0_cycles/trace_integrality/source_descent/_index|source-conditioned construction sketch]] records the
remaining existence problem and the tested failures of broader implications.
