---
name: theory/g0_cycles/nonlinear_supported_generation/L9110_half_block_maximum_descent/_proof
desc: "Half-block carry equations, a two-localization integrality proof and exact affine bounds for smaller maximum."
tags: []
sources: []
created: 2026-10-28T15:32:45Z
updated: 2026-10-28T15:32:45Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9110_half_block_maximum_descent/_proof

***

For a positive exponent word w of length k and sum A, define its carry
by C_empty=0 and the append rule (C,A)->(3C+2^A,A+b).
Its affine map is x->(3^k x+C_w)/2^A.

## Matching identities

A source word w of length l and sum A and a target word v of length
h and sum B match the boundary maps (x+s)/2 and (y+t)/2 exactly when

    E x = F,
    E=2^A*3^h-2^B*3^l,
    F=2^B(C_w+2^A*t)-2^A(3^h*s+2C_v).

If E is nonzero there is only one possible rational source value F/E;
its integer branch guards and support remain to be checked. If E=0,
unique factorization gives h=l and B=A. Variable-x matching is then
equivalent to

    2C_v=C_w+2^A*t-3^l*s.                         (1)

The five tiles in the statement satisfy this by direct calculation:

| w | v | s | t | A | C_w | C_v |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| (1) | (1) | -1 | -1 | 1 | 1 | 1 |
| (2) | (2) | +1 | +1 | 2 | 1 | 1 |
| (1,2,4) | (4,1,2) | -1 | +1 | 7 | 23 | 89 |
| (2,1,4) | (3,2,2) | +1 | +1 | 7 | 29 | 65 |
| (2,6,1,1) | (2,1,2,5) | +1 | -1 | 10 | 1343 | 119 |

## Actual intermediate integrality

Every source state is at least 5: a positive cycle containing 1 is
trivial and 3 reaches 1. At a tile start, sign -1 means source exponent
1, hence x=3 mod 4; sign +1 means exponent 2, hence x=1 mod 8.
Thus every boundary half-state is a positive odd integer greater than 1.

Within a tile, forward affine computation from the integer initial
half-state puts every intermediate value in Z[1/2]. Backward computation
from the integer final half-state through the inverse maps z->(2^b*z-1)/3
puts that same value in Z[1/3]. Equation (1) identifies the two
computations. Since Z[1/2] intersect Z[1/3]=Z, each value is an integer.
Forward computation makes it positive. The relations
3z_j+1=2^{b_j}z_(j+1), with b_j>=1, force every nonfinal input odd;
the final boundary is already odd. All successor values are odd, so
the prescribed exponents are the exact valuations.

Closed sign matching therefore gives an actual positive ordinary cycle.
It cannot contain 1, since the deterministic orbit could not leave 1
to reach a boundary greater than 1. Reducing a repeated word gives a
nontrivial primitive cycle. Each tile preserves length and exponent sum.
For the complete unreduced target, affine closure gives
(2^A-3^k)z_0=C_target. Full conductor divisibility, endpoint matching
and nonnegative integer occupation follow from this actual closed orbit,
not from a congruence for a formal word.

## Maximum contraction on the full positive domain

Within a tile let M_w(x) and M_v(x) be the maxima of all source and
target affine states, endpoints included. Requiring every source state
to be at least 5 is equivalent to x>=L in the following table.
Comparison of the finitely many affine expressions gives their maxima
throughout this real interval, not merely at integer sample points.

| w | L | M_w(x) | M_v(x) | min(M_w-M_v) |
| --- | ---: | --- | --- | ---: |
| (1) | 5 | (3x+1)/2 | (3x-1)/4 | 9/2 |
| (2) | 19/3 | x | (x+1)/2 | 8/3 |
| (1,2,4) | 617/27 | (3x+1)/2 | (x-1)/2 | 644/27 |
| (2,1,4) | 611/27 | (9x+7)/8 | (x+1)/2 | 392/27 |
| (2,6,1,1) | 1273/9 | x | (9x+23)/16 | 544/9 |

For explicit checking, the nonboundary source states of (1,2,4) are
(3x+1)/2, (9x+5)/8, (27x+23)/128; its target states after the
initial (x-1)/2 are (3x-1)/32, (9x+29)/64, (27x+151)/256.
For (2,1,4) the source states after x are (3x+1)/4,
(9x+7)/8, (27x+29)/128; after (x+1)/2 its target states are
(3x+5)/16, (9x+31)/64, (27x+157)/256.
For (2,6,1,1) the source states after x are

    (3x+1)/4, (9x+7)/256, (27x+277)/512, (81x+1343)/1024,

and after (x+1)/2 the target states are

    (3x+5)/8, (9x+23)/16, (27x+85)/64, (81x+319)/2048.

These expressions verify each row of the table by linear inequalities.
For example the last domain is set by (9x+7)/256>=5. There the
source maximum is x, the target maximum is (9x+23)/16, and their
difference (7x-23)/16 has minimum 544/9. The one-letter rows follow
immediately from their single branch formula.

Every target value is strictly below its tile's source maximum, hence
strictly below the complete source maximum. Primitive reduction leaves
the target maximum unchanged. If a nontrivial ordinary cycle of least
maximum admitted this cover, the constructed cycle would contradict
that choice. This proves the stated conditional consumer. It does not
exclude all cycles in the tile language, since the smaller target need
not remain in that language.

## Literal tests and limits

The ordinary block 2507->3761->2821->529 with word (1,2,4) maps to
1253->235->353->265 with word (4,1,2), giving both half-boundaries
exactly. Relative to the entire ordinary path from 2507 to first 5,
the target introduces primes 47,53,179,353. Thus support is an
additional hypothesis even for a literal integer block.

Minimum is not a substitute for the certified maximum rank. The closed
native source word (1,2,4,2,6,1,1), offset d=128885, has states
(173767,325093,276041,59813,77081,5627,72883). The target word
(4,1,2,2,1,2,5) under boundary maps (n+s*d)/2 gives
(22441,12263,82837,94349,102983,218917,196409). Its minimum 12263
exceeds source minimum 5627. This native example refutes the general
boundary-halving-to-minimum inference, not a special theorem about
ordinary cycles. It also introduces unpaid primes, as the evidence records.

The native M5 word (1,2) cannot change between the two loop states
without a longer sign-changing tile. The M17 word (1,1,1,2,1,1,4)
cannot cover its 4 with either (1,2,4) or (2,1,4). The multiplier-five
maps do not satisfy the multiplier-three carry formulas. Negative
ordinary cycles and the positive fixed cycle 1 lack the positive source
domain used in the maximum bounds. The controls therefore survive.

**Verification.** Author-recorded proof. Exact rational envelope checks
and literal witnesses support the displayed finite formulas, not the
missing universal source-cover or support theorem.
