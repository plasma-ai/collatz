---
name: theory/g0_cycles/L11679_binomial_triangle_bound_obstruction
desc: "A floor-qualified native binary word defeats every raw-binomial triangle estimate while admitting an exact small numerator."
tags: []
sources: []
id: L11679
statement: |
  Let W be the 15601-letter word in wiki/research/g0_cycles/nonaffine_words/phase_admission/evidence/assets/binary_15601_block256.json, with sum A=24727. It is primitive, has no equal half, and its native positive cycle has floor(min X_i/d)=1062152. Put D=2^A-3^K and F=sum_i[(i,P_i)] in Z[Z^2/Z(K,A)]. For every nonidentity binomial [(ell,s)]-1 and every clock window, its surviving coefficient norm B, clock span L and transverse width tau satisfy B*2^((A/K)L+tau)>D. Nevertheless translation (2522,4000), cleared at clock 8008, has a nonzero 24706-bit numerator smaller than D, whose bit length is 24712.
status: proved
tier: 0
depends_on: [L11677]
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T03:52:53Z
---

# theory/g0_cycles/L11679_binomial_triangle_bound_obstruction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L11679_binomial_triangle_bound_obstruction/_proof|_proof]]: A floor-qualified native binary word defeats every raw-binomial triangle estimate while admitting an exact small numerator.

***

**Statement.** Let W be the 15601-letter word in wiki/research/g0_cycles/nonaffine_words/phase_admission/evidence/assets/binary_15601_block256.json, with sum A=24727. It is primitive, has no equal half, and its native positive cycle has floor(min X_i/d)=1062152. Put D=2^A-3^K and F=sum_i[(i,P_i)] in Z[Z^2/Z(K,A)]. For every nonidentity binomial [(ell,s)]-1 and every clock window, its surviving coefficient norm B, clock span L and transverse width tau satisfy B*2^((A/K)L+tau)>D. Nevertheless translation (2522,4000), cleared at clock 8008, has a nonzero 24706-bit numerator smaller than D, whose bit length is 24712.

**Standing.** Author-recorded proved statement, tier 0. No independent review or Lean warrant is claimed.

The [proof](_proof.md) gives a finite exhaustive reduction for all
translations and windows. This is an obstruction to one estimate, not to
binomial certificates. The source satisfies the retained period and normalized
minimum floors but has native forcing greater than one.

**Dependency roles.** [[theory/g0_cycles/L11677_binomial_source_phase_quotient/_index|L11677 supplies the exact full-divisor numerator and its nonvanishing]].

**Evidence.** Run `uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/phase_admission/evidence/main.py`.
The [[research/g0_cycles/nonaffine_words/phase_admission/evidence/_index|shared exact replay]] states its finite coverage and limitations.

## Roadmap

The stated result has no remaining proof obligation at its author standing. The [[research/g0_cycles/nonaffine_words/phase_admission/_index|whole-source sketch]] records the unresolved source-selection theorem.
