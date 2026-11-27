---
name: theory/g1_tower/L3363_full_prefix_repetition_certificates/_proof
desc: "A repeated expanding rational shadow yields an exact full-prefix affine certificate whose complete content and paid asymptotics separate two H1 schedules."
tags: []
sources: []
created: 2026-10-27T15:56:59Z
updated: 2026-10-27T15:56:59Z
---

# theory/g1_tower/L3363_full_prefix_repetition_certificates/_proof

Let a be odd and eta in {1,-1}. The shortcut map sends odd x to
(a*x+eta)/2 and even x to x/2. In the chart R=(a-2)x+eta, a
formal parity word acts by aR/2 at a one and (R+eta)/2 at a zero.
Let d_t be its finite remaining run of ones at time t. The full real
envelope is R_t>=2^d_t, including R_t>=1 at even times. A time t is
present-dominated when phi(t)=3d_t-2t is at least every future score.
Tending H1 means the depths at these times tend to infinity.

At odd ordinal m, let e_m be the following even gap (e_0 is the
initial gap), J_m=sum_(i<=m)e_i and J_-1=0. Retain

    f_m=eta*2^J_(m-1)*(2^e_m-1),
    S_m=sum_(i<=m) f_i*(2/a)^i,
    V_m=R_(m+J_m), Y=R_0.

Then Y+S_m=2^(m+J_m)*V_m/a^m. All formulas retain f_0 and
the complete original prefix. Both kinds of step recur in the words
considered below. Their compatible dyadic chart bank is beta=-f(2/a).
An arbitrary real initial Y need not equal beta.

## Expanding bounded rational shadows

For d>=2 the positive-three block 1^d0 has multiplier
lambda_d=3^d/2^(d+1)>1 and fixed chart
B_d=-2^d/(3^d-2^(d+1)). The corresponding seed is B_d-1.
The denominator is odd and direct parity iteration gives exactly the
cycle 1^d0. For d=2 it is the integer cycle -5,-7,-10; for d>=3
every state lies strictly between -4 and -1. Indeed its charts are
(3/2)^j*B_d for 0<=j<=d, and their absolute values are below
3 because 3^d>3*2^d for d>=3. After the final zero the chart
returns to B_d. Despite bounded states, a nearby real chart error
is multiplied by lambda_d at each block, so it expands.

Consider consecutive stages (1^d0)^r_d, d=2,3,..., with r_d>=8,
starting at the single real bank Y=4. Since lambda_d>=9/8 and
(9/8)^8>2, the depth envelope propagates from 2^d to 2^(d+1).
Scores at run starts strictly decrease. A present-dominated time
j steps into a run obeys 5j<=2d+2 by comparison with the next
start, so its remaining depth is at least (3d-2)/5. Even times
are dominated by the next run start. Thus the whole word has
tending H1. The choices r_d may be arbitrarily large, even compared
with log of the real stage-entry state. No general contraction
conclusion follows from a long bounded rational shadow.

## Full-prefix repetition form and its price


The expanding shadow is useful precisely because its chart root is negative.
Write the chart map of the complete prefix as

    R_t=(a^O Y+B_t)/2^t, t=O+E.

Suppose the next r blocks are 1^d0. Put D=a^d-2^(d+1), positive for the
tested a=3,d>=2 and a=5,d>=2. The full-prefix form is

    F(Y)=D a^O Y+D B_t+eta 2^(t+d).                (1)

Iteration of the block map, or its exact geometric sum, proves that any
compatible original bank satisfies 2^K | F(Y), K=t+r(d+1). The same form
is the source image of P(q)=1-2q^d at cutoff n=O+d: through the r copies,

    f(q)=f_prefix(q)+eta 2^E q^(O+d)/(1-2q^d)

up to the first omitted tail deposit. This verifies its source-space origin.
The stronger first-mismatch precision can also be retained; K is enough here.

For the consecutive-depth schedules defined here and d>=3, the COMPLETE gcd
of the two coefficients in (1) is exactly a^(d-1), for a=3 or 5. First,
gcd(D,D B_t+eta 2^(t+d))=1, so the gcd divides a^O. The last prefix block has
depth d-1 and ends in an even step, giving

    B_t=a^(d-1) B_(t-d)+eta 2^(t-1),
    D B_t+eta 2^(t+d)
      =a^(d-1)(D B_(t-d)+eta a 2^(t-1)).

There is a preceding even step, so B_(t-d) is a unit modulo a. The bracket is
a unit modulo a, proving the exact exponent. At d=2 with empty prefix the
content is 1. This is endpoint coefficient content of this explicitly given
affine image, not a conjectural divisor of all determinants.

The paid source coefficient norm, after complete odd division g, is

    D_n(P)/g = a^O(a^d+2^(d+1))/g.                 (2)

The source price is the original |Y|+|S_n|, not a restarted local bank. For
a=3,eta=1 all deposits occur after at least two odds per even. The r-th deposit
has real weight at most (1/2)(8/9)^r. Hence 0<=S_n<=4. For Y=4 and d>=3,
(2) is 3^(O+1)(1+2^(d+1)/3^d), and the paid margin is exactly

    E-(log2 3-1)O+r_d(d+1)+O(1),                 (3)

where the error is uniformly bounded, not an unpriced prefix term.

For r_d=8, O=4d(d-1)-8 and E=8(d-2). Thus this particular form's paid margin
is -4(log2 3-1)d^2+O(d), tending to minus infinity. All odd content has been
removed. Allowing the exact extra O(d) bits at the next mismatch does not
change that conclusion. This proves failure of this repeated-block repair on
that schedule, not failure of its other primitive certificates.

Indeed the pulled-back root repeats 1^d0 forever after this prefix,
whereas the next word stage begins 1^(d+1)0. Their first disagreement
is after K+d matching parities. The coefficient of Y in the primitive
form is odd, so these give exactly d extra valuation bits; they cannot
cancel the negative quadratic term.

For r_d=2^(d+1), O=(d-2)r_d and E=r_d-8. Equation (3) instead gives

    [(2-log2 3)d+2 log2 3] 2^(d+1)+O(1) -> infinity.

For any other fixed positive Y, only the bounded error in (3) changes. Thus
this is a valid same-positive-bank exclusion for that special schedule and
shows why a bounded expanding rational shadow need not obstruct a supplier.
It is a repetition specialization, not an arbitrary-H1 replacement. The
tests computed every coefficient gcd, pulled-back rational root, parity
prefix, full coefficient norm and full source price. With eta=-1 the roots
are positive and need the actual admissibility check; the d=2 root is the
inhabited cycle bank Y=4. With a=5 the chart is 3x+1, and membership in its
positive integer residue class remains required.


## The precision deduction

For completeness, iterating the block map gives

    D*a^(dr)*(a^O*Y+B_t)+eta*a^(dr)*2^(t+d)
       =2^K*(D*R_(t+r(d+1))+eta*2^d).

At a compatible integral bank the right side is divisible by 2^K;
a is odd, so the full-prefix form on the left before the factor
a^(dr) has that precision. Equivalently the compatible dyadic bank
satisfies it. The equation proves precision without treating the
coefficient gcd as a determinant gcd.

The bounded error in the paid margin includes the constant difference
between (O+1)log2(3) and O log2(3), the bounded source price and
log2(1+2^(d+1)/3^d). For the exponential schedule,
sum_(k=2..d-1) k*2^(k+1)=(d-2)2^(d+1) and
sum_(k=2..d-1)2^(k+1)=2^(d+1)-8, proving the displayed
asymptotic exactly. Failure on r_d=8 is failure of this specified
form, not an upper bound on all possible certificates.


## Verification standing

Author-recorded. The infinite deductions use the written argument; finite checks do not prove the remaining H1 supplier. No external unexamined result is used as a premise.
