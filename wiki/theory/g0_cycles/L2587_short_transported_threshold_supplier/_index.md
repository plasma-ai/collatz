---
name: theory/g0_cycles/L2587_short_transported_threshold_supplier
desc: 'L2587: independent transported intervals at logarithmic two-sided window depth need not exclude a closed rational unit source.'
tags: []
sources: []
id: L2587
statement: >-
  Let a primitive positive rational unit cycle with all y_i>1 have
  exponent word w, length K, total E and rho=3^K/2^E<1. Rotate any
  phase at which every incoming segment of length at most K has gain
  less than one to zero. Put H=K/[3(1-rho)], B=ceil(log2 H)+2,
  and unroll y_i=u_i*y_0+beta_i. For some phase i and positive
  f,h with f+h<=B, the interval [u_i+beta_i,u_i*H+beta_i) contains
  no integer in the CRT class determined by its f outgoing odd rows
  and h incoming rows, of modulus 2^(A+1)*3^h where A is the
  outgoing exponent sum.
status: refuted
tier: 0
depends_on: []
created: 2026-10-27T12:12:02Z
updated: 2026-10-27T12:12:02Z
---

# theory/g0_cycles/L2587_short_transported_threshold_supplier

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2587_short_transported_threshold_supplier/_refutation|_refutation]]: An exact 1277-state high-bridge word fills every independent transported interval in the stated domain while its endpoint pullbacks disagree.

***

The [refutation](_refutation.md) retains one closed rational word with
K=1277,E=2024 and a unique allowed anchor. All 242630 phase/window
intervals for B=20 contain an admissible integer. This is a failure
of independent selection, not an ordinary integer countercycle.

**Verification record.** Author-recorded exact computational
counterexample, tier 0; no independent review or formalization.
From the repository root run
`uv run --no-sync python wiki/research/g0_cycles/shared_integer_values/weighted_thresholds/evidence/main.py`.
The exact word and its ordinary endpoint path inputs are retained in
the shared `evidence/assets/closure_words.json` as `bridge1277`.
Every decision uses integers or exact fractions; wide intervals are
handled by the proved fact that an interval of width at least M
contains a representative of every residue modulo M.

## Roadmap

The specified uniform budget is false. The
[[theory/g0_cycles/L2588_coupled_endpoint_closure/_index|coupled endpoint
criterion]] rejects this witness by requiring one common starting value.
Its universal nontrivial-unit exclusion remains open.
