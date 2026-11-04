---
name: conway_1987_fractran
title: "Conway (1987): FRACTRAN"
desc: |
  Effective universal computation by finite ordered lists of positive
  fractions. Sections 6--8 supply prescribed-input halting undecidability;
  Section 10 supplies the monotone-program transformation and bit reader.
tags:
- collatz_computation
sources: []
license: reserved
created: 2026-11-04T00:00:00Z
updated: 2026-11-04T01:47:42Z
---

# Conway (1987): FRACTRAN

[[_index|..]]

***

J. H. Conway, *FRACTRAN: A Simple Universal Programming Language for
Arithmetic*, in T. M. Cover and B. Gopinath (eds.), *Open Problems in
Communication and Computation*, Springer (1987), 4--26.
[Publisher and DOI](https://link.springer.com/chapter/10.1007/978-1-4612-4808-8_2);
[23-page scan](https://www.cs.unc.edu/~stotts/COMP210-s23/madMath/Conway87.pdf).
The publisher records copyright Springer-Verlag New York, 1987. No
redistribution permission is established, so no PDF is retained.

A program repeatedly applies its first fraction giving an integer result,
and halts if none applies. Sections 6--8, printed pages 11--17, encode
register computation and control states, yielding effective universality of
finite ordered fraction lists on positive integer inputs. The
[[../wiki/research/models_computation/ct_finite_orbits/fixed_generators|twelve-generator
orbit reduction]] imports the consequent prescribed-input halting
undecidability. Its nine-branch interpreter is proved separately.

Section 10, starting on page 20, makes fraction values increasing in program
order by inserting a fresh-prime clearing instruction. Its arithmetic bit
reader motivates the consuming interpreter; the reduction proves its own
modified scan, reset and positivity invariants.

**Read scope.** Sections 6--8 and the monotonicity argument in Section 10
were read as text; printed pages 14, 15 and 20 were also inspected visually.
The imported universality theorem is an explicit external premise. The
source's full universal program has not been independently reconstructed here.
