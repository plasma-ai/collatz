---
name: theory/g0_cycles/L11681_native_reduced_phase_pair_supplier
desc: "The universal native reduced phase-pair supplier fails, including on a primitive no-half word above the normalized source floor."
tags: []
sources: []
id: L11681
statement: |
  For every primitive positive exponent word w of length K>=2 and total A with D=2^A-3^K>0, put C=sum_i 3^(K-1-i)2^P_i, g=gcd(D,C), d=D/g, and let X_i be its positive odd native cycle with X_0=C/g. There exist distinct phases i,j such that abs(X_i-X_j)/(2^v2(X_i-X_j)*3^v3(X_i-X_j))<d.
status: refuted
tier: 0
depends_on: [L11680]
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T08:04:40Z
---

# theory/g0_cycles/L11681_native_reduced_phase_pair_supplier

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L11681_native_reduced_phase_pair_supplier/_refutation|_refutation]]: A literal floor-qualified native word has no reduced phase difference below its forcing.

***

**Statement.** For every primitive positive exponent word w of length K>=2 and total A with D=2^A-3^K>0, put C=sum_i 3^(K-1-i)2^P_i, g=gcd(D,C), d=D/g, and let X_i be its positive odd native cycle with X_0=C/g. There exist distinct phases i,j such that abs(X_i-X_j)/(2^v2(X_i-X_j)*3^v3(X_i-X_j))<d.

**Standing.** Author-recorded refuted statement, tier 0. The [refutation](_refutation.md) reconstructs a literal positive native counterexample and exhausts all candidate pairs. No independent review or Lean warrant is claimed.

For actual segment total s from i to j=i+ell, choose the raw
binomial [(ell,s)]-1 and the clock window beginning at j. Then b=0 in
[[theory/g0_cycles/L11677_binomial_source_phase_quotient/_index|L11677, which identifies its full-divisor quotient with this phase difference]].
If true, the assertion would supply a nonzero integer admission numerator below D.
At ordinary forcing d=1 it would require a nonzero integer core below 1,
so the assertion implies L526. The converse on all native words is not proved.
The length-one ordinary case satisfies (2^a-3)x=1, forcing a=2 and x=1;
every nontrivial ordinary cycle therefore lies in the stated K>=2 domain.
On the hypothetical least ordinary source alone, the supplier is L526-equivalent
by vacuity when L526 holds; no strictly weaker classification is claimed.

The comparison replay finds a qualifying pair in all 86103 primitive positive-D
words of lengths 2 through 8 on letters 1,2,3,4, all 169 specified retained
native sources, and all 21 retained binary words of counts (306,485) whose
cyclic length-9 factors are all distinct. These are test domains, not
source-coverage premises. The [[research/g0_cycles/nonaffine_words/phase_admission/selectors|source-dependent lag analysis]]
records a false one-lag restriction and its tested repair.

**Evidence.** Run `uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/phase_certificates/evidence/main.py`. The [[research/g0_cycles/nonaffine_words/phase_certificates/evidence/_index|counterexample replay]] verifies the absence reduction. The positive comparison domains are retained in the phase_admission evidence.

**Dependency roles.** [[theory/g0_cycles/L11680_binary_phase_difference_valuations/_index|L11680 supplies the exact binary valuations used by the complete pair reduction]]. The conditional quotient interpretation from L11677 is context and is not a premise of the refutation.

## Roadmap

The universal statement is refuted. The [[research/g0_cycles/nonaffine_words/phase_certificates/_index|whole-source sketch]] replaces the failed native supplier by the open ordinary-specific strict bound, with tested larger-coefficient and support repairs.
