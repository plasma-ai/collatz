---
name: theory/spine_potential/paid_excursion/L12959_full_weighted_source_reserve
title: "L12959: Full weighted source minors and simultaneous border payment"
desc: "Full weighted source minors and simultaneous border payment."
tags: []
sources: []
id: L12959
statement: |
  Fix one actual integer shortcut orbit, its four-block states X_j,
  lambda_j=3^O_j/16^j, and the complete primitive-row integer carry matrix
  A(h,K), of rank h, with K>=h. Put z_j=((j+1)^2 lambda_j^2)^(-1),
  D=sum_(|I|=h) det(A_I)^2 product_(j in I)z_j. For each h+1 subset J,
  let v^J be its cofactor kernel vector, t_J its content, c^J=v^J/t_J,
  S_J=X dot c^J; omit zero v^J. Let N=sum_J t_J^2 S_J^2 product z_j
  and M=sum_(J:S_J!=0) t_J^2 product z_j. If the source is feasible,
  its weighted squared reserve is d=N/D and its minimum energy is E=D/N.
  The exact source-image generator nu is the gcd of augmented h+1 minors
  divided by the gcd of h minors, and 16^h divides nu. Thus E<=R=D/(nu^2 M),
  with exact discarded factor Q=N/(nu^2 M)>=1 and E=R/Q.
  Full widening gives reserve gain A>=0 and the next row reserve loss B>=0;
  its positive net energy is (B-A)_+/(d d'), with both endpoint reserves
  retained. These finite identities assert no asymptotic upper bound.
status: proved
tier: 0
depends_on: [L11425, L12953]
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T04:53:20Z
---

# L12959: Full weighted source minors and simultaneous border payment

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L12959_full_weighted_source_reserve/_proof|_proof]]: Full weighted source minors and simultaneous border payment.

***

The [complete author argument](_proof.md) is recorded at tier 0.
There is no independent review or formal verification.

[[theory/spine_potential/paid_excursion/L11425_normal_width_original_kernel/_index|L11425 supplies the literal integer matrix and binary source transport]]; [[theory/spine_potential/paid_excursion/L12953_hilbert_energy_and_carry_accounting/_index|L12953 supplies the projection interpretation of the minimum energy]].

## Verification

[[research/spine_potential/paid_excursion/overlapping_relations/compactness/source_payment/evidence/_index|The exact evidence and its finite scope]] retain
the required original sources, vectors, endpoints and controls. The analytic
proofs are textual; finite checks do not prove an asymptotic estimate.

## Roadmap

The stated assertion is proved at author scope. It supplies no native
asymptotic upper payment. [[research/spine_potential/paid_excursion/overlapping_relations/compactness/source_payment/_index|The full source-payment argument]]
states the remaining gap and the tested repairs.
