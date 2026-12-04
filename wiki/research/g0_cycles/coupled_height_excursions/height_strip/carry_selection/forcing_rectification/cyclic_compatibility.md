---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/cyclic_compatibility
desc: "Exact integer compatibility and positive packet repairs leave legal unit power selection open."
tags: []
sources: []
created: 2026-10-27T20:00:00Z
updated: 2026-10-27T20:00:00Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/cyclic_compatibility

***

The unresolved step is to select a legal canonical q with D|N(q) from
both modes of one closed ordinary literal unit source. The
[[theory/g0_cycles/L7917_cyclic_correction_compatibility/_index|cyclic compatibility theorem]] supplies an exact criterion
and conditional paths, not this selection. The
[[theory/g0_cycles/L7918_one_factor_source_controls/_index|one-factor controls]] prevent substituting either mode
alone. A fixed target cell does not prohibit source-dependent construction.

## Source encoding and literal selection

For the source use alpha,h,ell,r,H,P,Q,S,U as in
[[theory/g0_cycles/L7900_cyclic_unit_rectification_identity/_index|the cyclic identity]].
Put c_i=3^(t-1-i)2^A_i and N(q)=sum c_i2^q_i. Then

    D S_0=N(0)+N(H),
    M U_0=sum sign(h_i)c_i(2^H_i-1).

The converse word e_i=alpha_i+ell_(i+1)-ell_i is valid only if ALL its
2t exponents are positive, including the seam. Positive alpha and
antiperiodic h alone do not ensure this: alpha=(1,1,3),
h=(2,0,0,-2,0,0) give e=(1,1,5,-1,1,3). In the H=0 slice the word is
a doubled alpha; allowing all target words requires alpha to vary too.

A canonical q has min q=0 and v_i=alpha_i+q_next-q_i>=1. Its full
ordinary condition is D|d N(q). Full-D divisibility and positive v give
ordinary odd cores and strict original-rank decrease at source dimensions
(2t,2a). They cannot be replaced by ordinary R alone.

Fixing all target forcings to d except edge i, where it is d z, gives

    z=1-c_i^(-1)N(0) (mod D/gcd(d,D)).

Positive lifts solve the cyclic INTEGER equations. On the forcing-59
frame alpha=(2,1,2), the three residues modulo 5 are 0,4,3. No power of
two has residue 0. The least powers at the other two edges have exponents
2,3, beyond their legal single-height bounds 0,1. They give integral
rows (13,10,17),(17,13,20), but negative target exponents and half-integer
cores. At forcing 2741, only edges 2,7 have the desired residues in the
complete doubling subgroup modulo 111389; the least exponents 21275,19713
are illegal. Seed-dependent lifts do not remove this literal obstruction.

Simultaneous height changes repair some inhabited changed-forcing cases.
The 14 canonical targets at 5063 have minimum positive-height support
four; hence rules allowing at most three active heights are incomplete
even there. The target q=(1,1,1,0,0,0,1) has N=5014 and R_0=13298 at
5063; N mod 83=34 prevents unit specialization. At 2617 there are 504
targets; q_7=1 alone works, with R_0=19733 and both internal endpoints
retained in its nonzero signed charge. The four tested unit half cells
are empty; they are controls, not counterexamples to the full unit supplier.

## Proper-support packets and repairs

Write B=d S and g=gcd(d,D). Its modular row class is
sigma_B=(F/(D/g)) mod g, F=N(0)+N(H). A target has class
tau=(N(q)/(D/g)) mod g. By L7917, operations fixing even one coordinate
and preserving forcing divisibility by d cannot change this class.

At 5063 the source class is 16 modulo 83. The 14 canonical targets have
classes 28:2,34:2,42:1,47:1,52:1,59:2,63:1,65:1,67:2,78:1.
None is 16. Thus this particular local surgery rule fails in an inhabited
cell. All 14 are repaired by allowing a dyadic target rescaling.
For q=(0,0,2,2,2,4,2), N=10511, tau=42 and 2^5*tau=16 modulo 83.
The target row is (27877,44347,69052,56852,95404,153232,67588).
A common scaling by 4 gives the positive path of 12580 moves in L7917.
Normalizing its endpoint recovers the canonical target; intermediate rows
can exceed the canonical envelope. N mod D=966 still excludes unit forcing.

At 2617 the source class is 437. Of the 504 targets, one shares the class,
297 reach it by doubling, and 207 do not. The simultaneous kernel jump
in L7917 repairs all 207 conditionally on the desired target. For example,
q=(3,3,4,4,3,3,2,2,0), N=719560 and tau=2594 use
eta=(1720,645,2276,797,1252,1878,100,150,2019).
The seed 2B+eta has normalized forcing (6,7,4,19,10,8,6,12,3).
A common factor 8 gives a checked 352-move positive path to the scaled
target. The same-class target N=198460 has a 792-move path. Both fail
the full unit D divisor. These constructions require an endpoint; they
do not produce one from unit source integrality.

Inside the original unit envelope C=(12,9,15) for alpha=(2,1,2),
the complete positive integer forcing cone has only three rows:

| R | L R | failure |
|---|---|---|
| (9,7,11) | (1,1,3) | last forcing is not a power |
| (10,8,13) | (2,2,1) | v=(2,0,3), cores (5,4,13) |
| (11,9,14) | (3,1,2) | first forcing is not a power |

For completeness, 5R_0>=29 forces R_0>=6. For R_0=6,...,12 impose
R_1>=ceil((3R_0+1)/4), R_2>=ceil((3R_1+1)/2),
R_2<=floor((4R_0-1)/3), R_1<=9. Only the displayed rows remain.
Every pair differs at every coordinate. Thus proper-support updates
cannot move among them; simultaneous changes repair isolation but still
give no legal target. This ordinary-S control has nonordinary unit U.
It does not refute the same-source ordinary-unit construction.

## Negative multiplier and exact logical scope

An integral periodic equation 2^v_i y_next=-3y_i+f_i, with v_i>=1 and
|f_i|<3|y_i| at every edge, alternates signs and has even period. With
literal f_i=+1 or -1, a zero coordinate is impossible by integrality,
so every odd-period literal negative-multiplier cell is empty. This
does not apply to the source forcing of magnitude 2^H-1: it need not
be dominated by 3|U|. The finite signed-word checks illustrate the
general sign proof; they are not its warrant.

Write Src(t,a) for primitive positive ordinary unit sources of period 2t,
exponent total 2a and nonconstant absolute half-height, with t odd and C(t,a)
for the half targets. The supplier says Src nonempty implies C nonempty.
It is source exclusion ON EMPTY HALF CELLS. Equivalence to exclusion
of all sources would additionally require every half cell empty, which
is not proved. No whole-pillar equivalence or weaker-keystone grading is
claimed. The original primitive source, positivity and exact literal
forcing remain essential; the named negative, 3x-1 and 5x+1 controls
without that antecedent are scope checks only.

## Evidence and remaining step

The [[theory/g0_cycles/L7917_cyclic_correction_compatibility/evidence/_index|compatibility evidence]] checks all stated
targets, completions, block endpoints, signed charges, ordinary cores,
original ranks, mirror controls, and positive path vertices. The
[[theory/g0_cycles/L7918_one_factor_source_controls/evidence/_index|factor matcher]] regenerates its complete table.
The general arguments are author-recorded, tier 0. L7902 and L7906 remain
open. The remaining input is a source-conditioned choice of legal powers
in the zero class modulo full D, using both closed ordinary unit modes.
Integer reachability, a nonempty block interval and the sum mode alone
do not provide that choice. Unit seam residue location is a separate gap.
