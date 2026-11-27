---
name: theory/g0_cycles/L11676_paired_loop_four_monomials
desc: "Four monomials represent every paired loop with uniformly bounded coefficients and exact defect valuations."
tags: []
sources: []
id: L11676
statement: |
  For u,v,w>=0 let P=(2)^(u+1)(5)(1)^v(4)(1)^(w+3)(2,1) and Q=(2)^u(3)(1)^(v+2)(2,5)(1)^w(3,1,1), with k=u+v+w+8 and a=2u+v+w+17. For the accelerated carry C, c=C(P)+4C(Q) equals -5*3^k+5*2^(a-1)+7*2^(2u+v+9)*3^(w+5)+2^(2u+5)*3^(v+w+8). Its four-term group representation has coefficient norm at most 18; n such loops with the specified rotated wrapper have norm at most 18n+14867. Moreover v2(c+5*3^k)=2u+5, and v2(3^(u+v)c(0,0,w)-c(u,v,w)) is 5 for u>0 and 9 for u=0,v>0.
status: proved
tier: 0
depends_on: [L11668]
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T03:52:53Z
---

# theory/g0_cycles/L11676_paired_loop_four_monomials

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L11676_paired_loop_four_monomials/_proof|_proof]]: Four monomials represent every paired loop with uniformly bounded coefficients and exact defect valuations.

***

**Statement.** For u,v,w>=0 let P=(2)^(u+1)(5)(1)^v(4)(1)^(w+3)(2,1) and Q=(2)^u(3)(1)^(v+2)(2,5)(1)^w(3,1,1), with k=u+v+w+8 and a=2u+v+w+17. For the accelerated carry C, c=C(P)+4C(Q) equals -5*3^k+5*2^(a-1)+7*2^(2u+v+9)*3^(w+5)+2^(2u+5)*3^(v+w+8). Its four-term group representation has coefficient norm at most 18; n such loops with the specified rotated wrapper have norm at most 18n+14867. Moreover v2(c+5*3^k)=2u+5, and v2(3^(u+v)c(0,0,w)-c(u,v,w)) is 5 for u>0 and 9 for u=0,v>0.

**Standing.** Author-recorded proved statement, tier 0. No independent review or Lean warrant is claimed.

The [proof](_proof.md) retains every variable clock and internal offset.
The coefficient bound does not bound the transverse height or force a useful
clock gap. [[theory/g0_cycles/L11668_antiperiod_fold_coalescence/_index|L11668 supplies the paired loops and their literal wrappers]].

**Evidence.** Run `uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/phase_admission/evidence/main.py`.
The [[research/g0_cycles/nonaffine_words/phase_admission/evidence/_index|shared exact replay]] states its finite coverage and limitations.

## Roadmap

The stated result has no remaining proof obligation at its author standing. The [[research/g0_cycles/nonaffine_words/phase_admission/_index|whole-source sketch]] records the unresolved source-selection theorem.
