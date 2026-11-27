---
name: theory/models_computation/weak_proper_interpretations/L5309_all_degree_subsequence_collapse
desc: "Every finite-degree real scattered-subsequence potential weak on all eleven rules is constant."
tags: []
sources: []
id: L5309
statement: |
  Let D be a nonnegative integer and P(w)=sum_{|p|<=D} c_p N_p(w) on words over {f,t,0,1,2}, with real coefficients and N_p the number of scattered occurrences of p. If P is nonincreasing at every canonical occurrence of the eleven rules of L5300, then c_p=0 for every nonempty p. In particular no such potential is uniformly proper on binary words.
status: proved
tier: 0
depends_on: ["L5300"]
created: 2026-10-26T19:20:00Z
updated: 2026-10-26T19:30:38Z
---

# theory/models_computation/weak_proper_interpretations/L5309_all_degree_subsequence_collapse

[[theory/models_computation/weak_proper_interpretations/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L5309_all_degree_subsequence_collapse/_proof|_proof]]: The four carry differences identify the top tensor, and a finite rewrite squeeze removes it in every degree.

***

## Statement and scope

The conclusion holds in every finite degree, including inhomogeneous
potentials. There is no sign restriction on the coefficients. It closes the
case where the coefficient of the highest pure-t monomial is zero but mixed
coefficients of the same degree remain.

**Dependency roles.** [[theory/models_computation/weak_proper_interpretations/L5300_weak_properness_consumer/_index|L5300 supplies the rule table and finite normalization]];
the argument uses its canonical numeral convention and finite conversion
paths, not the boundedness conjecture. The [proof](_proof.md) uses ordered
block contexts to identify the top coefficient tensor, then a squeeze between
binary endpoints to remove that entire degree. Induction removes every
positive degree. No optimizer or asymptotic classification is a premise.

The degree-four certificates and the top-coefficient theorem remain useful
finite proofs of consequences, but their surviving inhomogeneous case is
settled by this argument. The theorem excludes a certificate class; it
does not refute boundedness or exclude general signed matrix products.


## Standing and verification

Author-recorded proof, tier 0. No independent whole-statement verification is claimed.

Check the [complete proof](_proof.md), especially isolation of ordered tensor coefficients and the uniform error bound for non-profile binary endpoints.

## Roadmap

The stated result has no remaining mathematical gap. The construction of a
finite weak proper value remains open in the
[[research/models_computation/weak_proper_interpretations/_index|whole-target sketch]].
