---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/source_shadow/dyadic_selection
desc: "A simultaneous source-quotient construction has explicit changed-forcing endpoints; joint unit nonemptiness remains open."
tags: []
sources: []
created: 2026-10-28T01:50:00Z
updated: 2026-10-28T01:50:00Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/source_shadow/dyadic_selection

***

Use the coupled profile of the source, its positive alpha word,
D, and the complete canonical target caps C from
[[theory/g0_cycles/L7914_complete_canonical_target_envelope/_index|the extreme-word envelope]].
For source forcing d_s, put S*=d_s S and V*_i=d_s(-1)^i U_i.
Both are actual ordinary source rows. Target forcing f is specified
separately. All candidates below are built before a target list is supplied.

The raw rule chooses

    R_i=(S*_i+kappa_i)/2,
    kappa_i=(V*_i mod 2^b)+j*2^b, b>=1, |j|<=J,
    1<=R_i<=C_i.

For each first value, propagate the literal row equation

    R_(i+1)=(3R_i+f*2^nu_2(R_i))/2^alpha_i.

Retain only integer edges in the phase candidate sets, full return,
canonical min nu_2(R_i)=0, positive target exponents and the full D charge.
The finite tests J=0,1,2,4,8,16,32,64 return no target even in the
inhabited forcing-5063 and forcing-2617 cells. The local unit pair
(25,3,H=3) gives S=(49,39), V=(1,1), rounded R=(25,20), whose
forcing is 5 rather than a power of two. It is an ordinary local
counterexample, not a closed unit source.

## Repair using every forcing residue class

Let g=gcd(f,D). Enumerate the full modular kernel by

    eta_0=(f/g)*sigma, 0<=sigma<g,
    eta_(i+1)=3*2^(-alpha_i)*eta_i modulo f.

Set B_i=(S*_i+V*_i)/2 and W_i=floor((B_i-eta_i)/f). Choose instead

    R_i=eta_i+f*((W_i mod 2^b)+j*2^b), b>=0, |j|<=J,
    1<=R_i<=C_i.

Then use the same literal propagation and full cyclic checks. The complete
kernel classes come from
[[theory/g0_cycles/L7917_cyclic_correction_compatibility/_index|the cyclic correction cokernel]].
The actual source correction is R-d_s P, whose seam increment is d_s U_0;
its weighted forcing includes the term -2^a*d_s U_0. No source seam is
discarded when f changes.

There are finitely many distinct candidates to test at fixed J. For b
larger than the bit length of |W_i| plus the allowable quotient range,
a positive W_i gives remainder W_i and a negative W_i gives W_i+2^b.
Only j=0 or j=-1 can then remain bounded, duplicating an earlier value.
The analogous bound is used for the raw family. Thus the finite bit cap
does not truncate an upper target carry.

The least successful radii in this family are exactly 7 at forcing 5063
and 6 at forcing 2617. The diagnosis enumerates the complete 14 and 504
canonical target rows, scores their least possible |j| phasewise, and then
independently runs the source-built constructor at the minimum radius.
Representative accepted rows are:

| source forcing | q | positive target word | N | N modulo D |
|---|---|---|---|---|
| 5063 | (0,2,2,1,1,3,2) | (3,1,1,1,3,2,1) | 8993 | 1357 |
| 2617 | (1,0,0,1,0,1,1,1,0) | (2,1,2,1,2,2,1,2,2) | 129130 | 11365 |

Their ordinary rows are respectively

    (23851,38308,67588,55754,88694,138104,56852),
    (25826,10339,16817,26534,21209,33122,26150,41842,16345).

Every phase lies within the complete envelope. All literal equations,
ordinary odd cores and source seam corrections are checked. Primitive
target periods are (7,12) and (9,15), strictly below source periods
(14,24) and (18,30). Full integrality holds at the displayed forcing;
the nonzero unit residues show why simply setting f=1 fails.

## Exact remaining gap

The constructor supplies endpoints without assuming them, which repairs the
logical limitation of a path drawn to a preselected target. It does not
prove that any candidate is accepted for a joint ordinary unit source.
Allowing J to fill the complete envelope recovers a general finite solver;
that alone is no existence theorem. The missing link is a joint-source
arithmetic argument forcing a legal closed row, not a path to one already
known to exist. [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/source_shadow/evidence/_index|the exact source-shadow evidence]] checks every claimed finite coverage result.
