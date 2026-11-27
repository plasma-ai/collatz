---
name: research/g0_cycles/integer_cycle_divisibility/near_far_reduction
title: "Near/far cycle reduction and its closure gap"
desc: "The sign dichotomy, parent-factor arithmetic, exact return-window failure, and the source-closure obstruction."
tags: []
sources: []
created: "2026-10-24T00:00:00Z"
updated: 2026-10-24T13:00:36Z
---

# Near/far cycle reduction and its closure gap

***

The whole-cycle sketch splits by the sign of 3^h-2^u. [[theory/g0_cycles/L1098_near_far_cycle_dichotomy/_index|L1098 proves positive transformed entries in near cells and the far-cell minimum bound]]. Positivity does not turn the signed source into another word. [[theory/g0_cycles/L1103_farey_complement_two_branch_return/_index|L1103 refutes the proposed two-type complementary window]]; its repaired three-type return still preserves the conductor.

Use the notation of [[theory/g0_cycles/L1098_near_far_cycle_dichotomy/_index|the all-cell dichotomy]].

## Coprime scope of the parent interpretation

In a near cell with g=1, (u,h) and (A-u,K-h) are the usual lower and upper parents.
The lower parent is a negative-conductor cell, so it cannot itself be
a positive periodic word for the offset +1 map. Any descent remaining
within the original positive word class would have to use the upper
parent, or another positive cell.

For g>1 one must first reduce A/K. A lifted solution h of the Bezout
equation need not be a Stern--Brocot parent denominator of that reduced
fraction. For example,

    (A,K,g,h,u)=(16,10,2,7,11)

is a near choice, since 3^7>2^11, but h=7 exceeds the reduced denominator
5. It is not a parent of the reduced fraction 8/5. Its negative parent
(11,7) is exactly the cell of the negative 17 cycle. Thus an all-cell
argument must retain that parent; a coprime near-family list alone
does not cover these choices.

The sign dichotomy is valid for a specified h. It does not supply an
all-cell Stern--Brocot descent. Adjacent denominator recovery in L1091
also does not assert that both adjacent transforms satisfy the near
sign condition.

## Parent factors cannot cancel in coprime cells

For every allowed cell, put B=3^h-2^u. Any common divisor d of Delta
and B is prime to 6 and satisfies

    2^(Ah)=3^(Kh)=2^(uK) modulo d,
    2^g=1 modulo d.

Hence

    gcd(Delta,B) divides 2^g-1.                          (G)

In a coprime cell, gcd(Delta,B)=1. In particular, at the proposed first
test cell,

    (A,K,h,u)=(27,17,12,19),
    Delta=5,077,565,       B=7,153=23*311,
    gcd(Delta,B)=1.

Multiplication by B modulo Delta is a unit operation. It cannot cancel
any part of that modulus. For noncoprime cells a factor can be lost,
but then denominator recovery must account for exactly that loss;
discarding it is not an integrality-preserving descent.

This settles the proposed common-factor test without enumerating the
5,311,735 anchored words at (27,17). It does not prove that no more
elaborate arithmetic construction could have a different smaller
modulus. That construction is still absent.

For comparison, use the actual word q=(0,1,...,16). Its point is
129009091/5077565. Clearing its denominator realizes the positive
integer cycle for 3x+5077565, with start 129009091. Its near transform
is positive and integral, and its starting coordinate is

    Q=2,423,007,872,       Q mod 7153=652,
    gcd(Q,7153)=1.

This refutes a parent-divisibility inference made only from positive
integral transformed coordinates and the scaled source. It does NOT
refute an additional offset-one hypothesis. The shared geometry checker reconstructs the source vector, scale, and word.

## Source-closure obstructions

At (27,17), let C_i=floor(27i/17), set x_i=1, and put

    b_i=2^(C_(i+1)-C_i)-3.

Then x is a positive integral skeleton cycle. The source consists of
the signed units

    (-1,1,-1,1,-1,1,1,-1,1,-1,1,1,-1,1,-1,1,1).

Its transformed numerator is exactly Delta. Thus positivity,
integrality, signed offsets, bounded coefficient size and a skeleton
recurrence do not by themselves exclude this cell. This example is
not asserted to be the derivative source of an original offset-one
word. That very restriction is information the proposed class C must
retain.

## A nonnegative-source repair is too restrictive: proved

Work at g=1 and put the cleared source a_r in level order. Each a_r
is a positive power of two, and

    b_0=2a_0-a_(K-1),
    b_r=2(a_r-a_(r-1)),       1<=r<K.

If every b_r>=0, then

    a_0<=a_1<=...<=a_(K-1)<=2a_0.

Because these are powers of two, either all a_r are equal, or they
make exactly one jump from a_0 to 2a_0. In the first case b_0=a_0
is the only nonzero source. In the second case the jump contributes
2a_0 and b_0=0. In either case the transformed numerator is one
power of two times one power of three. Integer x_0 therefore forces
Delta=1. In the target range K>=2, A>=3, that is impossible modulo
8: 3^K is 1 or 3 modulo 8, never -1.

Thus any hypothetical nontrivial coprime positive integer word has
a negative transformed source coefficient, even when x is positive.
Positivity of the orbit cannot be silently substituted for positivity
of the source. This argument is elementary and uses no Rhin bound.

## Repeating the difference does not preserve positivity

A concrete attempted repair was to apply the same integer-preserving
level difference repeatedly, hoping to enter a smaller admissible
class. Let L=2(1-M) and use (A,K)=(5,3), q=(0,1,2). The rational
point is 19/5. Equivalently, use the positive integer 3x+5 cycle

    19 -> 31 -> 49 -> 76 -> 38 -> 19.

The first, second and third cleared differences, in level order, are

    (14,22,26),       (2,16,8),       (-4,28,-16).

The cell is near throughout. Positivity is not closed under this
operation, even on a positive integral rational lattice. The near
lemma applies to the original positive word source, not to an
arbitrary signed derivative source. An integer-only offset-one repair
would need additional arithmetic not used in this failed argument.

## Correct base cases

The word q=(0,1,3,4,6) at (8,5) has valuations (1,2,1,2,2), hence
m=3, and point 319/13. This refutes the claim that m<=2
calibration covers the whole (8,5) cell. The full base-cell check is:
enumerate all six anchored words at (5,3) and all 35 at (8,5), and
check Delta does not divide rho in any. The retained checker does
this exactly. These are base cells only, not an arbitrary-g reduction.

## Remaining uniform implications

Near positivity holds for rational as well as integer points. The remaining near-cell
input is an operation producing an admissible smaller positive integer word or a
closed class of nonzero integer residuals with a terminating order. No such
operation is constructed. In far cells the elementary bound in L1098 leaves
the jump count and gcd uncontrolled. A short description of a minimum
does not bound its return time or the transformed source complexity.

The [[research/g0_cycles/integer_cycle_divisibility/residual_reduction|residual analysis]]
tests a separate arithmetic repair, keeping the inhomogeneous term instead
of assuming a parent conductor divides the original conductor.
