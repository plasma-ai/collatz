---
name: theory/spine_potential/paid_excursion/L12979_positive_rational_tangent_energy
title: "L12979: Positive rational admission does not bound source energy"
desc: "Positive rational admission does not bound source energy."
tags: []
sources: []
id: L12979
statement: |
  Let N=252, m_*=2531/1053 and epsilon_q=2^N/(2^(N+q)+1), for integers
  q>=N. The positive rational source m_q=m_*+epsilon_q has odd denominator
  and follows the native word 1111(11111000)^31 through N. Every coefficient
  is at least one. At height 3 and every feasible width 3<=K<=60 its
  complete energy is E_K=1/(a_K epsilon_q^2)>1/(2 epsilon_q^2), unbounded
  as q tends to infinity. By contrast, every ordinary integer m sharing
  those N parities satisfies |m-m_*|>=2^N/1053.
status: proved
tier: 0
depends_on: [L12978]
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T12:18:04Z
---

# L12979: Positive rational admission does not bound source energy

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L12979_positive_rational_tangent_energy/_proof|_proof]]: Author argument for the stated scope of L12979.

***

The [complete author argument](_proof.md) has tier 0 standing.
There is no independent review or formal verification.

**Dependency roles.** [[theory/spine_potential/paid_excursion/L12978_persistent_positive_fitted_source/_index|L12978 supplies the exact three-row recurrence and positive constant reserve on this word]].

## Verification

[[research/spine_potential/paid_excursion/overlapping_relations/compactness/source_payment/evidence/_index|The exact local evidence]] reconstructs the finite witnesses
and mathematical inputs. It awards no independent tier or asymptotic conclusion.

## Roadmap

The stated finite or conditional result has a complete author argument.
[[research/spine_potential/paid_excursion/overlapping_relations/compactness/source_payment/widening_payment|The complete payment argument]] explains its role, controls
and the remaining whole-target gap.
