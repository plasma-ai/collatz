---
name: theory/g2_divergence/L4313_phase_eliminant_contact
title: First mismatch determines the dyadic valuation of a phase eliminant
desc: |
  The first mismatch of two periodic binary tapes gives a unit leading term in their two-variable return eliminant, even after formal factors are removed.
tags: []
sources: []
id: L4313
statement: |
  For a nonempty binary word w, put a_w=X^O(w)-Y^|w| and
  E_w=sum_(i:w_i=0) Y^i X^(number of ones strictly after i).
  Let H_(u,v)=a_u E_v-a_v E_u. Then H_(u,v)=0 as a polynomial
  exactly when u^infinity=v^infinity. Otherwise, if k is the first
  differing index of those tapes, H_(u,v)=epsilon X^a Y^k+Y^(k+1)J
  for epsilon in {-1,1}, a>=0 and J in Z[X,Y]. Consequently for
  every odd integer p, v2(H_(u,v)(p,2))=k, equal to the minimum
  two-valuation of its collected monomial terms. For nonzero H_(u,v),
  in any factorization H_(u,v)=FG over Z[X,Y], each factor has a signed monomial as its
  lowest Y coefficient. Removing such formal factors cannot reveal
  extra dyadic cancellation in the remaining collected expansion.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T22:00:00Z
updated: 2026-12-09T08:08:24Z
---

# First mismatch determines the dyadic valuation of a phase eliminant

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4313_phase_eliminant_contact/_proof|_proof]]: The first unequal digit supplies the unique lowest Y term; multiplicativity controls every formal factor.

***

**Standing.** Author-recorded proof, tier 0. The [proof](_proof.md)
uses formal power series; it imports no Diophantine approximation estimate.

The [shared exact evidence](../../../research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/balanced_forks/evidence/_index.md)
checks every pair of nonempty binary words of length at most six and
the retained cross-level selectors.

This identifies the entire dyadic precision in this particular phase
eliminant. It neither bounds its odd numerical content nor excludes
different multiple-form constructions or sparse representations.

## Roadmap

The stated two-variable phase-eliminant contact identity is closed at author standing (tier 0; no independent review or Lean formalization). Bounding the odd numerical content or developing multiple-form constructions in the linked balanced-forks analysis remains open.
