---
name: research/g0_cycles/nonaffine_words/source_selection/continuation/returns
desc: "Signed prefix returns pass an exact rank test while the mechanical minimizer exposes the denominator obstruction."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# research/g0_cycles/nonaffine_words/source_selection/continuation/returns

***

The exact consumer is [[theory/g0_cycles/L13129_literal_power_prefix_return/_index|L13129]]. Its power condition is checked for
every prefix t, with all output clocks positive, the same full D, and
literal forcing unchanged. A smaller initial state is never substituted
for a smaller original primitive (K,maximum).

Complete sparse tests range over primitive rotation classes in {1,2}
through length 12 and {1,2,3} through length 8, subject to
3^K<2^A<4^K. These overlapping domains contain 620 entries. The
binary domain gives 2532 new (1,1,-1) target presentations and 12
source presentations, with no strict original-rank gain. The ternary
domain gives 369 new presentations of that form, also without strict
gain. Convex (2,1)/3 mixing gives 220 strict presentations on 23
ternary classes. Two-phase signed (3,-1)/2 mixing gives 80 presentations
on 15 classes and increases maximum. These are finite counts, not
universal theorems about signed triples.

For example, (1,2,2) at forcing five has maximum 37, whereas the
closing target (1,3,1) has maximum 49. A six-phase signed repair
succeeds on (1,1,2,2,2,2), at unchanged forcing 59, reducing maximum
571 to 559. All transported weights are retained in the replay, with
maximum rational coefficient norm 15 and denominators at most two.

An exact rational linear solve tests every positive target necklace in
three complete fixed-count cells:

| source | counts | target necklaces | strict admitted targets |
| --- | --- | ---: | ---: |
| (1,1,2,2,2,2) | (6,10) | 22 | 1 |
| (1,2,2) | (3,5) | 2 | 0 |
| (1,1,1,2,2,2,2,2) | (8,13) | 99 | 29 |

The last prefix matrix has full rational rank eight; displayed solutions
for the strict targets have denominators 151 or 302, coprime to D=1631.
Solutions, coefficient sums and complete carries are recomputed, not
loaded from success output. Free variables are set to zero; denominator
minimality is not claimed. An arbitrary full-rank matrix inverse does
not preserve source admission: [[theory/g0_cycles/L13130_fixed_count_mechanical_minimax/_index|L13130]] gives an exact obstruction
at the mechanical minimizer, whose conductor must divide any such
representation denominator at an ordinary source.

The surviving next question is source-conditioned selection of another
power-prefix vector, with a unit denominator (or separately proved
initial integrality), positive clocks and full original-rank gain. Its
first tests are the successful six-phase return, the admitted-target
count cells and the native mechanical minimax input. Passing them does
not prove coverage; they distinguish a live repair from the failed convex
and two-phase mechanisms. Asynchronous constructions fall outside the
convex obstruction, but no asynchronous supplier is proved here.

Controls retain 3x-1 through 5 and 17 and 5x+1 through 13 and 17.
The latter pair actually exhibits a legitimate convex descent from
maximum 83 to 43. L11675's native G=5 word has 14 admitted sparse
prefix presentations, none strict, all at forcing 3517739852003.
