---
name: research/g0_cycles/integer_cycle_divisibility/limitations
title: "Exact failures, repairs, and controls"
desc: "Counterexamples to projected suppliers, their surviving repairs, the role of integer closure, and the exact limits of residual elimination."
tags: []
sources: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T13:00:36Z
---

# Exact failures, repairs, and controls

***

## Failure points and their standing

| Proposed link | Standing and precise failure | What survives |
| --- | --- | --- |
| Norm divisibility implies integer closure | False: L1096 has positive point 1079/233 and Delta dividing the six-free norm | Keep the selected conductor prime or use the norm only as a necessary condition |
| Integral grouped field coordinates imply an integral orbit when gcd(A,K)>1 | False: L1097 has point 133/59 and nonnegative integral grouped coordinates | Retain all word positions; use the torsion carrier or all-cell word coordinates |
| Adding Delta to the principal ideal repairs the noncoprime loss | False as a repair: Delta is already in that ideal | A larger carrier is needed |
| Every sufficiently wide-spread word defeats the exact norm bound | False: the A=13,K=8 word below has odd norm 1217<1631 and spread greater than four | A failed sample cannot rule out all norm certificates |
| One-arc energy is uniformly at most 5.51 | False: its upper envelope tends to 9 at A=2K-1 | Compare the energy with the cell-dependent conductor; L1093 does so |
| A proposed integer quotient makes every local head nonzero | False: the A=7,K=4 example below has a zero local head but fails the full tail equation | L1090 proves nonvanishing for the actual quotient of the same complete word |
| One noncoprime transform recovers the original denominator | False: L1091's A=55,K=33 example loses a factor 23 | Two adjacent transforms recover it exactly |
| The transform preserves positivity | False under positivity alone: the A=9,K=5 rational example below has one negative transformed entry | L1098 proves positivity under the near sign condition; source closure remains open |
| Bounded jumps supply a uniform cycle exclusion | Open: L1092 bounds K only after fixing g and J_h | Construct a decreasing positive-integer operation or a contradiction for unbounded complexity |

The first two failures have exact witnesses in
[[theory/g0_cycles/L1096_norm_divisibility_without_integrality/_index|L1096]]
and [[theory/g0_cycles/L1097_noncoprime_grouped_coordinate_loss/_index|L1097]].
The wide-spread word is `q=(0,1,2,3,4,7,9,11)` at (A,K)=(13,8), with
odd norm 1217 and odd-entry spread 59443/10433. These failures refute only
their displayed premises. None is a nontrivial positive integer cycle.

## Local heads and the actual full tail

At `A=7,K=4,q=(0,1,5,6)`, put `C=(0,1,3,5)` and take the
cleared jump coefficients in word order `b=(1,-6,4,2)`. The artificial
integer choice Q=1 makes

    (3Q+1)3-6*2=0.

But the full transformed numerator is 79, while Delta=47. The actual
quotient is 79/47 and this head is 288/47. The periodic point is 205/47.
Thus the local claim cannot be used without the remaining tail equation.

[[theory/g0_cycles/L1090_full_tail_head_nonvanishing/_index|L1090 repairs
that exact link]]. In its notation every head equals a scaled actual
transformed orbit entry. If an entry vanished, two odd entries would differ
by a power of two; their two-adic valuations force equality. A genuine
return then has proportional odd and total counts, contrary to Ah-Ku=g>0.
This works for rational and negative orbits as well, so the identity alone
is not an integer-cycle exclusion.

There is no zero-head cluster left to turn into a shorter return for this
transform. The unresolved issue is its coefficient complexity and whether
it can represent a simpler positive integer word. At
`A=9,K=5,q=(0,1,2,3,4)`, the clearing S=4 gives

    x=(-116,364,542,541,473)/269.

All original odd entries are positive. This disproves positivity
preservation under positivity alone. [[theory/g0_cycles/L1098_near_far_cycle_dichotomy/_index|L1098 supplies a sign-based repair]]:
the cell is far, while all near-cell transformed entries are positive.
The [[research/g0_cycles/integer_cycle_divisibility/near_far_reduction|near-cell source analysis]]
still rules out replacing signed sources by nonnegative ones without an
additional argument.

## Nonunit forward residuals: a different arithmetic test

Consider odd-to-odd valuation words consisting of p entries equal to 3
followed by q entries equal to 1, with p,q>=1. Here A=3p+q and K=p+q.
Geometric summation gives

    rho=3^q(8^p-3^p)/5+8^p(3^q-2^q),
    Delta=8^p2^q-3^(p+q),
    5rho-Delta=6*8^p(3^q-2^q).

Therefore `Delta|rho` implies `Delta|(3^q-2^q)`. This remains true
when 5 divides Delta: the cancelled factor is 6*8^p, which is a unit
modulo Delta. The converse fails at p=1,q=2, where Delta=5 and rho=49.

This forward residual need not be a unit multiple of the original word
class. At p=3,q=2 one has Delta=1805 and rho=3433, and assumed closure
would imply Delta|5. Yet `gcd(rho,Delta)=1` and `gcd(5,Delta)=5`.
The scalar residual already contradicts `0<5<Delta`, while its degree-five
field norm is `5^5=3125>Delta`. The direct scalar arithmetic carries
information the norm-size comparison misses. This example lies outside
A<2K; it is a control on elimination, not a new hard cycle case.

The three-block extension is [[theory/g0_cycles/L1099_three_valuation_block_exclusion/_index|excluded by L1099]], with the
published logarithmic bound at its stated qualification. [[theory/g0_cycles/L1100_fixed_conductor_residual_transport/_index|L1100 retains the exact first residual decrease and next correction]].
The [[research/g0_cycles/integer_cycle_divisibility/residual_reduction|paired-target analysis]]
shows why that correction is not an iterable integer-cycle descent. No
arbitrary-word reduction or bound on complexity is supplied.

## Orders, arcs, and an invalid geometric compression

At (A,K)=(8,5), the standard prefixes are `E=(0,2,3,5,6)`.
Lowering the word-order interval [1,4) gives `q=(0,1,2,4,6)`.
The lowered positions contain a gap of two, so they are not a run of
consecutive actual odd steps. A geometric 2/3 sum appropriate for a
minimal-descent valley does not describe every such word-order interval.
An interval in word order is also generally many components in level order.

The one-arc and two-arc theorems count level-order components of a binary
decoration, with their seam formulas intact. They neither prove a
word-order-interval theorem nor identify two arcs with m=2. Arbitrary-height
transforms have at most J_h+g nonzero terms, with possible boundary
cancellation; equality is not automatic.

## Controls and the oriented integer step

The evidence replays the 3x-1 cycles through 5 and 17, the negative 3x+1
cycles through -1,-5,-17, and the 5x+1 cycles through 13 and 17. It also
replays the rational 3x+1 point 19/5 and the corresponding 3x+5 integer
cycle through 19. All checks use literal trajectories of the same points.

The negative 3x+1 cycles, and the positive 3x-1 cycles obtained by sign
change, have negative conductor. They are compatible with the sign-blind
norm condition. The positive block-height step uses positive a_i and
positive `A ln2-K ln3`; that argument does not apply to them. The
ordered quantitative chain uses `A/K>log_2 3`, which likewise fails.
The K=1 control -1 has no proper transformed head.

The 5x+1 cycles through 13 and 17 have A=7,K=3 and respectively
`q=(0,1,2)` and `q=(0,1,4)`. Their equations use five instead of three;
they violate the positive 3x+1 integer range A<2K. In particular the
17-cycle is a literal one-arc binary decoration, but lies outside the
theorem's hypotheses.

The positive rational 3x+1 word 11100 has point 19/5. It is a one-arc
decoration at A=5,K=3 with level set {0,2}. Its wrapping numerator I=7
is not divisible by Delta=5. Scaling by five gives the actual 3x+5 integer
cycle through 19; that closure gives only `Delta|5I`, not `Delta|I`.
For an odd-offset map 3x+d, the transformed source is d b, and its
coefficient sum is |d|W. Dropping d would insert a false integer premise.

The full-tail nonvanishing identity deliberately survives all these
controls. Denominator one is used later, when a nonzero rational head is
replaced by a nonzero integer divisible by a specified power of two, and
when the actual quotient Q must have |Q|>=1. Positivity supplies the
oriented size comparison. Neither a density statement nor a rational
periodic word substitutes for both hypotheses.
