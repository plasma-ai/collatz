---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/evidence
title: Simultaneous and uniform weighted-form evidence
desc: |
  Exact interlaced cylinders, common-product coefficients and clearing,
  certified combined remainders, uniform integer rows, finite positive
  forms, Hankel defects, normal-index pairs, a positivity failure with
  its integral two-generator repair, and a saturated-plane height failure.
tags: []
sources: []
created: 2026-10-20T22:02:05Z
updated: 2026-10-20T22:02:05Z
---

# Simultaneous and uniform weighted-form evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/evidence/main.py|main.py]]: ...

***

This is author evidence for
[[theory/g2_divergence/L776_interlaced_weighted_exclusion/_index|L776's
interlaced exclusion]] and
[[theory/g2_divergence/L777_uniform_weighted_order_height/_index|L777's
uniform order/height and conditional selection package]]. It also
checks the dimension loss, failed positivity selector, and saturated-plane
height obstruction recorded
on the surrounding research pages. No independent tier is conferred.

From the repository root, run:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/evidence/main.py
```

The default is the full check; `--quick` reduces the grids below.
Expected runtime is under a minute on one thread. The driver uses
exact integers, `fractions.Fraction`, the repository's exact FLINT
rational matrices and polynomials, and `tools.Checker`. It writes
no files. Every failed obligation gives a nonzero exit, including
under `python -O`.

## Interlaced construction

Four parameter tuples `(m,p,delta,b,h)` are checked:
`(2,2,1,1,0)`, `(3,3,1,1,2)`, `(3,5,2,3,0)`, and
`(5,6,3,4,1)`. Five events from each stream are sorted and
compared with the proved interlacing order. The driver checks
exclusive cross counts, the finite endpoint identity, reduction
to the two finite series, unique spans of consecutive triples,
and a literal positive cylinder representative at every depth.
Omitting the other stream's counts must change the exact value.

At the three tuples `(m,p,delta,b)=(2,2,1,1),(3,5,2,3),(5,6,3,4)`
and `n=1,...,5`, fifteen common pairs are checked. Direct
convolution is compared with the product identity through degree
`3n+4`, including the whole vanishing window. The actual top
denominator, clearing of both numerators, combined integral norm,
odd denominator evaluation, first component valuations, combined
least valuation, later valuations, and quadratic margin are tested.

The combined evaluated remainder is independently computed modulo
`2^(V_n+8)`. Each original series is truncated only after its
term valuation reaches that precision; its later valuations
strictly increase. The denominator polynomial has 2-adically
integral coefficients, so multiplication preserves the omitted-tail
bound. The cleared remainder must have exactly valuation `V_n`.
A nonzero formal coefficient alone cannot make this check pass.

Three- and four-stream products at `n=1,2` check their zero
windows, first component valuation and exact top denominator.
The integer comparisons fixing both margin signs are checked.
This is evidence for the specific product/height obstruction,
not a test of every simultaneous construction.

## Uniform order and arithmetic interfaces

All 584 binary prefixes of lengths `3r`, `r=1,2,3`, are used
to check every normalized row entry against its rational row
factor and its actual cumulative-count bound. The all-ones
prefix at `r=1` is a control: omitting the two-power divisor
in the row factor violates the stated integer-entry bound.
The pigeonhole argument is proved in L777; this grid does not
enumerate its exponentially large coefficient boxes.

All sixteen four-macro prefixes have an explicit `r=1` integer
kernel vector, obtained from two entries of the normalized row
and their gcd. The driver checks its height, order, numerator
clearing and norm sum. It constructs a positive representative
from the literal shortcut carry, checks every individual depth,
and verifies the cleared integer form's valuation and height.
These are finite positive realizers, never asserted infinite ones.

For `m=1,2,3` and delay `v=0,...,4`, fifteen rational moment
sequences are changed at one specified coefficient to create
the first recurrence defect at `m+v`. Solving the initial
recurrence and computing the larger Hankel determinant checks
the full defect identity, including its sign and delayed case.

For the retained binary prefix and proposed anchor `z=4`, the
four levels `r=1,2,3,4` have a nonzero augmented Hankel minor.
Exact cofactor vectors check kernel membership, integral clearing,
the explicit cofactor-height bound, the equality of the evaluation
functional with the extra coefficient, its propagated row
recurrence, and existence of an escaping direction. These checks
do not claim that `z=4` realizes the prefix or that these cofactor
vectors satisfy the short forcing budget.

The shifted Hankel candidates `s=1,...,7` of the retained prefix
include four nonzero normal indices. At each the direct adjugate
construction is checked for its order, all numerator denominators,
the proved height loss, integer content removal and the nonzero
monomial determinant. The degree/order interface at `s>=5` is
checked. These finite rows do not establish an exponential bound
on primitive heights at unbounded indices.

Eight eventually periodic sources use prefixes empty or `101` and
periods `0`, `1`, `01` or `011`. Their exact geometric-tail
expressions are compared with the cumulative-weight sums modulo
`2^160`, with a valuation-certified omitted tail. Each rational
seed is negative. The general periodic exclusion is proved by
the common rational expression in both absolute values.

## Retained witnesses and controls

The asset `assets/weighted_witnesses.json` retains two exact inputs.
The interlaced input records its parameters, first eight events,
prefix length 19, both literal clocks, degree one, clearing
exponent 11, and remainder valuation 161. Its finite positive
cylinder gives a cleared integer form of valuation 163.

The second input records `eta=00101101100010`, both integral
row pairs, exact rational evaluations of the canonical pair,
norms 4676 and 28406, actual level-four budget 15943230, and
the determinant coefficient 42144 at order 15. The checker
rebuilds the formal series, verifies nonsingularity of the
canonical system and coprimality, checks its failed positivity
and separation inequalities, and rederives the two-row polynomial
reduction. The determinant must equal `42144 X^15` exactly.
The negative quotient is also checked not to be a forced positive
integer seed. No source tail is inferred from it.

Wrong cross counts, the quadratic undo exponent, omitted weight
denominator, incorrect row normalization, and a changed numerator
constant all fail their specified identities. These deliberate
mutations are distinct from the failed positivity proposal.

The separate asset `assets/normal_plane_obstruction.json` retains
one literal 511-bit prefix and exact integer invariants at `s=256`.
The full driver rederives its primitive rational order-module rows,
their orders and monomial determinant, and their norm sums. Bezout
and a gcd construct an actual saturated integer basis, whose square
area is compared with the retained exact integer. The strict height
obstruction is checked by integer exponentiation, with no floating
point logarithms. A positive finite shortcut cylinder is checked
at all 1533 depths. No infinite realizer or infinite sequence of
bad normal indices is inferred. The replay checks this retained
witness; it performs no random search or lattice census.

Quick mode uses the first two schedules with three events per
stream, six simultaneous pairs at `n=1,2`, all 72 prefixes for
`r=1,2`, six delayed defects at `m=1,2`, `v=0,1,2`, and normal
index candidates `s=1,...,4`. Both retained witnesses, all sixteen
finite realizer forms, all four augmented Hankel levels, the four
dimension tests, and every mutation control remain in quick mode.
Quick mode explicitly omits the larger degree-256 saturated-plane
replay; the full run is required for that retained obstruction.

Finite evidence corroborates the formulas. L776's proof supplies
the infinite irrationality and collision conclusions; L777's proof
supplies uniform counting, forcing, rationality and Hankel arguments.
Uniform short arithmetic escape remains open.
