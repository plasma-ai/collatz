---
name: theory/models_computation/L9646_same_type_relative_grammar_lift
desc: "One two-block residue gap lifts to arbitrary mixed interleavings of two equal-type words, with exact collision exceptions."
tags: []
sources: []
id: L9646
statement: |
  Let U,V be distinct positive-exponent words of the same type
  (k,a), with 2^a>3^k. Write delta=pi(VU)-pi(UV), where pi is the
  affine fixed point, and assume delta!=0. If no nonzero integer in
  delta's 2-adic class modulo 2^(a+1) lies in the closed real interval
  between zero and delta, every cyclic concatenation using both U and V
  is nonintegral. All four unit-weight relative edge windows share a
  center. If the complete word has an exponent-one edge, a literal
  even-sum residual has original 0<abs(N)<D, support at most three,
  mass at most 5 max(B_U/(2^a-3^k),B_V/(2^a-3^k))+6 and height at most
  3 max(B_U/(2^a-3^k),B_V/(2^a-3^k))+4.
status: proved
tier: 0
depends_on: [L9638]
created: 2026-10-28T08:02:56Z
updated: 2026-10-28T08:02:56Z
---

# theory/models_computation/L9646_same_type_relative_grammar_lift

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9646_same_type_relative_grammar_lift/_proof|_proof]]: Exact argument, coefficient costs, scope and controls.

***

The [proof](_proof.md) states the full parameter scope and the precise
ordinary-integrality input. This result does not establish exclusion of every
nonterminal positive integer cycle.

**Dependency roles.** [[theory/models_computation/L9638_joint_source_energy_congruences/_index|L9638 supplies the four-edge relative-window consumer]].

## Standing and verification

Author-recorded proof, tier 0. No independent examination or Lean proof is
claimed. The [[research/models_computation/constructive_cycle_residuals/nonlocal_energy/source_transfers/evidence/_index|shared exact evidence]] recomputes the
specified finite domains, original numerators, costs and native controls.
Finite tests do not replace the written argument for an unbounded conclusion.
From the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/constructive_cycle_residuals/nonlocal_energy/source_transfers/evidence/main.py
```

## Roadmap

The stated result is proved at author standing. The
[[research/models_computation/constructive_cycle_residuals/nonlocal_energy/source_transfers/_index|source-transfer sketch]] keeps universal interval selection
open and distinguishes restricted family coverage from the cycle-exclusion target.
