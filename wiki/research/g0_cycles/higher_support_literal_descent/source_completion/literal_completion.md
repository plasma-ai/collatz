---
name: research/g0_cycles/higher_support_literal_descent/source_completion/literal_completion
desc: "Finite positive-root and rank-bounded actual graphs have different guarantees and exact remaining inputs."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# research/g0_cycles/higher_support_literal_descent/source_completion/literal_completion

***

The native root graph forms the actual d-prefix at a vertex x, computes that word's return root z, and projects a positive z to its two adjacent odd native grid points. An early repeated actual state certifies a target; a root-projection arrow by itself is not a literal Collatz edge.

**Root-only terminal input: open.** Exhausting the reachable graphs from odd integer starts at most 2001 for odd offsets b=1,...,501 with m=3, plus (m,b)=(5,1),(3,-1), and d=2,...,24 gives 5,819 complete finite tests with no closed component consisting solely of nonreturn refinement vertices. The largest graph has 3,520 vertices. These finite observations do not prove the universal no-false-terminal-component assertion.

**Endpoint repair: proved with positive forcing.** Add the actual endpoint F_d(x) whenever z>0. [[theory/g0_cycles/L2563_positive_endpoint_completion/_index|L2563]] proves finiteness and literal cycles in closed nonreturn components by strict affine convexity. From the old means, the eight-phase graph grows from 17 to 77 vertices and still has no accepted return. For the retained source its d=5 graph grows from 78 vertices/four returns to 135/seven, and its d=15 graph from 25/two to 281/fourteen. Cyclic seeds with endpoint completion give 169 vertices/one return on the eight-source, and 207/seven and 4118/seventy-eight in the retained reduced/full branches.

An explicit new reduced route uses source arithmetic group (0,5,10), center 370469795/2428309, seed 1985/13 and its actual five-step endpoint 493/13. This closes (493,373,283,431,653)/13 with word 22112. The graph distinguishes root projections from literal endpoint arrows and only concatenates the latter to claim a full orbit.

**Period input: false without a separate check.** The ordinary 3x+31 twelve-cycle has a closed d=11 endpoint loop with primitive period twelve. Therefore a prefix-length bound cannot be used as a target-period bound for endpoint completion. Moreover L2563's anchor argument excludes all nontrivial ordinary unit targets from positive-root endpoint completion with d<=17, whatever their returned period. Merely enlarging a small fixed-prefix graph cannot supply the intended ordinary target.

**Height repair and its failure.** Following actual edges below the source maximum removes the positive-root restriction. It finds the eight-phase repair but also a primitive 48-cycle below that same maximum. Offset 59 gives a primitive eleven-cycle below the least six-cycle's maximum. Thus height alone is not the required lexicographic rank. Conversely a strict source-height cutoff excludes some valid shorter targets with larger maximum.

**Rank-envelope repair: proved covering bound, open supplier.** [[theory/g0_cycles/L2564_original_rank_envelope/_index|L2564]] uses B=max(M,max_(r<K)H_r) and an inclusive cap, then checks the original rank after full literal closure. It contains every possible lower-rank target cycle and repairs both height errors. An escape can still be a transient to a valid target; finiteness does not force a chosen seed to stay inside. Under multiplier three and B>b>0, escape can occur only through exponent one with 3x+b>2B. The missing statement is that one source-derived seed reaches an accepted component while avoiding escape, the fixed point and unacceptable cycles. No bounded-prefix or local-centering argument here supplies it.
