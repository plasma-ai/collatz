---
name: theory/g0_cycles/L11684_balanced_unit_phase_boundary
desc: "Simultaneous balanced unit divisions have a fully priced phase expression and fix the ordinary admission boundary."
tags: []
sources: []
id: L11684
statement: |
  For the positive exponent word and D,C_i,g of L11683, let L=2^b*3^p with b,p>=0. There is a unique odd Q in [-D,D) congruent to C_i/L modulo D, and k=(C_i-LQ)/D is integral. Then LQ=(1+3k)C_i-2^a_i*k*C_(i+1), gcd(Q,D)=g, |k|<=C_i/D+L, and Q=-D exactly when D|C_i. At a minimum phase r=C_i/D>1, a_i=1 and the absolute coefficient sum is at most 1+5K/(3 Lambda)+5L, where Lambda=A log 2-K log 3. Centered division by 2 and 3 commutes and fixes -D.
status: proved
tier: 0
depends_on: [L11683]
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T08:04:40Z
---

# theory/g0_cycles/L11684_balanced_unit_phase_boundary

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L11684_balanced_unit_phase_boundary/_proof|_proof]]: Simultaneous balanced unit divisions have a fully priced phase expression and fix the ordinary admission boundary.

***

**Statement.** For the positive exponent word and D,C_i,g of L11683, let L=2^b*3^p with b,p>=0. There is a unique odd Q in [-D,D) congruent to C_i/L modulo D, and k=(C_i-LQ)/D is integral. Then LQ=(1+3k)C_i-2^a_i*k*C_(i+1), gcd(Q,D)=g, |k|<=C_i/D+L, and Q=-D exactly when D|C_i. At a minimum phase r=C_i/D>1, a_i=1 and the absolute coefficient sum is at most 1+5K/(3 Lambda)+5L, where Lambda=A log 2-K log 3. Centered division by 2 and 3 commutes and fixes -D.

**Standing.** Author-recorded proof, tier 0. No independent review or Lean warrant is claimed.

The [proof](_proof.md) retains the full divisor and states where ordinary integrality enters.

**Evidence.** Run `uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/phase_certificates/evidence/main.py`. The [[research/g0_cycles/nonaffine_words/phase_certificates/evidence/_index|exact replay]] states its finite coverage and dependencies.

## Roadmap

The stated result has no remaining obligation at its author standing. The [[research/g0_cycles/nonaffine_words/phase_certificates/_index|whole-source sketch]] retains the open ordinary-source size and literal-descent requirements.

**Dependency roles.** [[theory/g0_cycles/L11683_odd_phase_admission_ideal/_index|L11683 supplies the full-divisor odd-combination consumer]].
