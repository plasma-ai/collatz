---
name: theory/g0_cycles/L11687_two_sided_integer_anchor_bound
desc: "Two-sided agreement with a distinct periodic anchor forces a fully priced integer separation."
tags: []
sources: []
id: L11687
statement: |
  Let x_j be a closed odd integer orbit satisfying 2^a_i*x_(i+1)=m*x_i+d, with m in {3,5}, odd d!=0, and primitive positive exponent word w. Let u be a primitive positive exponent word not conjugate to w, with n letters, sum s, D_u=2^s-m^n and carry C_u at the chosen anchor phase. If the next q letters agree with periodic u, with exponent sum f, and the preceding p letters also agree, then M=D_u*x_j-d*C_u is nonzero and divisible by 2^f*m^p, hence 2^f*m^p<=|D_u|*|x_j|+|d*C_u|. For positive ordinary 3x+1, max x<=K*2^Delta*exp(Lambda)/(3 Lambda), where Lambda=A log 2-K log 3 and Delta=range_i(i log2(3)-P_i), and P_i=sum_(j<i) a_j.
status: proved
tier: 0
lean: Collatz.L11687.claim
depends_on: []
created: 2026-10-30T00:00:00Z
updated: 2026-11-25T01:24:40Z
---

# theory/g0_cycles/L11687_two_sided_integer_anchor_bound

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L11687_two_sided_integer_anchor_bound/_proof|_proof]]: Two-sided agreement with a distinct periodic anchor forces a fully priced integer separation.

***

**Statement.** Let x_j be a closed odd integer orbit satisfying 2^a_i*x_(i+1)=m*x_i+d, with m in {3,5}, odd d!=0, and primitive positive exponent word w. Let u be a primitive positive exponent word not conjugate to w, with n letters, sum s, D_u=2^s-m^n and carry C_u at the chosen anchor phase. If the next q letters agree with periodic u, with exponent sum f, and the preceding p letters also agree, then M=D_u*x_j-d*C_u is nonzero and divisible by 2^f*m^p, hence 2^f*m^p<=|D_u|*|x_j|+|d*C_u|. For positive ordinary 3x+1, max x<=K*2^Delta*exp(Lambda)/(3 Lambda), where Lambda=A log 2-K log 3 and Delta=range_i(i log2(3)-P_i), and P_i=sum_(j<i) a_j.

**Standing.** Author-recorded proof, tier 0. The declaration named in the `lean:` field, `Collatz.L11687.claim`, exists in the Lean corpus and passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no native_decide). No `Fidelity.lean` pins and no independent whole-statement fidelity audit of that declaration are retained, so the tier stays as recorded.

The [proof](_proof.md) retains the full divisor and states where ordinary integrality enters.

**Evidence.** Run `uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/phase_certificates/evidence/main.py`. The [[research/g0_cycles/nonaffine_words/phase_certificates/evidence/_index|exact replay]] states its finite coverage and dependencies.

## Roadmap

The stated result has no remaining obligation at its author standing. The [[research/g0_cycles/nonaffine_words/phase_certificates/_index|whole-source sketch]] retains the open ordinary-source size and literal-descent requirements.
