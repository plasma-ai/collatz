---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/source_shadow/seam_lattice
desc: "The denominator lattice gives a conditional exclusion but leaves outside-bound residue location and the true unit zero seam open."
tags: []
sources: []
created: 2026-10-28T01:50:00Z
updated: 2026-10-28T01:50:00Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/source_shadow/seam_lattice

***

[[theory/g0_cycles/L7921_source_denominator_seam_lattice/_index|The source denominator lattice]]
retains the exact seam quantum delta=2L(M/d)z and the reversal interval
between -q/(2B) and q/(4*3^t*L), where q=X-LY is the native signed
gap. The unit starts require z=-X B^(-1) modulo d.

For d>1 and |q|<=4*3^t*L this excludes reversal. Every positive-H
cut of the seven D-full controls satisfies that bound: respectively
3,8,11,20,26,39,62 cuts, 169 total. All 559 positive-height cuts of
the large ordinary-sum control also satisfy it. These controls therefore
do not test the remaining outside-bound residue question.

An actual ordinary unit finite pair does lie outside the bound:

    t=17, a=27, H=1, x=459, y=243, x_t=233, y_t=479.

Its returned sum is 945, delta=-20 and k=-7. Its associated rational
exchanged source has d=M=263357891, native gap q=-1741953937
and lift z=-5. The reversal interval is

    (-1741953937/1033121304, 1741953937/1073741824).

Thus |q|/(4*3^t*L)>1, but its required residue still falls outside the
interval. It is nonreversing. The eight retained (5,8) finite pairs lie
inside the conditional bound. Neither observation proves a general
residue-location theorem.

## First test of nonzero near-cycle defects

Write delta=2L*j, with j a nonzero integer. The returned-sum equation
is equivalent to x_t=y+2j and y_t=x-2L*j. A reversing pair would satisfy

    T^t(T^t(x)-2j)=x-2^(H+1)*j,
    E_t(x)-E_t(T^t(x)-2j)=2H,
    |x-2^H*T^t(x)|>2^(H+1)*|j|.

For odd x in 3,...,1000001, j in -8,...,-1,1,...,8, and
t in {5,17,29,41,63,101,147}, retaining both paths only when all
their values exceed one, the exact test visits 16102150 paired paths.
It finds thirteen returned seams: four at t=5 and nine at t=17,
none reversing. Every hit is replayed using arbitrary-precision integers.
The compiled discovery leg checks overflow; H>=63 cannot solve its
machine-integer seam equation since |x-y_t|<2^64 but
2^(H+1)|j|>=2^64. No further numerical cutoff replaces the equation.

This is a bounded construction test, not an exclusion beyond its declared
domain. It says nothing about j=0. At d=1, z=0 is exactly the closed
ordinary source and remains permitted by the lattice formula. That case
cannot be removed by invoking the d>1 corollary.

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/source_shadow/evidence/_index|the exact source-shadow evidence]] reruns the finite test and the ordinary witness calculations.
L7906 remains open at residue location outside the conditional bound and
at the genuine unit zero-seam case; it is kept separate from endpoint
selection.
