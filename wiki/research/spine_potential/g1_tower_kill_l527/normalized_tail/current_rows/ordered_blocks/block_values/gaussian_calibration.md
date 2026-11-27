---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/current_rows/ordered_blocks/block_values/gaussian_calibration
desc: "Root-qualified all-order Gaussian margin on a fixed formal word at a known mismatching bank; no arbitrary-H1 exclusion."
tags: []
sources: []
created: 2026-10-27T20:31:04Z
updated: 2026-10-27T20:31:04Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/current_rows/ordered_blocks/block_values/gaussian_calibration

***

## Adjacent-pair area and the fixed-word calibration

For two adjacent blocks of [[theory/g1_tower/L3370_mixed_window_optimizer/_index|L3370 with its exact three-coordinate lift]], let T be
their three-coordinate lift and Q=T^t*T. Directly taking its three
two-by-two minors gives

    sqrt(det Q) = a^O*A/(2^t*B*|tau|)
                 *sqrt((A*A')^2+(B*A')^2+(B*B')^2).         (4)

The Euclidean covolume of T Gamma_E is Delta=2^E*sqrt(det Q).
A Gauss-reduced first vector has squared Euclidean length at most
2Delta/sqrt(3): reduction gives Delta>=sqrt(3)*||Tb1||^2/2.
Its coefficient one-norm is therefore at most sqrt(2sqrt(3)Delta).
This is initially a nonzero-vector bound, not a nonroot bound.

For the formal word (1^2 0)^8(1^3 0)^8..., whose full-envelope
continuation is supplied by
[[theory/g1_tower/L3362_formal_word_continuations/_index|L3362]], choose the last depth-d
block and the first depth-(d+1) block. For a=3,

    O=4d^2+3d-8, t=4d^2+11d-17,
    E=4d^2+21d+1, tau=-eta*6^d.

The exact E is the second form's precision through its eight repeats
and the first depth mismatch. To verify it, put D=d+1 and let U=cR+H
be the fixed-point numerator for a depth-D unit-gap block. Along its
eight repeats, U_next=(3^D/2^(D+1))*U. At the following depth-(D+1)
anchor, v2(U)=D because H has valuation D and cR has valuation D+1.
Thus its value at the first depth-D anchor has valuation 8(D+1)+D.
That anchor starts at t+d+1, giving E=t+10d+18 as displayed.
Since both blocks expand, (4) gives
a nonzero lattice vector of coefficient cost at most B_d, where

    B_d^2 = 6*2^(E-t)*3^O*(3/2)^(2d+1).                     (5)

At the test bank Y=8 the formal source has Pi<=12, and beta differs
from Y already at valuation s=2. The bound on Pi follows because
each positive deposit, numbered r>=1, has real weight at most (1/2)(8/9)^r, whose
sum is at most four. The same absolute price bound holds for eta=-1.

Every root image (u,-8u) in Gamma_E has |u| at least 2^(E-2), and
its coefficient norm is at least |u|. For all d>=2,

    144*B_d^2 < 2^(2E), hence B_d < 2^(E-2).                 (6)

For an elementary all-order check, the ratio of the right side of
the first inequality to its left side is

    2^(8d^2+34d-15)/(864*3^(4d^2+5d-7)).                    (7)

At d=2 it exceeds one. Its successive ratio is
2^(16d+42)/3^(8d+9)>1: the d-dependent factor is (256/81)^d,
and the remaining factor 2^42/3^9 also exceeds one. Thus the short
vector is nonroot and has positive paid margin at every such cut.
The margin lower bound grows as

    (4-2*log2(3))*d^2+O(d) -> infinity.

Choose a complete minimum to remove all odd content. If its remaining
gcd is 2^k, the slope cannot be zero because that would force paid
cost at least 2^E. Hence 2^k<=|u|<=B_d, and E-k>=E-log2(B_d)
tends to infinity. Clearing all polynomial denominators leaves this
effective precision unchanged.

This repairs the specified single-block form's negative quadratic
margin on that fixed word. It does not exclude that word at every
possible positive integer bank: the nonroot proof explicitly used
the known mismatch at Y=8. The fixed-cut mismatch supplier already
handles such a mismatch; the calculation calibrates the stronger
mixed construction, not a new case of L527.

For a=5 the identical area argument has leading margin coefficient
4-2*log2(5)<0. Finite positive five-map margins therefore do not give
an all-order estimate by this argument. For eta=-1 the same determinant
size holds, so the full signed price and the actual root remain
indispensable. The inequality 3<4 is the only positive-three input
in this Gaussian asymptotic; it is insufficient to settle L527.


All-order inequalities above follow from the displayed formulas and their
successive ratio. The [[research/spine_potential/g1_tower_kill_l527/normalized_tail/current_rows/ordered_blocks/block_values/evidence/_index|exact author checks]] also test
d=2,...,40 without using floating-point signs, and compute the complete
root-excluded pair optimizer on twelve transitions in each of the positive
three, signed three and five controls. The five test bank is Y=22, which
retains Y=1 modulo three; it is not asserted compatible with that formal
word. Neither that test nor the mismatch at Y=8 is an actual positive
integer H1 orbit.
