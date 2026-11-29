---
name: theory/models_computation/L9533_characteristic_factor_recurrence
desc: "Every characteristic prefix of an irrational rotation has an all-phase occurrence window of at most twice its length."
tags: []
sources: []
id: L9533
statement: |
  Let 0<alpha<1 be irrational and let C_alpha(n)=floor((n+2)alpha)-floor((n+1)alpha).
  For k>=1, the phase cell of h_k=C_alpha[0:k] is a longest cell in the
  partition {-j alpha mod1:0<=j<=k}. Every lower or upper mechanical word
  of slope alpha contains h_k in every window of 2k letters.
status: proved
tier: 0
lean: Collatz.L9533.claim
depends_on: []
created: 2026-10-28T03:33:10Z
updated: 2026-11-25T01:24:40Z
---

# theory/models_computation/L9533_characteristic_factor_recurrence

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9533_characteristic_factor_recurrence/_proof|_proof]]: Author-recorded proof of L9533, including its hypotheses, exact scope and limitations.

[[theory/models_computation/L9533_characteristic_factor_recurrence/evidence/_index|evidence/]]: Integer-certified characteristic cells, boundary words, occurrence covers and ordered descriptors, including every intervening length through 665.

***

Author-recorded proof, tier 0; no independent examination. The declaration
named in the `lean:` field, `Collatz.L9533.claim`, exists in the Lean corpus
and passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry,
no native_decide). No `Fidelity.lean` pins and no independent whole-statement
fidelity audit of that declaration are retained, so the tier stays as recorded.

The [[theory/models_computation/L9533_characteristic_factor_recurrence/_proof|proof]] gives the
complete argument and its scope. The [local executable evidence](evidence/_index.md) reruns its finite checks. Finite checks support their stated
finite clauses; they are not an independent proof review or an asymptotic
survivor-floor certificate.

## Roadmap

The occurrence price is proved for this explicit family. Its exponential arithmetic floor is [[theory/models_computation/L9536_dyadic_standard_power_floor/_index|the open dyadic-power supplier]].

The complete conditional consumer is the
[[research/record_depth_duality/characteristic_hard_factors/_index|characteristic hard-factor sketch]]. Its arithmetic floor,
arbitrary-path charge and matching FAST estimate remain separate obligations.
