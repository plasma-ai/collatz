---
name: theory/models_computation/minimum_heads/L12179_divergent_mean_head_kernel
desc: "Raw inverse-head kernel means diverge even after a fixed finite past is removed."
tags: []
sources: []
id: L12179
statement: |
  Let Omega be the fair A/B word law conditional on initial AAA,
  times independent Haar measure on Z_3. For a target residue r modulo3^J,
  let G_J(r) sum (3^o/2^s)^2 over admitted inverse words stopped exactly
  at their J-th odd inverse, and G_0=1. For a T-block prefix let r_T be
  its affine endpoint residue modulo3^(2T), and H_T=G_(2T)(r_T)/(9/8)^(2T).
  Then E[H_T-1]>=2^(T-46)-2^(-20)-2^(-23)+2^(3-T) for T>=27.
  Let R_K remove every strictly paid finite inverse head into the own or
  F(n)=5(n+3)/2 orbit at times0 through3K, using original thresholds
  A_t and (5/2)A_t^F. For every fixed K>=0,
  E[1_(R_K)(H_T-1)] tends to infinity as T tends to infinity.
  On the single word A^infinity, the full native fiber with no such
  strictly paid head has Haar measure greater than232111/1000000.
  No positive measure for the full product residual, ordinary divergent
  source, or exclusion of E_min9 follows.
status: proved
tier: 0
depends_on: [L12172, L12178]
created: 2026-10-29T21:14:16Z
updated: 2026-10-29T21:14:16Z
---

# theory/models_computation/minimum_heads/L12179_divergent_mean_head_kernel

[[theory/models_computation/minimum_heads/_index|..]]

[[theory/models_computation/minimum_heads/L12179_divergent_mean_head_kernel/_proof|_proof]]: Kernel recurrence, positive constant-A native fiber and exact rare-cylinder obstruction.

***

Raw inverse-head kernel means diverge even after a fixed finite past is removed.

**Dependency roles.**
[[theory/models_computation/minimum_heads/L12172_deep_stretch_word_heads/_index|L12172 supplies the native integer potential for early-head exclusion]].
[[theory/models_computation/minimum_heads/L12178_switched_reservoir_entrance/_index|L12178 supplies the disjoint paid cylinders with exponentially growing kernel weights]].

[[theory/models_computation/minimum_heads/L12179_divergent_mean_head_kernel/_proof|The complete author argument]] gives the hypotheses,
native guards, original prices and limitations.

## Standing and verification

Author-recorded, tier 0. No independent review or formal verification is
claimed. [[research/minimum_source_descent/conditioned_heads/evidence/_index|The exact evidence]] checks the retained
finite inputs and ordinary histories; the all-order deductions remain in
the proof. From the repository root:

```sh
uv run --no-sync python -O wiki/research/minimum_source_descent/conditioned_heads/evidence/main.py
```

## Roadmap

The stated result is closed at author standing.
[[research/minimum_source_descent/conditioned_heads/_index|The conditioned-head sketch]] retains the coverage and
ordinary-source obligations that this result does not discharge.
