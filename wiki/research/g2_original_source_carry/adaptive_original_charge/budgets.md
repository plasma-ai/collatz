---
name: research/g2_original_source_carry/adaptive_original_charge/budgets
title: Exact failures and repairs of original-size budgets
desc: Reached equal-slope and rising-slope edges defeat one-block charges; first-passage grouping preserves a margin while the original completion-rate input stays open.
tags: []
sources: []
created: 2026-10-28T08:40:00Z
updated: 2026-10-28T10:34:10Z
---

# Exact failures and repairs of original-size budgets

***

All finite examples below concern the positive shortcut map. Set
I=110, W_r=I^r0, P=11110110111011011110 and
HEAD=P W8 W8 W16 W32. At F retain m=(129n-239)/256 from the
original n, with y=(43/6912)(x+5)-1/27.

## The exact budget and its unpaid term

At a W boundary write X=x+5 and y=aX+q. A whole W_r block has

    X'=HX+5/2,       H=3^(2r)/2^(3r+1),
    y'+1=G(y+1+A),  a'=aG/H,

where G is the actual source homogeneous product and A its pre-step
even deposit. A nonnegative remaining-deposit budget V would suffice if

    A+V(next)/G<=V(now).                           (1)

Division by the accumulated original source product makes (1)
telescope. It is not enough to pay each block with a new constant.
For a single block the binary guard X>=2^(3r) gives A<2^(3r+1)<=2X,
since 1/P_y(s)<=2^s. This useful size bound loses the original product
between blocks and does not itself sum the whole future.

For V=C a^theta X, the leading multiplier in V(next)/G is
(a'/a)^(theta-1). Write a=(43/256)3^delta. Exact reached edges give:

| Path from F | Final edge delta | Final edge q to q' | Source word on that edge |
| --- | --- | --- | --- |
| W12 W8 | -10 to -10 | 44171/59049 to 457514/59049 | 1100110101110111101110001 |
| W6 W20 W7 | -13 to -12 | 22659938/1594323 to 33288758/531441 | 0110101111111111010100 |

On the first edge a'=a and G=H, so every positive function f of slope
alone has margin

    f(a)X-f(a')X'/G=-(5/2)f(a)/H<0.

No constant can make this margin pay A>0. On the second edge a'/a=3;
every theta>1 has a negative leading coefficient, so an additive
correction depending only on the two displayed states cannot repair
the margin uniformly over arbitrarily large originals in the same
cylinder. A decreasing edge such as F W6 gives the corresponding
failure for theta<1. The case theta=1 cancels the leading term and
leaves the positive input-center deposit unpaid.

The witnesses are ordinary three-divisible positive originals of
890 and 1010 bits, obtained from HEAD, the displayed path and I^6,
then twice-length zero padding. Each has full input D=12 and retains
the same paid m throughout. They are not global divergent minima.

## An intercept repair and its exact scope

For R=(q+1)/a=b/a-4, substitution gives

    R'=H(R+A/a)-5/2.                              (2)

Since C6=1339332/7153 and (5/2)/(H6-1)=C6-4, R>=C6-4 makes
R nondecreasing on every W_r. F reaches this region using its actual
first source-even deposit 2/3. Monotonicity nevertheless does not pay
the candidate V=C aX/R from local guards alone.

For a fixed positive x obtained by the completion on W6 I^6, take
y=1, a=43/(256*3^h) and q=1-a(x+5). For sufficiently large h,
0<q<1 with odd denominator; this is an actual paid cyclic source and
the entire local input guard holds. R increases on W6, but aX/R
tends to zero while the first source-even deposit is 2/3. Every fixed
C fails. The evidence checks h=256 and complete input D=6.

A second local family fixes its intercept. Put

    u=-5*3^(-12) modulo2^19,
    x+5=2^18 u 3^h,   a=43/(256*3^h),
    q=1-43*2^10 u=-2059068415,
    h=0 modulo2^17.

Then y=a(x+5)+q=1, the complete local word W6 I^6 holds, and the
finite forward J9-floor holds. The quadratic budget a^2 X tends to
zero. These examples refute only an implication from those local
guards and a finite floor. They are not claimed reachable from F;
the whole original history and complete minimum remain possible inputs
to a stronger charge.

## What adaptive grouping repairs

At W boundaries, group until the first strict fall of the comparison
slope, so lambda=a_next/a<=1/3. For the entire group write
X_next=HX+B, with 0<=B/H<=C6-4. Then V=a^2X obeys

    V-V_next/G=a^2((1-lambda)X-lambda B/H)>=V/2.

This repairs the equal- and rising-slope intermediate edges. Tests
on (W12 W8)^12, (W6 W20 W7)^12 and
(W6 W7 W8 W12 W20 W32)^8 give respectively 21,33,44 completed
boundary groups, largest gaps 62,61,97, each retaining its original.
A complete future envelope using two consecutive groups would also
imply H2, but its boundedness is not supplied by these finite counts.

[[theory/g2_divergence/L4696_first_passage_source_charge/_index|All-step first passages improve this construction]]:
each final source step is even, local source deposits have the complete
W-input bound 21536607/7153, and the corresponding tests have
86,169,287 groups, largest gaps 76,53,75. The gain floor is 1/12,
not a number above one. The original-normalized missing cost for this
quadratic budget is exactly a geometric source completion rate. It
remains unproved for one originally paid source under the arbitrary
minimum. [[theory/g2_divergence/L4699_relative_source_deposit_budget/_index|The relative-cost product budget allows rising slopes and needs only a summable majorant]],
which also remains unsupplied; the [relative-cost account](relative_costs.md)
states its tested first-reset input and exact continuation gap.

The constant W-input bound cannot simply be inferred from bounded
full D and a finite floor. The positive completion of
I^(8k) 0^k I^6 has full D=6 and that finite floor, but the local input
deposit at the long even gap is 2^k-1. The finite tests use
k=4,12,24,48. The input-size reciprocal estimate in L4696 does apply
to arbitrary divergent inputs using L6000; this is a repair of the
input estimate, not of source selection or H2 transfer.

## Scope of other proposed repairs

Changing the initial comparison slope leaves the source and price
unchanged. If both sources have finite completions, choosing
alpha>Lambda(m)/Lambda(n) makes completed carry negative. Conversely
cofinal negative carry against a divergent input already implies
source divergence. This conditional choice cannot be used to select
a divergent source without supplying its completion bound.

Independent clocks preserve a_(s,t)P_x(t)/P_y(s)=a0. A proposed
dense multiplicative approximation does not change the coefficient
of the same propagated original comparison. A logarithmic-form route
would separately need justified algebraicity and an appropriate error
bound; neither premise is supplied here.

Capped late-cut inverse searches are discovery experiments, not
nonexistence or probability theorems. No branching-walk speed,
exponential paid-meeting probability or Borel--Cantelli hypothesis is
proved. Encoding an original by its entire parity word does not remove
its arithmetic information. The exact obstructions here leave other
paid originals, true common futures and an unbounded-state output
theorem open.
