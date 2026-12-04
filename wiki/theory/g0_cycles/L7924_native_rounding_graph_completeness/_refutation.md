---
name: theory/g0_cycles/L7924_native_rounding_graph_completeness/_refutation
desc: "A source-built whole-phase rounding graph can close without reaching any of nine available native half targets."
tags: []
sources: []
created: 2026-10-28T07:38:31Z
updated: 2026-10-28T07:38:31Z
---

# theory/g0_cycles/L7924_native_rounding_graph_completeness/_refutation

***

The source word is
$(3,2,1,4,1,1,1,1,6,1,2,3,1,1,1,1,3,1)$ at
$d=83066005=19\cdot4371895$. Direct cyclic reconstruction verifies all
positive ordinary source edges, primitive ranks $(18,34)$ and changing
absolute half-height. Its normalized exponents are
$(3,2,1,4,1,1,1,1,3)$, with $D=111389$ and $M=150755$.

Since $\gcd(19,D)=1$, scaling the original ordinary source by $19$
preserves native target membership word by word. Complete enumeration of
the $\binom{16}{8}=12870$ positive nine-letter words of total $17$
gives exactly nine targets. A separately reconstructed witness, obtained by
the common-sweep repair, has $q=(4,2,1,2,0,0,1,1,3)$,
$v=(1,1,2,2,1,2,1,3,4)$ and $N(q)=676016$. Its full row and source
charge are retained in the
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/correlated_rounding/whole_phase|constructive account]].

Starting from every prescribed baseline seed, exact traversal exhausts
$3163$ distinct canonical states. Every generated successor belongs to
that exhausted set, and $dN(q)\not\equiv0\pmod D$ at every state.
The evidence reconstructs this closure with a second traversal implementation;
neither success logs nor a guard are used as a negative certificate.
Thus the source satisfies the antecedent and the baseline graph fails the
conclusion. This is a refutation of the stated forcing-general proposition.
Its $d=1$ specialization and the unrestricted supplier remain open.
