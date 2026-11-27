---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/escape_costs/fibers
desc: |
  Prescribed-value failures, exact integral fiber lifts and the separate section and rounding costs.
tags: []
sources: []
created: 2026-10-27T12:00:00Z
updated: 2026-10-27T12:00:00Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/escape_costs/fibers

***

## Exact image fibers and the paid lift

Let J(D,L) be the actual integral evaluation image in coordinates (b,a).
It is never saturated inside Z^2. At the tested four-phase normal cuts,
its checked HNF is

    J=Z(1,r_D)+Z(0,2^V_D).

The calculation reconstructs the source HNF transformation and its integral inverse.
A prescribed b fixes a modulo 2^V_D. The real-nearest representative is
chosen with a certified rational interval for S, not with an unverified
floating-point rounding.

### Fixed E=1: exact failure at every tested cut

B(z0)=1 prescribes b=3^D. It is in the image in all five cases, so this
is a size failure, not a failed membership test. The nearest allowed a
already has an error |a-Sb| exceeding 2^L. Therefore no coefficient lift
at this fixed b can satisfy the sufficient ARCH bound. The table gives
bits; the code also retains exact integers and rational enclosures.

| D | L | V_D | nearest-error bits, b=3^D | returned flat norm bits | sufficient flat budget bits |
|---|---|---|---|---|---|
| 20 | 39 | 52 | 48.385 | 33.301 | 16.674 |
| 32 | 61 | 79 | 75.604 | 51.404 | 28.271 |
| 48 | 92 | 113 | 111.186 | 76.479 | 47.559 |
| 64 | 122 | 147 | 145.758 | 100.533 | 65.811 |
| 80 | 153 | 182 | 180.697 | 126.289 | 85.625 |

The budget here is log2(3^(L-D)/(2t*_L)); it includes the actual tail
constant that the simpler 1.43D-bit headline omitted. The target b=1
also fails at every cut: nearest-error bits are respectively 49.594,
75.582,111.182,145.204,174.763. These statements concern those exact
cuts and targets. They do not rule out other E or a cofinal choice.

### Repair: vary the image value, then pay its actual lift

The exact two-dimensional reduction selects independent image
directions. Each is lifted through the HNF source change, then reduced
only by the zero-image lattice. No coefficient is discarded and the
resulting polynomial contact and evaluations are checked exactly.
The following are the larger flat costs of the two returned lifts.

| D | largest returned flat bits | flat budget bits | both ARCH upper bounds below 2^L at M=1? | a unit-character direction present? |
|---|---|---|---|---|
| 20 | 14.39 | 16.67 | yes | yes |
| 32 | 17.01 | 28.27 | yes | yes |
| 48 | 24.44 | 47.56 | yes | yes |
| 64 | 33.15 | 65.81 | yes | yes |
| 80 | 38.79 | 85.63 | yes | yes |

These are finite source lifts, not merely two cheap evaluated numbers.
They give no cofinal estimate. Nor are returned row norms advertised as
exact closest-vector minima. At M=1 each character direction is nonzero;
for an arbitrary fixed M the full |b|3^d M term remains in the bound.

The L3298 integer-bank source is an essential control. Its first short
image direction is the exact root a+3b=0. The independent direction
has |a+3b|=2^L at every tested D. Its lifted flat bits are
32.08,46.60,71.09,92.26,117.23 versus budgets
28.05,43.51,67.25,89.44,113.21. The nonzero direction fails the closing
bound every time. Cheap exact-root rows are retained, not called escape.

### Exact integral factor kernel and stable division: proved

At x=2/3,

    ker(ev_x: Gamma(D,L)->Q^2) = (3z-2) Gamma(D-1,L).       (F)

If both evaluations vanish, primitive polynomial divisibility (Gauss's
lemma) gives A=(3z-2)A1 and B=(3z-2)B1 with integral A1,B1. Contact is
preserved on division: the constant coefficient -2 is nonzero over Q,
so vanishing through order L of the product forces the same vanishing
of B1 Phi-A1. The reverse inclusion is immediate. This is equality of
integral sources, not just rational spans.

For the flat coefficient norm,

    ||C||_1 <= ||(3z-2)C||_1 <= 5||C||_1.                  (N)

The lower bound is the reverse triangle inequality for 3zC and 2C.
Thus this operation has a stable inverse in this norm, unlike the
uncontrolled inverse of an arbitrary Hermite completion. The finite
check divides every zero-image source row and verifies that its quotient
basis differs from the full smaller integral kernel by a unimodular
matrix. The affine prefix is already present in the evaluated pair;
(F) creates no new bank and no free prefix cancellation.

### Continuous section versus integral rounding

The lift computation is split exactly. Orthogonal projection of any
source lift onto the complement of the real zero-image space gives
its rational minimum-Euclidean-norm representative x*. Exact
Gram-Schmidt nearest-plane reduction gives an integral representative
with

    ||B||_1 <= ||x*||_1 + (1/2) sum_i ||q_i||_1,            (CVP)

where q_i are the Gram-Schmidt vectors of the actual reduced integral
zero-image basis. This is a proved upper bound for that rounding
procedure, not optimality. Both terms are computed with exact rationals.

For h=4,D=80 the two continuous costs are 37.91 and 38.79 bits,
while the rounding allowance is 31.91 bits, against an 85.63-bit flat
budget. For L3298 at D=80, the root's continuous cost is -32.80 bits
and rounding costs 30.45; the independent image direction's continuous
cost alone is 117.23 bits, above the 113.21-bit budget. This identifies
where that control fails before any rounding loss is charged.

**Exact remaining failure point.** A cofinal bound on the selected
image's arithmetic placement and the two terms of (CVP) is unproved.
(F) and (N) give a concrete source recursion for studying the rounding
term, but they do not bound the real section or force the image away
from an integer-root line. The original primitive-complement question
has been reorganized without being solved. Another list of short rows
would not supply this missing estimate.
