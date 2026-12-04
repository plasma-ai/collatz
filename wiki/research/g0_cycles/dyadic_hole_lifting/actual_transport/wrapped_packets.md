---
name: research/g0_cycles/dyadic_hole_lifting/actual_transport/wrapped_packets
desc: "Wrapped affine responses and an elementary binary-packet bound, with their exact limitations."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# research/g0_cycles/dyadic_hole_lifting/actual_transport/wrapped_packets

***

Standing: the identities and the binary-packet lemma below are elementary
author proofs. The required long-terminal exclusion is open. No external
source proof, accepted integer coverage, or effective asymptotic result is
claimed.

## Wrapped coordinates at a physical gap

Fix an actual normalized comparison Z=sum gamma_i x_i. Split its labels
at a cut l in a nonclosing gap. Express labels on the left forward from
x0 and labels on the right backward from the closing edge:

    x_i=mu_i*x0+b_i                       (left),
    x_t=Q*v_t*x0+a_t, Q=2^k              (right),
    v_t=2^(S_(t,K-1))/3^(K-t).

The backward constant a_t is retained in full. Set

    A=sum_left gamma_i mu_i,
    T=sum_right gamma_t v_t,
    B=sum_left gamma_i b_i+sum_right gamma_t a_t,
    U=A+Q*T.

Then Z=U*x0+B exactly. The all-forward slopes obey
Lambda_right=rho*Q*T and Lambda=A+rho*Q*T. Therefore the response in
this gap, in the reference at zero, is exactly

    w=P*Lambda+Lambda_right/3=P*(A+Q*T)=P*U,

using P=rho/[3(1-rho)]. At a free block beginning at r the amplitude is
P*U/mu_(0,r).

If U=0, then Z=B is in Z[1/6]. For an actual difference of normalized
forms DZ is an even integer. Since D is prime to six, Z is in 2Z.
Thus **a zero wrapped slope at even one gap cannot be a distinct close
actual gap**. This does not require dropping B or proving it zero.

A necessary negative control is 3*x_(K-1)-Q*x0=-1. Its response is zero,
but its retained constant is -1. It is not an actual normalized gap:
its numerator over D is odd. Thus the alias argument really uses the
original normalization, not merely a formal affine closing relation.

For nonzero U, the problem is quantitative. To use PSB on g selected
physical blocks one needs |P*U/mu_(0,r)|>=8(81/16)^g. Backward rewriting
does not prove that inequality. On a long terminal arc the exponents in
v_t and a_t can have length O(K), and the coefficients gamma_i contain
the actual remote dyadic height differences and primitive divisors.
There is no proved O(log K) projective-height bound for U. A fixed-epsilon
S-unit loss with log Q_projective=O(K) need not beat h~log K.

## First test on the retained long return

The literal K306,E485 source and actual forms are retained by the
actual_transport owner. The presentations are (9,153,283) and
(5,154,284); both primitive divisors are 1, and units are 1/972 and
1/1458. The full residual is the held original-pair projection with
nonunit scalar 25185954575304774473045/486. That scalar is never
replaced by a unit.

The exact calculation in `wrapped_responses.py` gives these diagnostic
log2 amplitudes at gap starts (printed logarithms are descriptive only;
all identities are checked with exact rationals):

| Gap | log2 absolute response amplitude |
| --- | ---: |
| 9 to 153 | 73.3442 |
| 154 to 283 | 14.5247 |
| after 284 | -61.5205 |

The first long gap has the useful response; using the after-support
response alone would miss it. The gap itself has log2 absolute value
78.7948, so it is not a close-gap counterexample. Both long-cut wrapped
slopes are nonzero. Twelve frozen-recipe block-permutation changes agree
exactly with the predicted response.

This tests the wrapped-coordinate identity on a long return. It
does not establish the required uniform lower bound or classify a quiet
long-terminal comparison.

## A second repair: local binary packets

This separates the local ternary variation from arbitrarily large binary
coefficient scales without assuming that the *whole* coefficient is local.

Let z_j=epsilon_j*2^p_j*3^q_j, j=1,...,n, and let
V=max q_j-min q_j. Put B=floor(log2(2*n*3^V))+1. Sort by p_j and split
into maximal packets, joining successive exponents when their gap is at
most B. Each packet's binary span is at most (n-1)B.

Suppose the highest packet with nonzero total has smallest binary exponent
u, and let q_min=min q_j over the entire tuple. Its sum is a nonzero
integer multiple of 2^u*3^q_min, so has modulus at least that quantity.
All lower packets together have modulus at most

    n*3^V*2^(-B) * 2^u*3^q_min < (1/2)*2^u*3^q_min.

Higher packets have sum zero by definition. Consequently

    |sum z_j| >= (1/2)*2^u*3^q_min.                    (BP)

If every packet sums to zero, so does the full tuple. No S-unit theorem
is used. Negative binary or ternary exponents are handled by the displayed
common factor. Terms of a raw canonical cluster expansion have local
ternary range <= cluster length + |t1-t2|, while their binary exponents
can be global. The raw term count stays at most 24 after multiplying by
both actual primitive divisors.

The first test checks (BP), including its exact grouping and denominator,
on 99 clusters in 55 retained examples: all 48 LOW comparisons, all six
large-divisor comparisons, and the long return above. The latter's
clusters (153,154) and (283,284) have zero slopes through two vanishing
packets each. The lower cluster (5,9) has two nonzero packets, with binary
exponent ranges [-8,-1] and [68,75]. Its high packet explains the large
first-gap amplitude rather than postulating local coefficient height.

The stronger inference that this makes a complete cluster coefficient
have local rational height is **false**. Even two one-term packets can
sum to 2^m-1, of height m, for arbitrarily large m. The long witness's
actual lower coefficient is precisely 2^76-1. Discarding the lower
packet is not an exact identity. Nor does dividing (BP) by a potentially
large nonunit G=g1*g2 give an adequate absolute amplitude automatically.

Thus the tested reopener is to retain the packets and the primitive
denominators and analyze their exact matching across the initial and
terminal clusters. The concrete remaining predicate is:

    On actual strict-original-free, nonaligned quiet long-arc recipes,
    does a nonzero high packet force a PSB-sized response on some gap,
    or do exact packet cancellations force a previously paid original
    projection/alias with its actual scalar?

This predicate is open. The first test supports the bookkeeping and shows
which packets supply the long witness's response; it does not prove the
predicate. Minimal S-unit relations can be used provisionally to
classify cross-label exact cancellations, but their qualified source
standing and all affine constants must remain.

## Consequence and boundary

The conditional LOW response proof does not need ARB. B-G2 still needs the
quantitative packet/primitive-divisor step just stated, or a different
uniform estimate. The wrapped identity closes only its exact-zero branch.
Unmatched aligned forms and one-law assembly are separate. The complete
integral full-return supplier is still L526 in equivalent form. None of
these rational-law deductions excludes a fixed positive integer cycle.

No recognized published open-problem implication for the nonzero wrapped
slope or packet predicate is known here. A resemblance to a logarithmic
form is not a proved reduction, in either direction.
