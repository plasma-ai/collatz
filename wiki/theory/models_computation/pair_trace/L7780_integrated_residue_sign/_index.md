---
name: theory/models_computation/pair_trace/L7780_integrated_residue_sign
desc: "The universal integrated residue sign is refuted by an exact quartic certificate at depth sixteen."
tags: []
sources: []
id: L7780
statement: |
  For the positive shortcut Collatz map, put lambda_n(m)=3^{o_n(m)}/2^n,
  theta_n(m)=T^n(m)/lambda_n(m), and c=3^{1/4}.
  For every integer n>=0 and real t>=0,
  Rcal_n(c,t)=(1/3) sum_{o=0}^n binom(n,o)c^o/3^o
  sum_{k>=1}(t-2^n k/3^o)_+
  -sum_{m>=1, m=2 mod 3}c^{o_n(m)}(t-theta_n(m))_+
  is nonnegative.
status: refuted
tier: 0
depends_on: []
created: 2026-10-28T01:26:30Z
updated: 2026-10-28T01:34:39Z
---

# theory/models_computation/pair_trace/L7780_integrated_residue_sign

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7780_integrated_residue_sign/_refutation|_refutation]]: The universal integrated residue sign is refuted by an exact quartic certificate at depth sixteen.

***

The [exact counterexample](_refutation.md) has $n=16,t=1245$.
The claim is refuted at author-recorded tier 0; no independent review is
asserted. The nonnegative cone cannot be preserved by an update containing
all actual ordinary data.

The [[research/spine_potential/fixed_source_phase_discrepancy/laplace_residue|Laplace hierarchy]]
retains its exact identities and its qualified consumer. A bound for the
signed negative part is not refuted by this witness.

## Verification

The [[research/spine_potential/fixed_source_phase_discrepancy/evidence/_index|shared evidence entry point]]
reconstructs the quartic polynomial in its coalesced module, including every
source that can contribute. All verdicts remain active under Python optimization.

## Roadmap

The universal sign is refuted. The
[[research/spine_potential/fixed_source_phase_discrepancy/coalesced_transport|endpoint coalescence construction]]
replaces the summed-source cone and retains its separate open arithmetic bound.
