---
name: theory/models_computation/growing_burst_arithmetic/L8177_two_place_hankel_nonvanishing
title: "L8177: Two-place convergence forces cofinally nonzero Hankel minors"
desc: "Two-place convergence forces cofinally nonzero Hankel minors."
tags: []
sources: []
id: "L8177"
statement: "A rational sequence w_t converging to zero in Q_2 and to a finite nonzero real limit satisfies no eventual constant-coefficient linear recurrence over Q. Consequently, for every fixed b>=0, det(w_{b+i+j})_{0<=i,j<r} is nonzero for infinitely many r. For any hypothetical divergent positive Collatz orbit, the normalized complete-burst sequence W_t=V+q_t of L8176 has these limits by the author-standing reciprocal estimate L6000. Thus its leading Hankel determinants are nonzero at cofinally many orders, for each fixed shift. If all e_t=1 and k_t in {2,3}, the real convergence follows directly without L6000. There is no bound here on the next nonzero order or on its primitive coefficient height."
status: "proved"
tier: 0
depends_on: ["L8176", "L6000"]
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T19:52:10Z
---

# L8177: Two-place convergence forces cofinally nonzero Hankel minors

[[theory/models_computation/growing_burst_arithmetic/_index|..]]

[[theory/models_computation/growing_burst_arithmetic/L8177_two_place_hankel_nonvanishing/_proof|_proof]]: Author proof with all source, content and height qualifications.

***

A rational sequence w_t converging to zero in Q_2 and to a finite nonzero real limit satisfies no eventual constant-coefficient linear recurrence over Q. Consequently, for every fixed b>=0, det(w_{b+i+j})_{0<=i,j<r} is nonzero for infinitely many r. For any hypothetical divergent positive Collatz orbit, the normalized complete-burst sequence W_t=V+q_t of L8176 has these limits by the author-standing reciprocal estimate L6000. Thus its leading Hankel determinants are nonzero at cofinally many orders, for each fixed shift. If all e_t=1 and k_t in {2,3}, the real convergence follows directly without L6000. There is no bound here on the next nonzero order or on its primitive coefficient height.

## Standing and verification

The [complete argument](_proof.md) is author-recorded, tier 0. No independent review or formal verification is claimed.

**Dependency roles.** [[theory/models_computation/growing_burst_arithmetic/L8176_affine_hankel_source_rows/_index|L8176]] supplies the exact normalized sequence and native valuations. [[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000]] supplies the bounded carry only for distinct positive literal prefixes and remains author-recorded. The abstract two-place statement and its bounded-alphabet specialization do not require that reciprocal premise.

The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/source_hankel/evidence/_index|shared exact evidence]] checks finite native instances, full coefficients and the stated control failures. It does not establish an infinite-orbit estimate by enumeration. Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/source_hankel/evidence/main.py
```

## Roadmap

The stated proposition is proved at author standing. The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/source_hankel/_index|source Hankel sketch]] records its role and the remaining original-height estimate. This result does not prove L529.
