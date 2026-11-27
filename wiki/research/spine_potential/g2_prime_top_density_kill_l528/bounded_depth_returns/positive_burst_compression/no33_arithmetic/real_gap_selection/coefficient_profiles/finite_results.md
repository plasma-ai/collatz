---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/coefficient_profiles/finite_results
title: "Exact finite profile witnesses"
desc: "Literal center, coefficient-profile, periodic, and changed-span witnesses with their precise finite scope."
tags: []
sources: []
created: 2026-10-29T05:10:00Z
updated: 2026-10-29T05:10:00Z
---

# Exact finite profile witnesses

***

Every entry is checked by [the evidence](evidence/_index.md) using full original
prefixes and actual integral polynomials. Strict integer surplus floors use
$W-\operatorname{bitlength}(H)$ and are smaller than the real surplus.
These observations do not establish any uniform all-word construction.

## Unchanged selected center module

The original center-six asset is
`ghost_recovery/evidence/assets/center_six.json`, relative to this account's
parent. Its seven literal `reduced` rows lie in the selected dimension-60
module inside the full dimension-66 coefficient body. The retained checker
replays all six quotient equations and the exact module intersection.
[[theory/models_computation/burst_compression/L9979_native_content_original_pair_price/_index|L9979 changes only the exact native scaling of their original pairs]].

| Row | Undivided floor | Exact native-three floor | Power of three removed |
| --- | ---: | ---: | ---: |
| 0 | 335 | 616 | 176 |
| 1 | 289 | 511 | 137 |
| 2 | -74 | 196 | 167 |
| 3 | -223 | 59 | 176 |
| 4 | 337 | 618 | 176 |
| 5 | 341 | 622 | 176 |
| 6 | 311 | 557 | 152 |

The precision is $V$, except for rows 3 and 6, where it is $V+1$ and $V+2$.
There is no extra odd common factor in the repriced pairs. The `selected`
family's minimum increases from 350 to 568. Point rank stays seven and
original-pair rank stays two. This repairs the literal finite full-basis price,
without disproving the earlier raw-price counterexample or changing any row.
Center fixtures at different orders are different finite words.

At native five every row remains unpaid: the `reduced` floors range from
-1840 to -1281 and the `selected` floors from -1383 to -1286. The full native
denominator and homogenization are retained before the exact division.

## Actual coefficient-profile body

The input `evidence/assets/profile_body_rows.json` retains all ten complete
prefixes, literal rows and allowed intervals. The displayed slack is the first
successful value in the tested sequence, not an asserted minimum.

| n | Word or fixture | Delta | Point rank | Uniform floor | Exact profile floor |
| --- | --- | ---: | ---: | ---: | ---: |
| 4 | zero | 0 | 5 | 227 | 313 |
| 4 | alternating | 2 | 5 | 221 | 317 |
| 4 | center | 0 | 5 | 225 | 306 |
| 4 | Thue--Morse | 2 | 5 | 220 | 310 |
| 4 | periodic 0000000001 | 0 | 5 | 226 | 306 |
| 6 | zero | 0 | 7 | 505 | 642 |
| 6 | alternating | 5 | 7 | 490 | 639 |
| 6 | center | 0 | 7 | 500 | 621 |
| 6 | Thue--Morse | 5 | 7 | 487 | 618 |
| 6 | periodic 0000000001 | 0 | 7 | 500 | 627 |

Every original-pair rank is two. Thue--Morse six has full-body point rank five
at zero slack and seven at slack five; the retained paid rows have degree 52
and coefficient-l1 heights 30 through 32. These full-kernel rows do not assert
membership in the separate selected center module.

## Periodic native-content controls

For fixed period $0^{p-1}1$, $M=18n,d=pn$, the canonical rows have these
minimum exact floors. The last column is a separate finite test of the full
pair gcd: divide both heights and subtract its two-adic valuation from precision.
That gcd gain is not a premise in the uniform periodic proof.

| n | p | Native three | Native five | Native three after full pair gcd |
| --- | --- | ---: | ---: | ---: |
| 4 | 4 | 396 | -3721 | 396 |
| 4 | 7 | 212 | -3938 | 212 |
| 4 | 9 | 86 | -4090 | 86 |
| 4 | 10 | 24 | -4165 | 27 |
| 8 | 9 | 176 | -16030 | 184 |
| 8 | 10 | -46 | -16302 | -31 |

All sixteen periods of length four and five additional cross-phase periods of
lengths 5,6,8,9,9 are checked at order two for both native multipliers: 42 cases.
Full point rank, all polynomial equations and the two original directions are
checked. Every native-five case is unpaid.

The raw period-two construction is checked for all four bit periods at orders
2,3,4,7,10,16, with a positive complete price in every case. The changed
period-three rectangle is checked for all eight bit periods at orders
1,2,4,7,8,12; its complete raw price is positive at all tested orders at least
seven. The six raw period-four tests at orders four and eight, on 0001,0101,1111,
are negative. These raw-price failures concern the specified canonical rows,
and are repaired at the exact native-content price where the table says so.

## Changed spans and boundary repairs

`evidence/assets/alternating_boundary.json` retains the order-seven
alternating degree-20 rows and their degree-22 replacement. The first body
has dimension two and constant boundary rank one. Its nonconstant determinant
has order two, leading coefficient -4 and two-adic value order eight, so the
old original pair is already independent. The depth-two kernel has no nonzero
row through degree 31, and has one at 32. A degree-20 correction of the
nonzero constant ambient vector in the boundary kernel is therefore impossible.
The degree-22 rows have coefficient heights 2,2, constant determinant -1 and
complete surplus greater than 547. Their union with the old pair has rank three
at $Y=2$, so a new field direction is essential to that repair.

The literal center replacements at orders four and six have degrees 10 and 22,
body dimensions six and four, original-pair rank two and complete surplus
greater than 174 and 373. They leave the old zero-word span.
The original $d=2n$ whole-body replacements for genuine period-four words are:

| n | Period | Largest reduced degree | Point rank | Pair rank | Strict floor |
| --- | --- | ---: | ---: | ---: | ---: |
| 4 | 0001 | 13 | 5 | 2 | 166 |
| 4 | 0011 | 12 | 5 | 2 | 169 |
| 6 | 0001 | 29 | 7 | 2 | 363 |
| 6 | 0011 | 28 | 7 | 2 | 362 |

The endpoint dimensions are checked over the rationals, with integral kernel
witnesses and successful modular lower rank certificates. Analogous retained
period-three replacements for 001,011 at orders four and six have floors
156,164,353,365. Several full paid families have constant boundary rank one;
a small constant germ is sufficient, not necessary.
