---
name: theory/models_computation/moving_height_blocks/L9763_native_unit_folds/_proof
desc: |
  Exact native words, original-price tests and moving-boundary placement for the unit folds.
tags: []
sources: []
created: 2026-10-28T16:30:00Z
updated: 2026-10-28T16:30:00Z
---

# theory/models_computation/moving_height_blocks/L9763_native_unit_folds/_proof

***

## Two unit identities

Use the notation of the statement. A complete initial run from
y=2^s v-c has the exact valuation word (1^(s-1),beta+1), and ends
at z. Before its last edge its points are
3^i 2^(s-i)v-c. Since beta>=2, reduction modulo 4 gives

\[
v_2(3^{s-1}v-c)=1.
\]

For s>=2, start instead at p2=2^(s-1)v-c. After s-2 valuations
equal to 1, the next valuation is exactly 2, giving
(3^(s-1)v-c)/2. The following numerator is
(3^s v-c)/2, whose valuation is beta-1. This proves the stated
s-edge word to z.

If 3 divides y+c, then 3 divides v. Starting at
p3=2^s(v/3)-c gives s-1 valuations equal to 1 followed by a
valuation 2 to the same intermediate (3^(s-1)v-c)/2, and then a
valuation beta-1 to z. This proves the (s+1)-edge word.
Both sources are positive odd under their respective guards. At p=1,
the displayed raw word remains valid; absorption only shortens the cost,
and z=1 whenever that issue arises.

## Fixed original and actual boundaries

Suppose y is R odd edges after the original x. The original reaches z
after R+s edges. Append its actual tail from z to an actual boundary
with cumulative count T. The two incoming costs are at most T-R and
T-R+1. Thus the half fold respects the original budget T; the third
fold does so when R>=1. The exact price tests are

\[
p_2<x\iff y<2x+c,\qquad p_3<x\iff y<3x+2c.
\]

For c=1 and the full cumulative coordinates y/x=P+Q, the prices are
(P+Q-1/x)/2 and (P+Q-2/x)/3. Their guards retain s, beta, the native
divisibility condition, and the original x. A smaller companion is a
second positive integer whose actual orbit meets x's actual orbit.
It never replaces an earlier block of x.

A complete run begun at a block source is contained in that block:
the preterminal valuation total s-1 is less than bitlength(y).
If a run begins inside a block and that block ends before the run does,
the next block begins inside the same run and contains the remainder.
Induction shows that k consecutive complete runs end by the kth actual
boundary. This uses the changing integer heights, not a fixed bit budget.

## Two-run classes beyond the first plateau

Let x+c=2^r u, with r>=2 and v2(3^r u-c)=1. Its first run ends
at y=(3^r u-c)/2. If y's next run has s>=2 and beta>=2, the half
fold gives p=(3^r u-3c)/4. In particular,

\[
r=2:\ p=(9x-3c)/16<x,\qquad
r=3:\ p=(27x+3c)/32<x.
\]

These inequalities hold for every positive native source x>1 of
either sign. The meeting is by boundary two and the incoming cost at
that boundary is at most T-r. At x=283, p=159 reaches B(x)=911
in six edges against eight; at x=359, p=303 reaches B(x)=577 in
five edges against eight. These are mergers at unpaid boundaries.

The extension to arbitrary r is false: x=239 has runs (r,b)=(4,1)
and (s,beta)=(5,3). Its selected source is p=303>239, although the
two native paths really meet at 577. The failure is the original price.
For c=1 a b=1 run ends at y=1 modulo 3, so this particular half
source is divisible by 3 and has no native inverse. Prepending an
ancestor cannot repair its price; other incoming branches remain possible.

## Eight prefix classes

For c=1 concatenate k complete b=1 runs with lengths r_i>=2.
Their word is w=(1^(r_1-1),2,...,1^(r_k-1),2). Put
R=sum r_i, A=R+k and let C be its forward carry. At its actual
endpoint y=(3^R x+C)/2^A, suppose the next run has s>=2,beta>=2.
The half source is

\[
p=\frac{3^R x+C-2^A}{2^{A+1}}.
\]

The following table checks the price for the entire native class.
Its least source is the odd residue (2^A-C)3^(-R) modulo 2^(A+1).
Each residue exceeds the displayed threshold and each denominator
2^(A+1)-3^R is positive.

| Run lengths | A | C | Price threshold | Least native source | Boundary bound |
| --- | ---: | ---: | ---: | ---: | ---: |
| (2) | 3 | 5 | -3/7 | 11 | 2 |
| (3) | 4 | 19 | 3/5 | 7 | 2 |
| (2,2) | 6 | 85 | 21/47 | 123 | 3 |
| (2,3) | 7 | 287 | 159/13 | 91 | 3 |
| (3,2) | 7 | 251 | 123/13 | 167 | 3 |
| (2,2,2) | 9 | 1085 | 573/295 | 1019 | 4 |
| (2,2,2,2) | 12 | 12325 | 8229/1631 | 8187 | 5 |
| (2,2,2,2,2) | 15 | 131405 | 98637/6487 | 65531 | 6 |

The threshold is (C-2^A)/(2^(A+1)-3^R); hence p<x for every
positive native lift satisfying the final-run guard. Integrality and
positivity follow from the half fold. The incoming cost is T-R and
the boundary index is at most k+1. No upper bound on s or beta is used.

## Four third-source classes

Write M0=(1,2,1,1,2), M1=(1,1,2,1,2). Let the original follow
W=M_a M_b (1,3), for a,b in {0,1}, to an actual endpoint Y. This
word has twelve edges and total valuation 18. Its last valuation is 3,
so Y=2 modulo 3. If Y's next complete run has beta>=2, the third
fold gives

\[
p=(Y-2)/3=\frac{177147x+K_{ab}}{262144},
\]

where K00=171975, K01=158151, K10=145731, K11=131907.
Indeed C_W=9C_(M_a M_b)+5*2^14 and K=(C_W-2^19)/3.
Since 262144-177147=84997 and 3*84997 exceeds all four K,
every native odd original x>1 has 0<p<x. The companion uses s+1
edges to the meeting against 12+s, giving incoming cost T-11 at the
next boundary. The five prefix runs and one final run place it by
boundary six.

For x=479835 and p=324255, the common point 1846739 occurs after
17 original edges and six companion edges. Actual boundaries are
B(x)=1459151 at T=13 and B^2(x)=1109297 at T=26, both above x;
the companion reaches the latter in fifteen edges.

## Controls and remaining region

Under 3x-1, source 5 has terminal parameter b=1. Source 17 first
reaches 41 with r=4,b=1; the next half fold is 21>17, and the third
fold's divisibility guard fails. The native cycle minima survive.
For 5x+1 the run identity is different, so these words are not imported.
Its native controls are tested separately, including the smaller
nonconvergent originals 5 and 17 underlying 13 and 27.

The uncovered region consists of histories without a beta>=2 run in
these price windows, or without the needed native and depth guards.
The result supplies finite explicit branch types with unbounded native
parameters; it supplies no uniform coverage of that remaining region.
