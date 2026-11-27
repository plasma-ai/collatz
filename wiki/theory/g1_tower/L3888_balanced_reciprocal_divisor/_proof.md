---
name: theory/g1_tower/L3888_balanced_reciprocal_divisor/_proof
desc: Balanced products of reciprocal differences erase source dependence; a finite source mark retains a shifted pole with its own precision cost.
tags: []
sources: []
created: 2026-10-28T01:33:20Z
updated: 2026-10-28T01:33:20Z
---

# theory/g1_tower/L3888_balanced_reciprocal_divisor/_proof

This is an author argument at the signed supplier in L527, not a proof of
L527, U or the normalized-path exclusion. It tests a concrete repair of
the alternating quotient in [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/_index|joining bank quotients]]. The original
positive integer and every complete gap word stay fixed. It neither
excludes all signed auxiliaries nor promotes a finite realizer to an
infinite integer orbit.

## The attempted consumer

The alternating product of adjacent reciprocal increments cancels
intermediate banks but is not automatically close to one. A proposed
repair is to use nonadjacent increments, arranged in a closed graph, to
obtain both exact cancellation and controlled closeness to one. A useful
output would also have to retain a source-dependent nonzero integer
numerator, enough original dyadic precision, and affordable complete
denominators. These requirements cannot be dropped just because the
resulting rational function is small in two absolute values.

Write the complete prefix identity as

    2^N_i m_i = 3^S_i M+B_i,
    Q_i=B_i/3^S_i, z_i(X)=X+Q_i, R_i(X)=1/z_i(X).

Here Q_0=0, Q_0<Q_1<... and

    Q_(i+1)-Q_i=2^N_i A_i/3^S_(i+1), A_i positive odd.

Thus v2(Q_j-Q_i)=N_i for i<j, while at the one actual bank
v2(M+Q_i)=N_i. All shallow letters are in A_i. Define

    Delta_ij(X)=R_i(X)-R_j(X)
               =(Q_j-Q_i)/[(X+Q_i)(X+Q_j)].          (1)

## Exact graph cancellation

For any finite simple graph on the poles and any integer edge weights
a_ij, positive, zero or negative, put b_i=sum_(j adjacent i) a_ij.
Then, as an identity of rational functions,

    product_(i<j) Delta_ij(X)^a_ij
      = product_(i<j)(Q_j-Q_i)^a_ij
          / product_i (X+Q_i)^b_i.                  (2)

The product is independent of X if and only if b_i=0 for every vertex.
Indeed the Q_i are distinct, and its order at the pole -Q_i is -b_i.
Distinct linear factors cannot cancel each other. If powers R_i^r_i
are also allowed, the criterion is r_i+b_i=0 at every vertex. Any
rational combination of such fully balanced expressions is independent
of X as well.

This is a scoped statement about fixed-word rational functions, not a
claim that word invariants can never be useful. The same fixed-word
invariant occurs for every bank realizing that finite word, and indeed
for every X where it is defined. Additional orbit-selected arithmetic
could still constrain it. Cancellation alone has not supplied that
additional information about one ordinary integer.

For four increasing poles, the concrete test is

    chi = Delta_01 Delta_23/(Delta_02 Delta_13)
        = (Q_1-Q_0)(Q_3-Q_2)/[(Q_2-Q_0)(Q_3-Q_1)],
    1-chi = Delta_03 Delta_12/(Delta_02 Delta_13).     (3)

Both lie strictly between zero and one. The numerator identity is the
exact four-point relation

    Delta_02 Delta_13=Delta_01 Delta_23+Delta_03 Delta_12.

In particular v2(chi)=N_2-N_1. Its large dyadic valuation is present
before choosing an integral bank.

The unit-gap test makes simultaneous real and dyadic smallness explicit.
Let the two middle run depths be d_1,d_2. Set
r=2^(d_1+1)/3^d_1 and s=2^(d_2+1)/3^d_2. Then

    chi=s/[(1+r)(1+s)]
       = 2^(d_2+1) 3^d_1
          /[(3^d_1+2^(d_1+1))(3^d_2+2^(d_2+1))].   (4)

The fraction in (4) is reduced: its numerator is supported on two and
three and its denominator on neither. As d_1,d_2 tend to infinity,
chi tends to zero over the reals and v2(chi)=d_2+1 tends to infinity.
This happens for the formal unit-gap ramp, independently of its
compatible bank. Its full outside denominator is the displayed product.
This is an exact failure of the proposed inference from balanced
smallness to an original-integer contradiction. Every finite prefix
still has ordinary positive realizers; their changing sources are not
an infinite realizer.

## Repair with a distinguished source mark

A reciprocal mark at zero does not reintroduce the source: for example

    (R_0-R_1)R_2/[(R_0-R_2)R_1]
      =(Q_1-Q_0)/(Q_2-Q_0).

It is the image of the pole at infinity under X+Q -> 1/(X+Q).
Instead take a fixed finite rational mark t, retaining its own numerator
and denominator. With theta=(Q_1-Q_0)/(Q_2-Q_0),

    F_t(X)=(R_0-R_1)(R_2-t)/[(R_0-R_2)(R_1-t)]
          =theta [1-t(X+Q_2)]/[1-t(X+Q_1)],
    F_t(X)-theta
          =-theta*t*(Q_2-Q_1)/[1-t(X+Q_1)].          (5)

This genuinely retains X when t is nonzero. Its remaining source
dependence is one explicit shifted pole X=t^(-1)-Q_1. The numerator
in the second line is source-independent. The marked repair has
therefore returned to a single reciprocal with a complete denominator;
it has not produced a free new source congruence.

For a negative mark t=-1/u, u>0, the pole is negative and the difference
is nonzero at every positive X:

    F_(-1/u)(X)-theta=theta*(Q_2-Q_1)/(X+Q_1+u).     (6)

Its sign guard is valid. It does not make X+u an admissible bank for the
original word. If u is a fixed nonzero integer, then at all sufficiently
late actual prefixes

    v2(M+Q_i+u)=v2(u)<N_i.                          (7)

To preserve the exact odd-bank valuation N_i by a positive integer shift
at that prefix, the shift must satisfy v2(u)>N_i; hence u>=2^(N_i+1).
A shift with valuation exactly N_i makes the sum more divisible by two
and also changes the specified terminal depth. A varying high-divisibility
shift must pay its growing ordinary size and cannot replace the same
fixed source. For rational u of fixed denominator, the analogous
valuation conclusion follows in the same way. Formula (6) may be used
as a directly certified new auxiliary, but its own denominator and
precision must be proved, not inherited from the unshifted banks.

For positive t the numerator/denominator of F_t have the displayed
finite real roots. Any later subtraction of another rational constant
requires its actual positive-root check. In particular the universal
seed-seven guard remains 9(s-7)/4096=0 at s=7; no reciprocal mark
changes that fact. Choosing a mark from the evaluated source itself
must be accounted for as bank-dependent coefficients, not an independent
source relation.

## First tests and controls

Exact rational tests use the complete three-reset fixtures in
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/_index|joining bank quotients]]. The least prime-to-three positive source is
obtained from the single congruence

    M=(2^N_3-B_3)*(3^S_3)^(-1) modulo 2^(N_3+1).

All ordinary letters of each fixture are checked from that one M.
Equations (1), (3), (5) and their complements are checked at M, at the
same finite word's lift M+2^(N_3+1), and at three additional rational
arguments. They are rational identities; those extra arguments are not
claimed orbit banks. The mark t=1 test keeps the complete reduced
outside denominator of F_t(M)-theta.

| Complete fixture | Ordinary letters | N_2-N_1 | Bits of chi numerator / denominator | Bits of marked outside denominator |
| --- | ---: | ---: | ---: | ---: |
| Unit gaps, depths 6,7,8,9 | 33 | 9 | 21 / 25 | 50 |
| Shallow gaps (011)^L 0, L=7,14,21 | 291 | 91 | 282 / 312 | 446 |
| Core-one word 0010011001001000000 | 159 | 45 | 93 / 97 | 212 |

The marker test has positive F_1(M)-theta in all three fixtures. Bit
lengths are descriptive; the checks compare exact fractions. The
algebraic proof, not these finite values, establishes the general
statements. The affine shallow-burst ramp has been separately excluded
as a rational-bank tape by L3472; it remains a valid formal positional
and finite-prefix control here. No arbitrary-H1 transfer is asserted.

The four-point identities are valid for the signed 3x-1 and multiplier
five charts too, wherever their poles are distinct and denominators
nonzero. They cannot furnish a sign or multiplier distinction by
themselves. The complete consumer still needs positive 3x+1 tolls and
the ternary depth margin. The exact bounded-cycle relations 8=9-1
and 32=25+7 survive, and neither cycle has H1. No argument here
deletes either cycle or changes a first-hit path into a cycle.

## Consequence for the whole proof

The closed-graph repair buys controlled closeness, but exact full
cancellation removes the fixed source from the rational function. A
finite mark restores a source pole and its denominator, and the
root-safe negative mark does not inherit original-bank precision after
shifting that bank. These facts decide between the particular live
repairs; they are not a no-go theorem for all signed constructions.

The remaining route is a nonzero bank-dependent additive residue, or a
nonmultiplicative auxiliary, whose complete coefficient cost and
independently certified original precision are estimated together.
Full-history and lower-order moment constraints remain available.
The fully H1-restricted supplier is equivalent to L527 by its closing
consumer and vacuity; the proposed tool is the paid original-source
quotient norm, not a strictly weaker certified keystone.

## Verification record

The argument is author-recorded. The finite exact controls are reproducible
through the shared evidence entry point named on the claim card. They
supply no independent review and no estimate on an infinite H1 source.
