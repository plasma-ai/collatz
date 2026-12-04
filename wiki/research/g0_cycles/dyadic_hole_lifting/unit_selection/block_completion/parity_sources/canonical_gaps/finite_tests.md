---
name: research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/finite_tests
desc: "Exact finite domains, close-gap cylinders, canonical scans and two tested source-law repairs."
tags: []
sources: []
created: "2026-10-27T18:38:32Z"
updated: 2026-10-27T18:42:13Z
---

# research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/finite_tests

***

## Canonical scans and realized branches

The [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/evidence/_index|replay]] uses every triple of labels 0 through
59, computes its actual primitive canonical vector, deduplicates identical
vectors, discards zero values, and sorts their actual normalized values.
It tests adjacent distinct pairs. This is a complete stated window,
not a scan of every source label or every pair of distinct norms.

| K | Input | Canonical vectors | Adjacent distinct pairs | Close pairs | Extra factor three in the normalized difference |
|---|---:|---:|---:|---:|---:|
| 15601 | 1 | 22405 | 18352 | 467 | 247 |
| 15601 | 5 | 21328 | 17491 | 664 | 341 |
| 15601 | 29 | 22632 | 17883 | 555 | 254 |
| 190537 | 1 | 22295 | 18297 | 4 | 2 |
| 190537 | 5 | 21060 | 17272 | 1 | 0 |

There are 1691 close pairs and 844 extra factors three. Among close pairs,
the counts with s_1+s_2+t_1+t_2<=8 are 110,141,113,1,0 respectively;
their smallest cyclic spans in this window are 17,13,14,35 where defined.
No non-alias equal-norm adjacency occurs in these windows. This does not
prove coincidence rigidity outside the tested finite domain.

On the large input-1 source, 3e_8+4e_26-7e_34 and e_4-3e_37+2e_39
have actual branches (4,1),(1,2), span 35 and norm gap between 177/100
and 179/100. A universal finite high-valuation assertion cannot omit
this witness. It does not refute the sufficiently-large-height theorem
of [[theory/g0_cycles/L2324_sunit_canonical_gap_separation/_index|L2324]], whose onset is unknown.

The stable cylinders and exact rational enclosures are stated and proved
in [[theory/g0_cycles/L2323_stable_canonical_gap_cylinders/_index|L2323]]. Only the forty-fixed-block certificates preserve all
actual forms, signs and branches; the label-block-only test does not.

## Unit expansions and affine constants

The five named gap inputs in the parent evidence assets give the following
shortest cyclic spans, unit counts and exact projective-height ranges:

| K | Input | Span | Pure unit terms | Projective height range |
|---|---:|---:|---:|---|
| 15601 | 5 | 39 | 8 | 2^63<Q<2^64 |
| 15601 | 29 | 11 | 4 | 2^18<Q<2^19 |
| 15601 | 30 | 33 | 12 | 2^53<Q<2^54 |
| 190537 | 1 | 50 | 18 | 2^83<Q<2^84 |
| 190537 | 5 | 22 | 8 | 2^38<Q<2^39 |

Each expansion has no nonempty zero subsum. The large input-1 clearing
divisor is G=7; the other four are one after inactive-label reduction.
The short input-29 leading sum is

```text
R_21=-1/(2*3^3)-1/(2^3*3)+3^2/2^8+3^8/2^18
    =-5/(2^18*3^3).
```

Two-sign grouping on the large input-1 witness has primitive rational
ratio 74542371821869595993/5025935008841193779825, with additional unit
exponents (14,-5). Its numerator/denominator bit height is 73; grouping
has not turned its coefficients into uniform small-height constants.

On all 1691 close pairs, exact integer half tables search for a smallest
nonempty zero subsum, delete it and repeat. There are 1539 nondegenerate
expansions and 152 with a deletion. The chosen deletion procedure removes
a nonzero affine constant in 112 cases and loses a largest leading term
in 41. These counts concern this specific expansion and deletion, not
every possible residual. The whole original C is always retained. The
explicit counterexample with constant 1/432 is in [[theory/g0_cycles/L2324_sunit_canonical_gap_separation/_proof|the proof]].

The replay verifies global-minimum certificates, primitive divisors,
valley spans, the projective-height budget, surviving-unit amplitude,
and whole-constant bounds using exact rational inequalities. It does
not evaluate Evertse's unspecified constant or a uniform onset.

## Tested source-law repairs

The one-run experiment preserves K=15601,E=24727 by replacing a prefix
by ones and moving its even exponent budget to the retained remote rows.
The lengths are 0,8,16,24,40,64,96. All modified sources are positive and
proper. Each length at least 16 yields a strict canonical form, in
agreement with [[theory/g0_cycles/L2325_long_one_run_strict_pair/_index|L2325]]. The precise row modifications are retained
as input; replay does not depend on a random generator.

The faster random block test uses the six placements of the 3 in
(1,1,1,1,1,3), multiplier 729/256. It has 2208 climb blocks, 1176 descent
blocks and closing exponent seven at the same K,E. Its retained word has
28661 distinct nonzero canonical vectors in the 60-label window, one
strict vector and 22 close adjacent pairs. In particular,
-3e_8+31e_23-28e_29 and -5e_10+e_11+4e_17 have branches (3,2),(1,1),
span 21 and gap between 162/100 and 164/100.

These tests do not establish an eventual failure of all faster laws.
They test the proposed valuation-forcing repairs at their first literal
instances and do not provide the missing uniform implication.

## Verification scope

All counts and witnesses are author-level exact computations, not
independent examination or probability estimates. The sources and events
are dependent. A finite pass is not uniform cycle exclusion. The four
integer controls and the converse and constant-deletion counterexamples
are included in the full replay. Python optimization cannot disable its
mathematical checks.
