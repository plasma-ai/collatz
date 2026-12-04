---
name: theory/g0_cycles/L2695_two_pole_reset_exclusion
desc: "Two necessary ordinary divisors exclude an ordered return language with arbitrarily many separated expanding runs."
tags: []
sources:
- G. Rhin, Approximants de Padé et mesures effectives d'irrationalité (1987), Proposition, p. 160, display (7).
id: L2695
statement: |
  Use the original prefix P and blocks A,M,Z defined in L2694, and
  B=(1,1,1,1,1,1,1,1,2,2,1,1,3,5). Put k=5106041/588665.
  For n,p>=0 and a positive exponent word W, possibly empty, set
  L=len(W), s=sum(W), lambda=3^L/2^s and beta=rho(W)/2^s.
  Suppose lambda<=2, 0<=beta<=160, beta>=k*(lambda-1), and
  29s>=46L-24. For v=P A^n M B^p W Z, set
  t=23+2n+14p+L, a=40+3n+22p+s and D=2^a-3^t.
  If D>0, no integer Y satisfies v(Y)=8Y+1.
  These hypotheses allow every W in {C,BC,B^2C,B^3C,B^4C}*
  {empty,B,B^2,B^3,B^4}, where C=(1,3). The proof uses Rhin's
  published all-height bound with exponent 13.3.
status: proved
tier: 0
depends_on:
- L2694
created: 2026-10-27T19:40:49Z
updated: 2026-10-27T19:48:21Z
---

# theory/g0_cycles/L2695_two_pole_reset_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2695_two_pole_reset_exclusion/_proof|_proof]]: Two same-seam divisor identities, an ordered reset envelope, and a complete logarithmic remainder.

***

The [proof](_proof.md) gives the complete argument and exact evidence obligations. **Standing:** author-recorded, tier 0, using the published Rhin inequality. Its source statement is checked in the library; its original proof is not reverified here.

The full ordinary-U half-target implication remains open. The connector and tail hypotheses are part of the statement; no coverage of unrestricted ordinary sources is asserted.

## Roadmap

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/return_envelopes|The joint-return proof sketch]] identifies the missing source-dependent coefficient or coverage theorem and keeps this result separate from target acceptance.
