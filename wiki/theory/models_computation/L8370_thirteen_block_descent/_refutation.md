---
name: theory/models_computation/L8370_thirteen_block_descent/_refutation
title: "An exact fourteenth-boundary descent"
desc: "All thirteen earlier boundaries exceed the same positive source, with exact block lengths and valuations."
tags: []
sources: []
created: 2026-10-27T19:15:56Z
updated: 2026-10-27T19:15:56Z
---

# An exact fourteenth-boundary descent

Let x = 4934522710657. The table uses the block convention on the claim
card. The columns give the starting height k, the number of odd edges t,
the valuation A within that block, and its literal endpoint.

| Block | k | t | A | Endpoint |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 42 | 31 | 43 | 346508773161119 |
| 2 | 48 | 38 | 49 | 831480611320252775 |
| 3 | 59 | 38 | 60 | 974226786061010561 |
| 4 | 59 | 33 | 60 | 4697445305368559 |
| 5 | 52 | 34 | 53 | 8697503704122283 |
| 6 | 52 | 33 | 53 | 5367922758409897 |
| 7 | 52 | 37 | 53 | 268350811147620335 |
| 8 | 57 | 35 | 58 | 46580814588461231 |
| 9 | 55 | 32 | 56 | 1197863889268223 |
| 10 | 50 | 34 | 51 | 8871567361976807 |
| 11 | 52 | 33 | 54 | 2737675657588441 |
| 12 | 51 | 28 | 52 | 13906484370245 |
| 13 | 43 | 27 | 44 | 6027974691239 |
| 14 | 42 | 23 | 43 | 64516450421 |

Every one of the first thirteen endpoints is greater than x; their minimum
is 6027974691239. The fourteenth endpoint 64516450421 is smaller than x.
Every endpoint exceeds 1, and the replay would stop immediately if 1
were encountered. Thus the orbit neither reaches 1 nor descends at a
boundary within thirteen blocks.

The local evidence starts from x and recomputes every edge. It accumulates
each valuation and takes the first crossing of k, rather than imposing the
listed counts as stopping times. A second replay extracts powers of two by
repeated division and checks the absolute affine carry at every step. The
retained witness includes two further boundaries, whose endpoints are
30310421 and 80011. This witness satisfies the sixteen-block test.

For its construction, three actual inverse edges of valuation two give
2081751768559 <- 2775669024745 <- 3700892032993 <- 4934522710657.
All displayed integers are odd and positive. The construction locates the
witness; the forward replay alone certifies its stated property.

In particular, its first ordinary odd edge already reaches
3700892032993, below x. The refutation concerns sampling descent only at
block boundaries; it is not a long first-descent example for the odd map.

This refutation is author-recorded. It does not prove an upper bound on the
number of blocks required by other sources.
