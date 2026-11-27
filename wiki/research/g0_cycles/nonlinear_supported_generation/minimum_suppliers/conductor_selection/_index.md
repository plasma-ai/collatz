---
name: research/g0_cycles/nonlinear_supported_generation/minimum_suppliers/conductor_selection
desc: "Free transfer reach, sharp nonlinear conductor lifts, and signed-prefix payment for a least-minimum cycle argument."
tags: []
sources: []
created: "2026-10-29T13:26:56Z"
updated: 2026-10-29T13:44:39Z
---

# research/g0_cycles/nonlinear_supported_generation/minimum_suppliers/conductor_selection

[[research/g0_cycles/nonlinear_supported_generation/minimum_suppliers/_index|..]]

[[research/g0_cycles/nonlinear_supported_generation/minimum_suppliers/conductor_selection/binary_selection|binary_selection]]: Full cancellation fibers, uniform real dip, exact monotone obstruction, and a literal signed-prefix repair.

[[research/g0_cycles/nonlinear_supported_generation/minimum_suppliers/conductor_selection/evidence/_index|evidence/]]: Exact arithmetic for transfer reach, polynomial lifts, binary charge selection and native controls.

[[research/g0_cycles/nonlinear_supported_generation/minimum_suppliers/conductor_selection/nonlinear_lifts|nonlinear_lifts]]: A literal degree-25 lift escapes an affine minimum, while ordinary forcing and frozen support remain open.

[[research/g0_cycles/nonlinear_supported_generation/minimum_suppliers/conductor_selection/transfer_limits|transfer_limits]]: Numerator congruences pay an extra denominator; source integrality and support alone do not.

***

Write T_a(x)=(3x+1)/2^a for a positive integer letter. For a word w
of length N and sum A, write T_w(x)=(3^N x+C_w)/2^A,
D_w=2^A-3^N and q_w=C_w/D_w. A positive cyclic word has D_w>0.
Its reduced denominator is coprime to 6. Put R=Z[1/6].

The target is [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526,
no nontrivial positive ordinary shortcut-Collatz cycle]]. All results here are
author-recorded. Ordinary source-forced selection remains open.

Three exact statements isolate what transfers can supply:

- [[theory/g0_cycles/nonlinear_supported_generation/L12423_affine_denominator_reach/_index|L12423 classifies affine denominator reach and the correct signed-unit coset]].
- [[theory/g0_cycles/nonlinear_supported_generation/L12424_sharp_polynomial_conductor/_index|L12424 makes the polynomial degree/conductor bound sharp]].
- [[theory/g0_cycles/nonlinear_supported_generation/L12425_block_dip_conductor_charge/_index|L12425 supplies a uniform strict dip with one explicit full-conductor charge]].

The [payment limits](transfer_limits.md), [literal nonlinear lift](nonlinear_lifts.md)
and [binary signed-prefix construction](binary_selection.md) state the failed
extensions, exact witnesses, and remaining arithmetic input. The
[[../library/lagarias_1990_rational_cycles/_index|published rational-cycle formulation]]
provides context, not ordinary divisibility.

## End-to-end argument

Write T_w(x)=(3^N x+C_w)/2^A, D_w=2^A-3^N and q_w=C_w/D_w for positive
letters, and d_w for the reduced denominator of q_w.

S1. Assume a nontrivial positive ordinary cycle and fix rho=A/N. Then
log2(3)<rho<2. The product identity implies 2^rho<=3+1/m, strictly for a
nonconstant cycle. There are finitely many ordinary cycles of this ratio:
each is determined by its odd minimum m<1/(2^rho-3). Choose a least-minimum
one c*. **Proved.** If constant rational cycles are included, use <= instead
of < at the minimum bound; finiteness remains valid.

S2. A positive-letter target at the same ratio has positive fixed point and
cannot be the unit cycle. A closed free affine or polynomial intertwiner sends
an ordinary source fixed point into Z[1/6]. The target fixed-point denominator
is coprime to 6, so it is integral. Every rotation is integral by comparing its
power-of-two denominator with its odd denominator, and then odd by applying
the next letter. All valuations are therefore literal. **Proved.** Paid maps
need [full numerator payment](transfer_limits.md) and its additional congruences.

S3. L9130-L9132 and L12422 are **proved on their stated restricted source
languages**, at recorded author scope. No independent whole-statement review
or standing increase is asserted here. Their targets need not remain in the
source language.

S4. The correct consumer accepts a dip anywhere on the target cycle. The one-return-per-recurrent-phase-zero-vertex
test is sufficient for global-dip existence in a fixed graph: every positive-length
return follows a deterministic native orbit and traverses its entire
primitive cycle; every closed source-phase path visits phase zero. A different
return through the same numerical state cannot hide that orbit's minimum.
**Proved.** Counts of returned words are representative counts, not necessarily
primitive target-cycle counts. The 62/80 finite graph findings keep their finite
author scope; the other 18 are box failures, not global unavailability.

S5 / GAP A. Cover arbitrary binary sources. [binary carry selection](binary_selection.md) gives an exact
unbounded conditional constructor and a first-tested full-cancellation
minimization conjecture. **Open** at proving that a binary source minimum
cannot attain the least literal carry in its cancellation fiber. The finite
test does not address a hypothetical ordinary fiber G=D.

S6 / GAP B. Cover sources with a letter at least 3. Native13 and the new
degree-25 lift demonstrate accepted mechanisms. **Open** at forcing a dip
from an arbitrary ordinary nonbinary least-minimum source. No all-word native
cover is claimed.

S7 / GAP R. Exclude ordinary members of the supplier residual. **Open.**
The affine residual obstruction is valid; paying every prime of D
is not the only viable design. Denominator information may enter the choice
of a free map, or be incorporated in a supplier. Nonlinear free maps have a
different native denominator reach. No residual exclusion is proved here.

S8 / GAP C. For c*, a supplier gives a smaller ordinary target or a residual
exclusion rules c* out. **Open**, equivalent to L526 by the consumer and
vacuity. No strict K classification or referee confirmation is asserted.

S9 / GAP M. The separate paid complete-maximum consumer needs source-forced
joins, actual payment and every interior peak bound. **Open and not used.**

S10 / GAP S. Original supported primitive-rank descent needs every target
prime paid on the frozen source and strict original primitive-rank descent.
**Open and not used.** A minimum dip cannot substitute for rank; the new
nonlinear example has an explicit new-prime failure below.

## Finite potentials and accepted graph returns

The same finite ratio class permits any real-valued strict descent potential.
For example, the negative primitive period accepts a strict primitive-period
increase. Two incompatible directions cannot be combined without a proved
ordering: minima and periods can both decrease. The least-minimum potential
remains the construction used here.

In a graph conditioned on one actual cyclic source, one closed return from
each recurrent phase-zero vertex suffices to detect existence of a global dip.
The numerical native dynamics is deterministic. Every return traverses an
entire primitive target orbit, and every closed source-phase path visits phase
zero. A different return through the same numerical state cannot conceal a
different orbit minimum. Returned words are representatives, not necessarily
distinct primitive cycles.

The exact 80 source triples are retained in the evidence. The graph uses
slopes 3^i*2^j with -2<=i<=2 and -12<=j<=4, translations M/L in [-128,128]
where L=2^12*3^2, and local length and exponent-sum charge at most 2 in
absolute value. Every edge is checked against the actual next source block.
There are 62 sources with a global dip and 15 with a primitive-period increase;
every period-increase success is also a global-dip success. The remaining 18
are failures of the declared finite boxes. No universal nonavailability follows.

## Controls and open-problem direction

Full Collatz implies L526, and the universal ordinary least-minimum availability
in GAP C is equivalent to L526 by the consumer and vacuity. No converse to
full Collatz or strictly weaker keystone classification is asserted. The
stronger native binary conjecture is a construction problem, not a replacement
win and not asserted to follow from Collatz.

Native3x-1 through 5 and 17 and the corresponding negative3x+1 cycles fail the
positive-source, positive-D hypotheses. For 5x+1, a binary word has
2^A-5^N<0, so this binary construction does not exclude its retained 13 and 17
cycles. Positive1 is the excluded all-two constant word. No L7856/L7858
counting premise is imported. Frozen support, nonnegative occupation in the
original rows, and original primitive-rank descent remain separate obligations.
