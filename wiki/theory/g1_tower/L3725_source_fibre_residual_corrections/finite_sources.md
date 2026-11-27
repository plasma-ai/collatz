---
name: theory/g1_tower/L3725_source_fibre_residual_corrections/finite_sources
title: Exact source-fibre witnesses through complete returns
desc: Certified complete minima, both-path circuit repairs and full residual steps on fixed ternary sources, with signed and quinary periodic controls.
tags: []
sources: []
created: 2026-10-27T20:08:25Z
updated: 2026-10-27T20:08:25Z
---

# Exact source-fibre witnesses through complete returns

The [evidence](evidence/_index.md) replays exact coefficients for
[[theory/g1_tower/L3725_source_fibre_residual_corrections/_index|L3725]].
All numbers below describe finite complete products, not sampled
boundary norms. The tables use enclosing intervals; exact rational
values and exact minimum errors are reconstructed by the driver.
They carry author standing only.

## Full source fibres

At each cut take every monomial of the formal positive-time weight,
retain all previous directions, and quotient complete actual fibres.
The source advantage is the reference minimum minus the actual
minimum on these corresponding spaces.

| Source | Cut | Reference / actual dimension | Actual minimum interval | Source advantage interval | Last product time |
|---|---:|---:|---|---|---:|
| 9 | 11 | 287 / 268 | (17.05912911,17.05912912) | (0.48767859,0.48767860) | 24 |
| 9 | 14 | 410 / 391 | (19.75274807,19.75274808) | (0.30684942,0.30684943) | 30 |
| 27 | 20 | 593 / 585 | (24.92377795,24.92377796) | (0.15493871,0.15493872) | 42 |
| 27 | 40 | 2157 / 2149 | (39.71602202,39.71602203) | (0.05496505,0.05496506) | 82 |
| 27 | 60 | 5328 / 5301 | (59.99928323,59.99928324) | (0.08152224,0.08152225) | 122 |
| 65535 | 23 | 46 / 46 | (10.74694530,10.74694531) | zero | 48 |
| 65535 | 40 | 578 / 578 | (25.66165090,25.66165091) | zero | 82 |

The two zero advantages follow exactly from
[[theory/g1_tower/L3726_independent_block_character_norms/_index|L3726's full-rank theorem]],
not from the small numerical width of an interval containing zero.
The source-9 advantages are positive and strictly decrease across
the displayed return. Monotone accumulation is therefore false in
this growing full-fibre class.

For each transition the old trial is retained in the new space. Its
complete boundary cost D and the realized saving of the new trial
are enclosed as follows. Both terms appear in E_new=E_old+D-saving.

| Source and cuts | D interval | Realized saving interval |
|---|---|---|
| 9, 11 to 14 | (5.49008632,5.49008634) | (2.79646736,2.79646738) |
| 27, 20 to 40 | (28.20208330,28.20208333) | (13.40983922,13.40983926) |
| 27, 40 to 60 | (31.63638463,31.63638466) | (11.35312341,11.35312345) |
| 65535, 23 to 40 | (23.34061046,23.34061049) | (8.42590486,8.42590489) |

The growing energies do not refute an H1-conditioned estimate: these
ordinary finite sources are not divergent H1 examples. They do
refute omission of the boundary cost in this construction.

## Timed relations with both complete paths

The retained integer null vectors use the time and prime valuations
of X,Y and the block-start ratios. Both paths of every vector are
adjoined, and all old paths are retained.

| Source | Cut | Reference / actual dimension | Actual minimum interval | Source advantage interval | Last product time |
|---|---:|---:|---|---|---:|
| 9 | 11 | 333 / 310 | (14.88497554,14.88497555) | (0.41432983,0.41432984) | 76 |
| 9 | 14 | 476 / 452 | (16.89462780,16.89462782) | (0.23973720,0.23973721) | 91 |
| 27 | 20 | 594 / 585 | (24.92377795,24.92377796) | (0.15493871,0.15493872) | 42 |
| 27 | 40 | 2395 / 2384 | (37.78614043,37.78614045) | (0.04691541,0.04691542) | 2109 |
| 27 | 60 | 5572 / 5540 | (56.88361323,56.88361325) | (0.07205871,0.07205872) | 2129 |

At source 27, cut 20, the generator-length-four relation adds no
actual direction beyond the fibre space. Thus the existence of a new
formal circuit need not improve the actual energy. At cut 40 the
construction includes a length-240 relation and retains it at cut 60.
Its very late product rows are all charged. The largest final
minimum error is less than 7.1 times 10^(-11).

At source 27 from cut 40 to 60, the complete boundary cost lies in
(29.72269685,29.72269688), while the realized saving lies in
(10.62522405,10.62522409). At the final cut the two squared norms
are in (1.77624838,1.77624840) and (55.10736483,55.10736487).
No small multiplier norm is being substituted for their sum.

## Entire residual repairs and periodic controls

Taking the full positive-time residual beyond each displayed seed
gives explicit further corrections. These are trial energies, not
claims of optimized minima in the enlarged spaces.

| Seed | Source | Cut | Repaired complete trial energy interval |
|---|---:|---:|---|
| fibres | 9 | 11 | (15.84633527,15.84633529) |
| fibres | 9 | 14 | (18.43146190,18.43146192) |
| fibres | 27 | 20 | (22.88611695,22.88611698) |
| fibres | 65535 | 23 | (10.06518633,10.06518636) |
| fibres | 65535 | 40 | (24.08231990,24.08231994) |
| both circuit paths | 9 | 11 | (14.09749678,14.09749681) |
| both circuit paths | 9 | 14 | (16.11985431,16.11985434) |

The final two residuals have 22,655 and 46,624 monomials and
products through times 88 and 106. The driver reconstructs the
residuals, checks their exact inner-product identity, and directly
multiplies the repaired polynomials to verify each norm separately.

For the positive signed cycle starting at 5, use cuts 12 and 24;
for the positive quinary cycle starting at 13, use cuts 14 and 28.
The full-fibre spaces contain p=1-s^period. With h=Qp its complete
energy is exactly 24 at every displayed whole-period cut. Their
optimized trial energies are smaller. Thus the construction retains
the required periodic controls. None of its finite identities
provides a ternary-specific cofinal upper estimate.
