---
name: theory/g0_cycles/L2637_bounded_height_descent
desc: "Bounded exponent-height profiles give an exact full-modulus integer test and strict maximum descent; canonical rational smoothing terminates at a balanced word."
tags: []
sources: []
id: L2637
statement: |
  Let m>=3 be odd, b odd, and x a positive literal integer mx+b
  cycle with primitive exponent word e of length K and sum A. Put
  D=2^A-m^K, E=abs(D)/gcd(abs(D),abs(b)), M=max(x),
  R_i=floor(log_2(M/x_i)) and w_i=2^(sum_(j<i)e_j) m^(K-1-i).
  For any nonzero integer vector r with 0<=r_i<=R_i and
  r_(i+1)<=r_i+e_i-1 cyclically, v_i=e_i+r_i-r_(i+1) is a positive
  word of the same totals. Its rational mx+b cycle has every state
  strictly below M and is integral iff sum_i w_i 2^(-r_i)=0 mod E.
  An integral target lowers the original primitive-period/maximum rank.
  The canonical choice r=R is admissible whenever mx_i+b>2x_i.
  For m=3,b=1 and 3^K<2^A<4^K the same canonical operation on positive
  rational words terminates at a repetition of a balanced primitive word
  of counts (K/g,A/g), g=gcd(K,A), whose reduced denominator is
  2^(A/g)-3^(K/g). Rational smoothing need not preserve integrality.
status: proved
tier: 0
depends_on: [L2636]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T11:24:14Z
---

# theory/g0_cycles/L2637_bounded_height_descent

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2637_bounded_height_descent/_proof|_proof]]: Bounded exponent-height profiles give an exact full-modulus integer test and strict maximum descent; canonical rational smoothing terminates at a balanced word. Proof and scope.

***

Bounded exponent-height profiles give an exact full-modulus integer test and strict maximum descent; canonical rational smoothing terminates at a balanced word.

**Standing.** Author-recorded proof, tier 0. No independent examination or
Lean warrant is claimed. The general ordinary-source descent remains open.

**Dependency roles.**
[[theory/g0_cycles/L2636_narrow_cycle_exclusion/_index|L2636 identifies the
terminal rational word and denominator]]; the height identity and its rank
bound are proved directly.

**Verification.** Read [_proof.md](_proof.md). The
[[research/g0_cycles/trace_integrality/source_descent/evidence/_index|shared exact evidence]] states its finite
domains, controls and limitations. From the repository root, run
`uv run --no-sync python -O wiki/research/g0_cycles/trace_integrality/source_descent/evidence/main.py`.
The written argument carries the uniform statement; finite counts do not.

## Roadmap

The stated proposition is complete at author standing. The
[[research/g0_cycles/trace_integrality/source_descent/_index|source-conditioned construction sketch]] records the
remaining existence problem and the tested failures of broader implications.
