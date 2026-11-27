---
name: theory/spine_potential/paid_excursion/L12978_persistent_positive_fitted_source
title: "L12978: A positive fitted source survives every live widening"
desc: "A positive fitted source survives every live widening."
tags: []
sources: []
id: L12978
statement: |
  Put m_* = 2531/1053 and m_I=(2531+979*2^252)/1053, an ordinary
  positive integer. Its first coefficient drop is at step 253. At height
  h=3, the complete source-one bank with weights (j+1)^(-2) is infeasible
  for K<3. For every wholly coefficient-live feasible width 3<=K<=60,
  its source profile is d_K=a_K(m_I-m_*)^2 with a_K>0, fitted root
  r_K=m_*>0 and residual floor e_K=0. For the word 1111(11111000)^31,
  the rational center has Gamma_j=-h_j+(243/13)(h_(j+1)+h_(j+2)).
  Thus no wholly live feasible widening at this height makes the fitted
  source nonpositive.
status: proved
tier: 0
depends_on: [L12959]
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T12:18:04Z
---

# L12978: A positive fitted source survives every live widening

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L12978_persistent_positive_fitted_source/_proof|_proof]]: Author argument for the stated scope of L12978.

***

The [complete author argument](_proof.md) has tier 0 standing.
There is no independent review or formal verification.

**Dependency roles.** [[theory/spine_potential/paid_excursion/L12959_full_weighted_source_reserve/_index|L12959 supplies the complete weighted source reserve, contents and quotient identities]].

## Verification

[[research/spine_potential/paid_excursion/overlapping_relations/compactness/source_payment/evidence/_index|The exact local evidence]] reconstructs the finite witnesses
and mathematical inputs. It awards no independent tier or asymptotic conclusion.

## Roadmap

The stated finite or conditional result has a complete author argument.
[[research/spine_potential/paid_excursion/overlapping_relations/compactness/source_payment/widening_payment|The complete payment argument]] explains its role, controls
and the remaining whole-target gap.
