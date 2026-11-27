---
name: theory/g0_cycles/L11682_single_farey_lag_supplier
desc: "One Farey-inverse lag does not supply a small reduced phase difference even under the retained numerical source floors."
tags: []
sources: []
id: L11682
statement: |
  For every primitive binary exponent word of counts (K,A) with K>=1636, log2(3)<A/K<2, gcd(K,A)=1 and native positive normalized minimum min X_i/d>=330750, let ell be the integer 1<=ell<K with A*ell congruent to 1 modulo K. There is a phase i with core6(X_(i+ell)-X_i)<d.
status: refuted
tier: 0
depends_on: [L11679]
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T08:04:40Z
---

# theory/g0_cycles/L11682_single_farey_lag_supplier

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L11682_single_farey_lag_supplier/_refutation|_refutation]]: One Farey-inverse lag does not supply a small reduced phase difference even under the retained numerical source floors.

***

**Statement.** For every primitive binary exponent word of counts (K,A) with K>=1636, log2(3)<A/K<2, gcd(K,A)=1 and native positive normalized minimum min X_i/d>=330750, let ell be the integer 1<=ell<K with A*ell congruent to 1 modulo K. There is a phase i with core6(X_(i+ell)-X_i)<d.

**Standing.** Author-recorded refuted statement, tier 0. No independent review or Lean warrant is claimed.

The [refutation](_refutation.md) uses a native positive rational
source, not an ordinary unit-forcing cycle. It does not refute L526 or the
unrestricted pair supplier by that same witness, which has a qualifying
pair at another lag. The [[theory/g0_cycles/L11681_native_reduced_phase_pair_supplier/_index|unrestricted supplier has a separate complete counterexample]].

**Dependency roles.** [[theory/g0_cycles/L11679_binomial_triangle_bound_obstruction/_index|L11679 supplies the literal floor-qualified native source]].

**Evidence.** Run `uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/phase_admission/evidence/main.py`.
The [[research/g0_cycles/nonaffine_words/phase_admission/evidence/_index|shared exact replay]] states its finite coverage and limitations.

## Roadmap

The stated result has no remaining proof obligation at its author standing. The [[research/g0_cycles/nonaffine_words/phase_admission/_index|whole-source sketch]] records the unresolved source-selection theorem.
