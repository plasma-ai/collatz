---
name: research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/literal_windows
desc: A refuted rational supplier leaves the ordinary least-cycle problem; an anchored-block capacity cut gives a restricted exclusion.
tags: []
sources: []
created: 2026-10-28T11:45:01Z
updated: 2026-10-29T15:31:11Z
---

# research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/literal_windows

[[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/_index|..]]

[[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/literal_windows/carries|carries]]: Exact signed overlapping-window carries expose the missing compatibility beyond local ranges, returns and cyclic excursions.

[[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/literal_windows/compatibility|compatibility]]: Deep windows share an ordinary path; a many-dip rational cycle refutes simultaneous source costs and motivates injective occupancy.

[[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/literal_windows/constructions|constructions]]: Product aggregation fails, while exact record-preserving source placement leaves incompatibility in the middle windows.

[[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/literal_windows/evidence/_index|evidence/]]: Exact replay of literal-window counterexamples, source-placement words, signed carries, controls and finite residue domains.

[[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/literal_windows/injective_tests|injective_tests]]: Anchored-block capacity, an exact one-excursion obstruction and the limit of relative-slack transport.

***

The target is exclusion of nontrivial positive integer unit cycles.
This construction conditions each threshold cost on the complete actual
outgoing word, rather than only its ascent lengths. Its rational-domain
strict inequality is refuted. All proved or refuted claims here have author
standing only; finite tests are not uniform cycle exclusions.

## Source cost and the route to the target

For a window $V$ of length $t$, let $F$ be its exponent sum and $N(V)$
its affine numerator, so $2^F y_{\rm end}=3^t y_{\rm start}+N(V)$.
Define its least positive residue

$$
r(V)=[(2^F-N(V))3^{-t}]_{2^{F+1}}.
$$

This is the least positive ordinary source following exactly $V$.
To see necessity, the endpoint is odd, giving the stated congruence.
For sufficiency, backward parity through the affine rows shows that a
source in this class gives odd integers at every prescribed intermediate
vertex; forward positivity holds for a positive source. Consequently
the ordinary sources are exactly $r(V)+j2^{F+1}$, $j\ge0$.

For a simple rational unit cycle above one put $\rho=3^K/2^E<1$,
$H=K/[3(1-\rho)]$ and $t=\lceil\log_2 H\rceil+1$. For its cyclic
windows $V_i$ define $B_t=\max_i(r(V_i)-y_i)$. The actual shared
positive integer cycle would satisfy $B_t\le0$.
[[theory/g0_cycles/L10323_literal_window_cost/_index|L10323 is refuted by a simple all-steep word with every cost paid]].
The intended implication would give every ordinary cycle a flat record (S),
but this rational-domain supplier is unavailable.
The [[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/_index|whole sketch]] still separately needs F:
exclude literal integer occupancy at flat records. It suffices to pair F
with [[theory/g0_cycles/L10326_least_cycle_flat_record/_index|flatness of the least ordinary cycle]], under the explicit rank
$(K,E,\min y)$. This ordinary supplier follows vacuously from the
Collatz conjecture; it is the open input pursued here. Both it and F
remain unproved, and no strict weakening of the target is claimed.

[[theory/g0_cycles/L10322_run_occupancy_surrogate/_index|L10322 refutes the run-length occupancy surrogate]]
even with rank, odd-gap and unit-product minorants. All 83 retained
witnesses fail an actual source cost at a depth between five and eight.
The height-dependent depth is outside the fixed-window hypothesis of
L2182, and the construction is not one of L2905's projected linear edge
moment functionals. Those limitations do not classify this supplier.

## Exact attempts and what they leave open

The [[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/literal_windows/carries|overlapping-window carry equations]]
retain both incidences of each shared value. Their signed telescoping sum
has no proved strict sign. An ordinary transient and three closed
auxiliary systems refute successively stronger relaxations, but the latter
omit actual window compatibility.

The [[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/literal_windows/constructions|prescribed-source and product tests]]
give an exact product counterexample and a record-preserving 3,113-letter
word. The latter protects its ordinary prefix and inverse suffix but
fails 2,772 middle window comparisons. Source placement alone does not
solve compatibility. The
[[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/literal_windows/compatibility|many-dip repair satisfies every cost but fails injective occupancy]].
Its compressed cycle has 61207850 letters and depth 38. All 202675 dip
vertices have the same singleton ordinary source class, so a proposed
ordered injective repair rejects it. That stronger rational supplier remains
an open auxiliary question. The
[[theory/g0_cycles/L10327_anchored_block_source_capacity/_index|capacity theorem]] rejects every schedule of the two retained blocks
at adaptive depths 38 through 565. Its
[[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/literal_windows/injective_tests|repair tests]] preserve the remaining ordinary gap and the failure of
relative-slack drift to provide strictness on an actual integer cycle.

[[theory/g0_cycles/L10320_three_ascent_occupancy_region/_index|L10320 proves an elementary region of the three-ascent bound]]
and [[theory/g0_cycles/L10321_abc_three_ascent_cost/_index|L10321 proves only a conditional cofinite statement under abc]].
The full R3 estimate and the all-time ordinary gain bound remain open.
A one-way conditional implication is not an abc-hardness theorem and
does not rule out unconditional arithmetic estimates.

## Flat numerator counts and controls

The finite flat-word test counts primitive compositions with every fixed
value above one and at least one flat record. For $(K,E)=(5,8),(6,10),
(7,12),(8,13),(9,15)$, the triples (words, occupied numerator residues,
largest multiplicity) are respectively $(35,12,6)$, $(120,102,3)$,
$(462,418,3)$, $(792,651,3)$ and $(2997,2745,3)$. The $(8,16)$ cell
is empty. No eligible word in these cells has numerator zero modulo
$D=2^E-3^K$. Exact uniformity fails already at $(5,8)$, where $D=13$;
this gives no uniform bound excluding residue zero. It leaves F open.

The source formula for multiplier $m$ and offset $q$ replaces $3^t$
by $m^t$ and $N$ by $qN_m$. Native windows at depths 1,2,5,13 pass on
the trivial +1 cycle, 3x-1 cycles through 5 and 17, 5x+1 cycles through
13 and 17, and offset-five/59 cycles through 187 and 217. The negative
controls have $\rho>1$; the offset-five/59 controls have native height
$qH$ and a different source lattice. Dividing by $q$ loses ordinary
integer source size. The multiplier-five controls change every affine
and residue formula. The trivial cycle contains one and is flat.

[[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/literal_windows/evidence/_index|the exact retained evidence]] retains all required word inputs and recomputes the stated
finite results. It neither assumes integrality of a rational cycle nor
uses independent copies of a shared vertex.
