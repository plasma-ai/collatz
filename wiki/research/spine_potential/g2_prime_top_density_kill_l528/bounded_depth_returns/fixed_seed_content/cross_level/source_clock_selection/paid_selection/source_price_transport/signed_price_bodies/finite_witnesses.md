---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/source_clock_selection/paid_selection/source_price_transport/signed_price_bodies/finite_witnesses
title: Exact finite signed-price witnesses
desc: |
  Input domains, complete original rows, endpoint and local prices, full-pd certificates and finite-scope limitations.
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Exact finite signed-price witnesses

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/source_clock_selection/paid_selection/source_price_transport/signed_price_bodies/evidence/_index|executable evidence reconstructs every retained row]]
using exact integer and rational arithmetic. The inputs and complete
witnesses are in `evidence/assets/rows.json` relative to this page's
folder. Cached success output is not used. All targets below are at one
unchanged source within each computation.

## Corrected high-precision endpoint envelopes

The endpoint relaxation of L10269 gives these values. The raw two-column
bound omits the endpoint needed to correct the target into the odd coset;
it is not the claimed high-precision certificate.

| Source z | Anchor | Corrected envelope | Pair / charged endpoint |
| --- | ---: | ---: | --- |
| 61356 | 0 | 828308/55 | 3,4 / 4 |
| 837800 | 0 | 101792720/379 | 5,6 / 6 |
| 63728128 | 12 | 8999352830007443456/290703249121 | 25,26 / 26 |
| 695043993217074413482397858526745180 | 126 | approximately 1.415128502e35 | 131,132 / 132 |

The retained windows are respectively [0,26], [0,24], [12,32] and
[126,140]. The exact window fields in the asset are authoritative inputs.
The chosen precisions are 400,416,528,2144. Each selected integer row
has odd complete scalar and achieves within relative 10^-8 of its
corrected envelope. Its intrinsic local maximum has respectively
385,397,501,2025 binary digits. Good native paid certificates alone
therefore do not give small local operators. The asset records the
coefficients, active support, endpoint, scalar, coefficient gcd,
primitive signed output and complete local normalization.

## A same-source pair and its full finite embeddings

At z=4194304 and cut45, z_45=73632408 is full pd of depth3.
The local pairs `(1,0)` and `(1,-6)` have prices1 and6, distinct
original rays, nonzero evaluations, and the originals and qualities
given in L10270. Their precision/core pairs are `(48,3068017)`
and `(46,151507)`.

| Local pair | Anchor | Support | Complete odd scalar | Coefficient row | Endpoint certificate |
| --- | ---: | --- | ---: | --- | ---: |
| (1,0) | 45 | 47,48,49 | 26839012635 | -497018753,248509377,-82836459 | approximately 0.4873394484 |
| (1,-6) | 38 | 40,41,42 | 381710397969 | -2356236944,-62440281270,63225693531 | approximately 0.3301894307 |

Both rows represent the negatives of the primitive originals. Their row
gcds are one and their full endpoint costs are retained. Enumerating all
nonsingular triples of the literal windows [0,49] and [0,42] gives these
same endpoint optima. The clearing scalars are odd, so the rational minima
are attained by eligible integer rows on these finite windows. No claim
about all later columns is made.

The earlier two-generator embeddings at anchor0, endpoint25 have much
smaller feasible certificates, approximately 1.6581e-11 and 3.3576e-10.
They are reconstructed by the evidence and are not claimed optimal.
At anchor45 the precision floor is48, so the precision46 second ray
cannot have any odd-scalar root row supported at or after that anchor.
Its earlier anchor38 is essential to the stated comparison.

Exhausting every primitive local `1<=alpha<=B`, `|beta|<=B`
gives intrinsic second prices21,25,6,3 at cuts38,40,45,47, with B=160.
Finding a second ray in a full price box proves its global minimum at
that cut, since all smaller prices are inside the box. Fewer than two
only gives a lower bound beyond the box. Repeated original rays across
different cuts do not count as new independent directions.

For each of z=77672,837800,63728128, ten full-pd cuts are tested with
B=64. Some have no quality-at-least-one operator in the full box.
The ten tested cuts of the displayed binary source, starting at126,
also have none in that box. These are finite source-dependent facts,
not a statement about an eventual admissible rate along DIV+H2.

## Conductor family and paid transition

For K=3,5,7,15,31,63 the evidence reconstructs the CRT family in
L10271, its entire specified word, original floor through the next E,
and the terminal inequality certifying the whole infinite full-pd label.
The first three sources are

```
19176850265152,
473655015020125021184,
11221456934403593287354171392.
```

The K=3 coordinate-ray endpoint gain is exactly1 despite the scalar
ratio41606916200285. Its column gain is approximately1.26051257.
At K=31 the full endpoint certificate is approximately0.499997462Q
and the column certificate approximately0.499999999997Q. The K=63
selected row checks the limiting upper bound without enumerating triples.
Every finite optimum retains its actual support, odd scalar, row gcd and
exact rational price. The corresponding general limit is proved by
L10271's lower bound and explicit row, not extrapolated from this table.

## Checked domains and standing

The normalization grid has 34,027 checks, including signed-three and
native-five controls. The two feasible target constructions each test
570 anchors and 22,230 targets. The least-scalar inverse grid tests
23,805 targets and 345 below-floor exclusions. Complete first-return
images are compared at 296 anchors, three endpoints each, using
unimodular integer kernels; 13,320 target scalars are compared with
that independent HNF representation.

The tail controls check 2631 first-deposit valuations and the two
whole-future-certified depth-one families described in
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/source_clock_selection/paid_selection/source_price_transport/signed_price_bodies/tail_cancellation|the tail argument]]. All arbitrary integer
enumerations are bounded in code. Cycle-based full-pd checks reject
failure to reach the declared cycle within100000 steps; no general
termination assertion is hidden in a loop.

These computations support the stated local formulas and exact finite
optimizations at author standing. They do not certify an infinite
divergent orbit, a cofinal supplier, or an independent verification tier.
