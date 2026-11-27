---
name: theory/g0_cycles/L2693_two_loop_ordinary_closure
desc: "An explicit height-three, one-crossing full-U family has unbounded circuit count, but no member closes as an ordinary unit source."
tags: []
sources:
- G. Rhin, Approximants de Padé et mesures effectives d'irrationalité (1987), Proposition, p. 160, display (7).
id: L2693
statement: |
  Define two physical half words e(n,m), v(n,m) by the five blocks
  listed in the proof: a fixed prefix, n repetitions of (1,2), a
  fixed middle, m repetitions of (1,3), and a fixed suffix, with
  n,m>=0. Their totals are t=23+2n+2m and a=40+3n+4m,
  sum e=a+3 and sum v=a-3. Whenever D=2^a-3^t>0, the closed
  rational unit source for e followed by v is positive and primitive,
  has max H=3 with H nonconstant, entire integer U, U_0=1,
  U_t=-1 and exactly one U sign crossing per half. Its number of
  cyclic occurrences of an exponent greater than one immediately
  after an exponent one is 11+2n+2m, unbounded in this family.
  Nevertheless no member with D>0 is an ordinary unit source.
  The exclusion consumes Rhin's published bound
  |u_0+u_1 ln 2+u_2 ln 3| >= max(|u_1|,|u_2|)^(-13.3)
  for integer coefficients of height at least two.
status: proved
tier: 0
depends_on:
- L2691
created: 2026-10-27T17:47:49Z
updated: 2026-10-27T17:47:49Z
---

# theory/g0_cycles/L2693_two_loop_ordinary_closure

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2693_two_loop_ordinary_closure/_proof|_proof]]: Two physical loop insertions, exact S-conductor elimination, and a logarithmic bound with a finite remainder.

***

The [proof](_proof.md) gives the family, its exact ordinary-closure
equation and the complete exclusion. **Standing:** author-recorded,
tier 0, using the published Rhin inequality. The source statement is
checked in the library; its original proof is not reverified here.

This is a fixed-family result. It neither covers all ordinary U returns
nor excludes arbitrary changing-height ordinary sources.

## Roadmap

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/two_loop_returns|The two-loop return mechanism]] records the simultaneous S seam as
the remaining generalization. The circuit count also shows why a bound
on sign crossings alone cannot justify a small return alphabet for
rational full-U sources.
