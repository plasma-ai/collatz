---
name: theory/g0_cycles/L11678_isolated_defect_full_divisor_exclusion
desc: "The period-31202 mechanical paired word with its isolated four-loop defect has a strict full-divisor certificate."
tags: []
sources: []
id: L11678
statement: |
  For 0<=i<1013 let w_i=7+floor(396(i+1)/1013)-floor(396i/1013), v_i=0, u_506=4 and all other u_i=0. Form U,V from the paired loops and wrappers of L11668. The original word UV is primitive of length 31202 and sum 49454. Its raw prefix binomial with translation (1693,2683), cleared in the clock window starting at 15596, has a nonzero integer numerator of 39788 bits and satisfies abs(Nhat)<2^39793<D=2^49454-3^31202. Hence UV is not an ordinary positive accelerated Collatz cycle word.
status: proved
tier: 0
depends_on: [L11668, L11677]
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T03:52:53Z
---

# theory/g0_cycles/L11678_isolated_defect_full_divisor_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L11678_isolated_defect_full_divisor_exclusion/_proof|_proof]]: The period-31202 mechanical paired word with its isolated four-loop defect has a strict full-divisor certificate.

***

**Statement.** For 0<=i<1013 let w_i=7+floor(396(i+1)/1013)-floor(396i/1013), v_i=0, u_506=4 and all other u_i=0. Form U,V from the paired loops and wrappers of L11668. The original word UV is primitive of length 31202 and sum 49454. Its raw prefix binomial with translation (1693,2683), cleared in the clock window starting at 15596, has a nonzero integer numerator of 39788 bits and satisfies abs(Nhat)<2^39793<D=2^49454-3^31202. Hence UV is not an ordinary positive accelerated Collatz cycle word.

**Standing.** Author-recorded proved statement, tier 0. No independent review or Lean warrant is claimed.

The [proof](_proof.md) keeps both actual half factors and compares
exact integers. No logarithmic estimate is used.

**Dependency roles.** [[theory/g0_cycles/L11668_antiperiod_fold_coalescence/_index|L11668 supplies the literal family]];
[[theory/g0_cycles/L11677_binomial_source_phase_quotient/_index|L11677 supplies the full-divisor phase quotient and nonvanishing]].

**Evidence.** Run `uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/phase_admission/evidence/main.py`.
The [[research/g0_cycles/nonaffine_words/phase_admission/evidence/_index|shared exact replay]] states its finite coverage and limitations.

## Roadmap

The stated result has no remaining proof obligation at its author standing. The [[research/g0_cycles/nonaffine_words/phase_admission/_index|whole-source sketch]] records the unresolved source-selection theorem.
