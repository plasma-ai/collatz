---
name: theory/g0_cycles/L2696_recomputed_pole_ordinary_exclusion
desc: "Recomputing the second expanding center excludes positive ordinary closure for the macro B^5C and an arbitrary contracting tail."
tags: []
sources:
- G. Rhin, Approximants de Padé et mesures effectives d'irrationalité (1987), Proposition, p. 160, display (7).
id: L2696
statement: |
  Use the original P,A,M,Z of L2694 and B,C of L2695, and let
  E=B^5 C. For n,p>=0 and a positive exponent word W, possibly
  empty, write L=len(W), s=sum(W), and suppose 5s>=9L and
  0<=rho(W)/2^s<=4. For v=P A^n M E^p W Z, set
  t=23+2n+72p+L, a=40+3n+114p+s and D=2^a-3^t.
  If D>0, no positive integer Y satisfies v(Y)=8Y+1.
  The proof uses Rhin's published all-height bound with exponent 13.3.
  No assertion about negative integer seams or arbitrary return coverage
  is included.
status: proved
tier: 0
depends_on:
- L2694
- L2695
created: 2026-10-27T19:40:49Z
updated: 2026-10-27T19:48:21Z
---

# theory/g0_cycles/L2696_recomputed_pole_ordinary_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2696_recomputed_pole_ordinary_exclusion/_proof|_proof]]: A recomputed expanding center, positivity from the actual ordinary seam, and a complete finite exclusion.

***

The [proof](_proof.md) gives the complete argument and exact evidence obligations. **Standing:** author-recorded, tier 0, using the published Rhin inequality. Its source statement is checked in the library; its original proof is not reverified here.

The full ordinary-U half-target implication remains open. The connector and tail hypotheses are part of the statement; no coverage of unrestricted ordinary sources is asserted.

## Roadmap

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/return_envelopes|The joint-return proof sketch]] identifies the missing source-dependent coefficient or coverage theorem and keeps this result separate from target acceptance.
