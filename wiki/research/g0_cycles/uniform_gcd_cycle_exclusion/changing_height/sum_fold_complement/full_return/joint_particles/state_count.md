---
name: research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/joint_particles/state_count
desc: "Exact relaxed particle-state capacities and the missing complete-source occupancy theorem."
tags: []
sources: []
created: 2026-10-28T05:30:00Z
updated: 2026-10-28T05:30:00Z
---

# research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/joint_particles/state_count

***

## A sufficient counting test and its exact capacity

Use L10203's positive particle coordinates. For a post-flip class fix
$\nu=v_2(P)$, $r=v_3(Q)$ and a dyadic scale $2^j\le P<2^{j+1}$.
The closed-source band is

$$YP<XQ,\qquad YQ<XP,\qquad X=2^a,\quad Y=3^t.$$

Count the integral lattice points in this band with exact $\nu,r$,
$Q$ odd and $Q\equiv-BP\pmod\Delta$. This is a relaxed superset:
it imposes neither $\gcd(P,\Delta)=1$ nor future itinerary. It can
support a sufficient pigeonhole argument only if a separate theorem
forces more visits in a class than this capacity (or proves a smaller
covered set). No such occupancy theorem is available here.

For $b=3^r$ let $c_b\equiv-Bb^{-1}\pmod\Delta$. Odd $Q$
divisible by $b$ and satisfying the congruence have the form

$$Q=bc_bP+b\Delta+2b\Delta h.$$

Strict band inequalities give upper and lower integer floors

$$
\left\lfloor\frac{(X-Ybc_b)P-Yb\Delta-1}{2Yb\Delta}\right\rfloor,
\qquad
\left\lfloor\frac{(Y-Xbc_b)P-Xb\Delta}{2Xb\Delta}\right\rfloor.
$$

Sum their difference over $P=2^\nu(2s+1)$ in the bin, then subtract
the same count with $b=3^{r+1}$ to enforce exact ternary valuation.
Euclidean floor summation is logarithmic in the coefficients; no huge
lattice is enumerated. The checker compares the routine against small
brute-force counts, including signed floor coefficients.

## Complete-source first tests

The exact word recipes and original forcings are those of L10205.

| Complete source | Half clocks | Physical $(\delta,d)$ | Largest bin population | Population/capacity in every bin |
| --- | --- | --- | ---: | --- |
| L2373 word with its original 21 flags | $(652,1034)$ | $(17,1)$ | 3 | $\le2^{-2454}$ |
| L2379 mask183 with transported flags | $(652,1034)$ | $(17,5)$ | 3 | $\le2^{-2453}$ |
| H8 mixed control | $(22,140)$ | $(1,5)$ | 1 | $\le2^{-443}$ |

These are exact integer comparisons. Every particle and bin capacity is
rebuilt by the evidence. The additive constants are $f\Delta$, with
1542, 1545 and 210 bits, respectively. Their physical denominators
cannot replace those of a forcing-one normalized rational control.
The first two controls have $Q/(f\Delta)$ approximately in
$[43.15,5417.59]$ and $[41.38,5194.49]$; thus the low-ratio H8 example
is not the only tested regime. None is an actual forcing-one supplier.

The count does not refute concentration on E_min. The missing input is
an actual-source population lower bound or a smaller arithmetic state
set with proved coverage. Flip spacing supplies a population upper
bound, which points in the wrong direction. The harmonic identity gives
$Q_{\min}/\Delta<t/(6\lambda)$ at unit forcing, not occupancy in a
common tag or scale. No new use of a logarithmic-form theorem is made.

## Local domain checks

The H40 contracting and expanding ordinary terminal prefixes have
$\Delta=(2^{80}-1)/3$, $\delta=2^{40}+1$ and $d=(2^{40}-1)/3$.
Their flagged rows have only one visible flip, with post-flip tags
$(41,5)$ and $(46,69)$ respectively. They cannot supply a multi-event
concentration test. The positive-provisional-mean H40 escape has
negative $Q$ at some phases despite positive ordinary inverse phases;
it fails the positive-particle closed-source band.

The generic H37 prefix at $d=616318177$ loses a factor of 3 from its
sum denominator, from 137438953473 to 45812984491. It does not satisfy
the full-source prime-to-three premise. The L2015 family is the
appropriate fixed-denominator local test: $(\delta,d)=(1777,616318177)$
at every phase, and parameters $0,1,19$ give post-flip tags
$(40,2),(38,2),(38,2)$ and incoming valuations $78,76,76$.
No closure is asserted in any of these finite prefixes.

The H49 one-exceptional-letter certificate checks 507 core pairs,
removes 490 by size, and checks 1067 cylinders with zero events. It
contains no ordinary particle trajectory or event population to count.
The six actual-height common-reset losses are
542, 37278, 2388382, 152859038, 9782981022 and 626110787998.
The H31 modular guards are $(1,2147483647)$ and it remains outside the
sum guard. These comparisons retain the scopes of their original
ordinary-phase and valuation evidence.

The fixed-denominator two-flip ray of
[[theory/g0_cycles/L10204_fixed_denominator_two_flip_ray/_index|L10204]]
supplies a stronger local test, with fixed tags and a positive band but
vanishing local mass. The missing hypothesis there is complete closure,
not merely another local inverse phase. No bound on all source-dependent
potentials or all arithmetic concentration arguments is inferred.
