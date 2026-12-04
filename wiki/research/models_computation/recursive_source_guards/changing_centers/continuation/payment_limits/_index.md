---
name: research/models_computation/recursive_source_guards/changing_centers/continuation/payment_limits
desc: "Formal-cover and formal-capture limits, actual positive-carry donor exits, and the precise open cumulative-charge and joint-bank bounds."
tags: []
sources: []
created: "2026-10-28T18:05:00Z"
updated: 2026-10-28T18:11:13Z
---

# research/models_computation/recursive_source_guards/changing_centers/continuation/payment_limits

[[research/models_computation/recursive_source_guards/changing_centers/continuation/_index|..]]

[[research/models_computation/recursive_source_guards/changing_centers/continuation/payment_limits/binary_avoidance|binary_avoidance]]: Strict real windows, exact least lifts, and the repeated-factor obstruction for the open 243/128 binary-block problem; two transported congruences give one bound.

[[research/models_computation/recursive_source_guards/changing_centers/continuation/payment_limits/evidence/_index|evidence/]]: Exact finite evidence for the terminal invariant, formal-guard parameter map, positive-carry donor exits, grammar holes, and binary-block repetition limits.

***

## Position in the complete argument

The [[research/models_computation/recursive_source_guards/changing_centers/continuation/_index|conditional fixed-original sketch]] aims at native
payment below an unchanged original rank R, followed by strong induction.
Formal equality with a power donor is one sufficient witness; literal
merger and rank descent remain valid alternatives. General entry,
universal original-priced payment and exhaustion are open. The complete
supplier has not been made strictly weaker than the Collatz conjecture.

Two scoped obstructions sharpen the remaining task.
[[theory/models_computation/source_elimination/L10014_finite_formal_guard_obstruction/_index|L10014 excludes a finite clopen formal guard cover]],
while leaving integer avoidance of the closed blocked set open.
[[theory/models_computation/source_elimination/L10013_positive_bank_formal_nonmerger/_index|L10013 gives a terminating source with no positive-power formal merger at any clock]].
The latter is outside the large original progression and has already
paid before positive carry. Neither result refutes an argument restricted
to unpaid positive originals or the early joint-bank mechanism.

All closed results on this page are author-recorded. The
[evidence](evidence/_index.md) recomputes the finite original witnesses.

## Settled and unsettled relative banks

Under H(R), freeze the finite affordable bank from
[[theory/models_computation/source_elimination/L10010_relative_bank_coverage/_index|L10010's conditional consumers]].
For each relation u*z=v*x+c put F=(2u-c)/v and H=max(u,v,abs(c),1).
After every donor has settled in {1,2},

    F=x+(u/v)*(2-z)>=x.

If H<=L, then x<=(2u+abs(c))/v<=3L. Hence the bounded-height payment
consumer needs 3L+1<R. An upper rate H<=K*3^(gamma*t) at arbitrarily
late unpaid clocks, gamma<1/8, contradicts the unpaid odd-frequency
lower bound. The upper rate remains an arithmetic premise.

Before settlement, small height can encode cancellation of two large
integers: for every A>=4, x=3^A-10 and z=3^(A-1)-1 satisfy
3z=x+7 with H=7. Thus the late value estimate x<=3H does not hold
throughout the bank's life. The twelve retained finite tests of
min H<=A^32 occur in this earlier regime. They remain finite successes,
not tests of the arbitrarily-late premise. No universal impossibility
of an early bank argument follows from the settled calculation.

## Positive-carry donor and its actual departures

At a first positive carry clock tau, write

    2^tau*x=3^M+C,  0<C<2^(tau-1).

The integer C is cheap when tau<N-1, but its parity differs from the
source numerator: C is odd and 3^M+C is even. Copying its native
trajectory into that numerator is invalid. For tau>=3 an integral
repair chooses b congruent to M modulo 2^(tau-2) and puts

    z=(3^b+C)/2^tau,
    x-z=3^b*(3^(M-b)-1)/2^tau.

Positivity and the original price of z must still be checked. Choosing
b from the current congruence does not choose a future source bit.

The following frozen originals all use A=121033243190+125524238436*j
and N=3(A-2)/2, with 2^(N-1)<R<2^N as supplied by L5511. They have
v2(A-6)=m-2, hence exactly m common native steps with 719=3^6-10.

| m | Fixed j | Next cycle-center exit | Later payment (t,d) |
| --- | --- | --- | --- |
| 44 | 1460434295700 | 45 | (337,-5) |
| 76 | 9235187620065221204884 | 79 | (110,3) |
| 108 | 4823583121608927645314939804564 | 109 | (212,-11) |

At source clock 25, o=13 and C=12143653. The choice b=19 gives
z=(3^19+C)/2^25=35, whose canonical rank is 16. It reaches 1 in
ten steps, when the original source is

    x_35=1+3^22*(3^(A-6)-1)/2^35.

This difference has binary valuation m-35 and positive 3-adic
valuation. From clock 35 through m-2 the donor is in {1,2} and the
source rank is x+1 or x/2+1, respectively. It exceeds R throughout
that interval: 3^12>2^19 and 19*floor(A/12)>N+m+2 give an exact
lower bound without constructing 3^A. This is not an exclusion of
every possible payment before clock 35.

At clock m the source first disagrees with the chosen donor's cycle
phase; its new cycle center is 1. The next exit and the later payments
are in the table. Every payment is an actual equal-coefficient and
equal-constant native merger with donor exponent A+d, and
1<=A+d<N-1 prices its positive head below the same original R.
The assets retain the full finite words and fixed input integers.

Thus donor convergence does not itself witness a current source-rank
payment or equality with that donor. Eventual source payment from
this construction remains open; all three tests eventually pay by
the separate recorded witness. A bound on cumulative departures is
still needed.

## Exact charge for two cheap centers

For the actual source parity p_t choose z_t=2-p_t in {1,2} and put
D_t=x_t-z_t. Direct native algebra gives

    D_(t+1)=3^p_t*D_t/2+b_t,
    b_t=p_t+p_(t+1)-1,
    sum_(s<t) b_s=2o_t-t+p_t-p_0.

An OO departure contributes +1, an EE departure -1, and an alternating
step zero. These centers always have rank 2; the displayed identity
does not bound the signed charge. A recurrent bound on that sum by
gamma*t+C with gamma<1/4 would give o_t<=(1+gamma)t/2+O(1), contradicting
the unpaid lower bound o_t>=(5/8)(t-log2 x_0) under H(R), R>=34.
For this construction the missing charge estimate is exactly a
pointwise odd-frequency estimate. Bounded center heights add no such
inequality. This is not a reduction of every possible bank argument
to this particular charge.

For the odd map (a*x+epsilon)/2 the same algebra instead gives

    D_(t+1)=a^p_t*D_t/2+p_(t+1)-1+p_t*(a+epsilon-2)/2.

The evidence checks the positive 3x-1 cycles through 5 and 17 and the
positive 5x+1 cycles through 1,13,17. They satisfy these identities
without a generic payment conclusion. Positivity, actual native parity,
and the specific 3x+1 terminal cycle remain essential to the consumer.

## Why the positive-carry grammar is not a descent variable

Let G_0={-1} and G_(t+1)=G_t union {3c+2^t:c in G_t}. For positive
odd C, its last odd step s<t has predecessor (C-2^s)/3. A negative
odd predecessor can only be -1; otherwise it is a smaller positive
integer. Therefore membership has the exact finite recursion

    C in G_t iff some 1<=s<t has (C-2^s)/3 in G_s,
    with 3 dividing C-2^s and C-2^s>=-3.

It suffices to take s<=floor(log2(C+3)); also
max G_s=3^(s-1)-2^s for s>=1. The last formula follows by taking
E at the first clock and every later step O. No negative odd element
other than -1 is reachable: O at clock zero makes an even constant,
and subsequent steps preserve its parity; while an odd negative value
other than -1 cannot be created from a negative predecessor.

From the prefix OOOOEEEEOOEEEEO at (t,c)=(15,109), the odd exits
C_v=327+2^v for 15<=v<=33 are captured only for v=16,18; the other
tested constants are holes at every clock. From (16,33095), capture
occurs for v=17,26 among 16<=v<=34, and the other constants are holes.
The deduplicated noncapture states from 109 at depths 1 through 14
number 2,3,5,8,14,26,50,97,189,368,713,1380,2675,5193. At depth 14,
4700 are holes at every clock. These are finite states and finite
word lifts; they are not a single positive infinite survivor.

The recursion supplies a finite membership test, not well-foundedness
of unpaid original paths. The rank and payment alternatives still
depend on the retained power 3^A. A successful return bound must use
that arithmetic information, rather than the size of C alone.
