---
name: research/g0_cycles/higher_support_literal_descent/binary_returns/finite_searches
desc: "Exact finite graph gains, a nonranking closed path, and the scope of a failed local-prefix search."
tags: []
sources: []
created: 2026-10-29T16:25:13Z
updated: 2026-10-29T16:25:13Z
---

# research/g0_cycles/higher_support_literal_descent/binary_returns/finite_searches

***

The repaired finite test adds states fixing the centres supplied by
4-3=1, 3-2=1, 32-27=5 and 256-243=13. The precise state and edge domains
are in `evidence/util/graph.py`, not an unspecified search:

- 418 states are the 61 charts plus every synchronous interior of their loops.
- 645 additional smooth states fix centres of exponent words over {1,2,3}
  of length at most five with D in {-1,1,5,13}. The tested slopes and
  denominator-compatible extra slopes are explicitly generated.
- All 1063 states are joined by exact edges T_j L_u=L_v T_i, where source
  blocks have length one or two over {1,2}, and target blocks have length
  zero through three over {1,2,3}. There are 829 recurrent states and
  4380 edges within strongly connected components. Empty target blocks are
  exact buffered interfaces, not invented zero-exponent target steps.

Every counted success has an exact complete target, actual valuation word,
full seam, and a comparison against the original primitive source rank.
No assertion is made that every closed walk decreases rank.

| K,A | Binary necklaces | Primitive ones | Seed grammar coverage | Graph rank descents | Primitive graph descents |
| --- | ---: | ---: | ---: | ---: | ---: |
| 4,7 | 1 | 1 | 0 | 0 | 0 |
| 5,8 | 2 | 2 | 1 | 1 | 1 |
| 6,10 | 3 | 2 | 1 | 1 | 1 |
| 7,12 | 3 | 3 | 0 | 1 | 1 |
| 8,13 | 7 | 7 | 0 | 0 | 0 |
| 9,15 | 10 | 9 | 0 | 1 | 1 |
| 10,16 | 22 | 20 | 1 | 1 | 0 |
| 11,18 | 30 | 30 | 1 | 1 | 1 |
| 12,20 | 43 | 40 | 1 | 3 | 2 |
| 13,21 | 99 | 99 | 0 | 1 | 1 |
| 14,23 | 143 | 143 | 0 | 1 | 1 |
| 15,24 | 335 | 333 | 1 | 1 | 0 |

In particular the seed grammar counts at K=10,12,15 are repeated presentations;
they must not be reported as new primitive-period coverage. The graph adds
six source necklaces and seven distinct source/target necklace pairs. Every
new path, all states and all edges are saved in evidence/assets/graph_catalogue.json.

Two representative changed literal returns are

    112221222 -> 121221213,
    T_b=(9X-19b)/4,
    rank (9,126109/13085) -> (9,122569/13085);

    1122121122222 -> 1211231112123,
    T_b=(125X-71b)/108,
    rank (13,16749613/502829) -> (13,16368829/502829).

The first uses the new conductor-five centre states. The second has coprime
totals and uses asynchronous entry and exit interfaces; it is outside every
one-state grammar in the saved library. These are finite rational successes,
not ordinary examples or an all-length rank proof for their full components.

**False repair:** accepting every closed path in this graph. For source
12122 the path starting at T_b=(27X-25b)/32 produces target11132.
Both close with counts (5,8), but the maxima rise from 557/13 to 905/13.
Thus a supposed uniform ranking of the whole component would contradict
the actual native13 control.

Post-mortem: exact asynchronous identities do increase coverage, so the
finite test does not refute this construction. Smooth representations and
closed paths still do not force descent. The buffered-packet theorem L10638 extracts a rank-valid language from
one such path. A source-conditioned choice of a descending path remains OPEN;
the finite graph has no universal coverage theorem. An all-component
ranking has already failed its finite test and must not be used. The source-conditioned path selector remains open.

## Isolated-one local search

The alphabet u=12, v=122 has no adjacent 1s and is outside the
the 2211/22112 grammars containing a mandatory 11. A finite search of
packet pairs of at most five alphabet letters found 940 candidate smooth
charts but none satisfying its two-loop local-prefix dominance test on
X>=3b. The source uuvv remained uncovered. The exact search and its finite
scope are in evidence/util/alphabet.py and evidence/assets/alphabet.json. This does
**not** refute derived-alphabet descent: it imposed both a smooth initial
chart and a local rather than global maximum test.

The repair uses a nonsmooth chart with a proved admission guard and a
global boundary maximum comparison. L10639 gives the full argument and
its exact remaining count-and-phase exception.
