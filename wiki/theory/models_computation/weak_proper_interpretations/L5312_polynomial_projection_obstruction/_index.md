---
name: theory/models_computation/weak_proper_interpretations/L5312_polynomial_projection_obstruction
desc: "Two specified nonnegative polynomial projection architectures fail weakness or properness in every degree."
tags: []
sources: []
id: L5312
statement: |
  Take initial state (0,0), readout the second coordinate, and either F(x,y)=(x+1,y+x^2) or F(x,y)=(y,x+y+1). Let T=(T_x,T_y), where T_y is a real polynomial with nonnegative coefficients and T_x is arbitrary. If the resulting binary value is weak along all positive integer shortcut Collatz steps, then T_y is constant. Therefore it is not uniformly proper on binary words.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T19:20:00Z
updated: 2026-10-26T19:30:38Z
---

# theory/models_computation/weak_proper_interpretations/L5312_polynomial_projection_obstruction

[[theory/models_computation/weak_proper_interpretations/_index|..]]

***

## Proof

The actual path

    9 -> 14 -> 7 -> 11 -> 17

has endpoint words fft and ffft. Weakness implies

    T_y(F^2(0,0)) >= T_y(F^3(0,0)).

For the first F these states are (2,1) and (3,5). For the second they
are (1,2) and (2,4). Each coordinate is positive and strictly increases.
Every nonconstant monomial with positive coefficient therefore strictly
increases. A polynomial with nonnegative coefficients can satisfy the
inequality only when it is constant. Then every nonempty pure-t word
has that constant readout, excluding properness, regardless of T_x.

The first architecture otherwise has an elementary properness mechanism:
if T maps the nonnegative quadrant into itself and T_y>=y+1 there, any
two-letter block containing t raises y by at least one, while ff does
so because the second f sees x>=1. This yields y>=floor(|w|/2). The
weakness comparison above defeats precisely that proposed repair.

This theorem does not exclude other even maps, signed polynomial
coefficients on a proved invariant domain, or different terminal readouts.


## Standing and verification

Author-recorded proof, tier 0. No independent whole-statement verification is claimed.

Check the argument below and its stated boundary hypotheses. No computation is a premise.

## Roadmap

The stated result has no remaining mathematical gap. The construction of a
finite weak proper value remains open in the
[[research/models_computation/weak_proper_interpretations/_index|whole-target sketch]].
