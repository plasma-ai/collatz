---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/binary_price
title: "The ordinary binary target and its coefficient price"
desc: "The 23/32 dictionary gives an open ordinary-source exclusion, an 8^m sufficient bound, and a generic determinant estimate that cannot pay the mandatory power roots."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# The ordinary binary target and its coefficient price

***

[[theory/g2_divergence/L4792_ordinary_binary_macro_exclusion/_index|GE_bin]] excludes
every positive ordinary source whose shortcut parity tape is an infinite
concatenation of 1101110 and 1110110. It is open. By
[[theory/g2_divergence/L4791_binary_macro_paid_exclusion/_index|the literal dictionary]],
such a path would diverge, have depths at most three and contain a
depth-three pd time in each block. Thus an L528 proof must exclude it
even if its general H2 extraction is supplied separately.

## Exact source and normal form

For one fixed root z_0=x_0+1, put A_0=243(115z_0+136), M=4140.
At unbounded balanced orders m=2h, two independent degree-h integer
pairs with coordinate l1 norm C_m would exclude the orbit if

    (A_0+4140)243^(m/2) C_m < 128^m.

In particular C_m<=8^m is sufficient at unbounded such orders:
the ratio is at most (A_0+4140)(243/256)^(m/2), tending to zero.
Algebraic independence of the two directions is proved. The bound on
integer coefficients is not.

After one actual macro of the same source, y=(115z+136)/36 is a
positive integer, and the complete literal constraints are

    128 y'=243y+115 epsilon,
    y=106 modulo 115,       y=-epsilon modulo 128,
    y=128k-epsilon,         y'=243k-epsilon.

The coset is indispensable to reconstruct z. On a constant-epsilon
run of length r, y+epsilon is multiplied by (243/128)^r, so
128^r divides the starting y+epsilon. At switches the new condition
belongs to the actual endpoint; it cannot use a new free source.
No arbitrary-switching bound follows from this constant-run identity.
The normalized source price is 243y_0+115, retaining the actual tail.

Starts z=680 and z=3164 give y=2176 and y=10111; after the stated
macro their y-values are 4131 and 19196, of residues 35 and 124
modulo 128. Each therefore fails the next macro guard. The finite
block 23 at z=92 ends at z=176 of depth four. These examples locate
guards; they are not a cover of ordinary sources.

## A complete but insufficient generic supplier

Let m=2h be balanced. In A=BF_m modulo X^(2h), deg A,deg B<=h,
eliminate A. The coefficients of X^(h+1),...,X^(2h-1) impose an
(h-1) by (h+1) matrix of zeroes and ones on B. Its rank is h-1:
the degree-h pair space has dimension two by L4787 and balance.

Choose a nonsingular square submatrix of size h-1. For each of the
two free columns set that free coordinate equal to its determinant,
set the other free coordinate to zero, and solve the remaining
coordinates by the adjugate formula. This gives two independent
integer B-vectors, each with at most h nonzero entries. Every such
entry is a determinant of a zero-one matrix of size h-1.

For a zero-one n-square matrix C, border it by ones and replace its
lower-right block by 1-2C. The resulting (n+1)-square sign matrix
has determinant (-2)^n det C and row norms sqrt(n+1). Hadamard's
inequality therefore gives

    |det C| <= (n+1)^((n+1)/2)/2^n.

With n=h-1, each B coordinate has absolute value at most
D_h=h^(h/2)/2^(h-1). Also ||A||_1<=(h+1)||B||_1, because A is
the low-degree truncation of BF_m. Consequently two independent
integer pairs exist with

    C_m <= H(h)=(h+1)^2 h^(h/2)/2^(h-1).

The looser factor (h+1)^2 includes h=1 directly. At balanced order
there is no evaluation-zero vector in degree h: by L4787 it would
be (aX-b) times an order-m pair of degree h-1, which is zero.
Thus the two pairs have independent evaluations. There is no rank
gap in this construction.

Its cost is the obstruction. log_2 H(h) has leading term
(h/2)log_2 h, so this estimate does not imply C_m<=8^m at unbounded
orders. This is a failure of an upper estimate, not a lower bound on
the best possible pair.

For the power sources even optimizing the stopping order cannot pay
their source cost through this particular bound. Its certified gain is

    G(h)=14h-h log_2(243)-log_2 H(h)
        =(15-5log_2 3)h-(h/2)log_2 h-2log_2(h+1)-1.

The maximum of c h-(h/2)log_2 h over positive real h, with
c=15-5log_2 3, is 2^29/(e log(2)3^10). Therefore

    G(h)<2^29/(e log(2)3^10)<5000.

For an elementary strict numerical check, e>27/10 follows from the
first six terms of its series. The positive expansion
log 2=2(1/3+(1/3)^3/3+...) gives log 2>56/81.
Then 2^29*810<5000*1512*59049 proves the final inequality.
Every mandatory original source has cost greater than N>=122420
bits. This generic bound cannot pay it. Nothing here bounds the
optimal auxiliary or excludes a source-sensitive improvement.

## Scope of finite evidence

The unchanged Thue-Morse and LCG-1 ordinary power fixtures were tested
at balanced sampled orders through 128. Their coordinate l1 norms
at m=128 have 32 and 101 bits and meet the loose 8^m threshold.
The complete-digit exact-power control has 105 bits and also meets
that threshold at m=128. It gives no contradiction: its slope and
precision price differ.

Exact Cramer rows are checked for balanced samples among
m=8,16,24,32. The comparison H(h)<=8^(2h), after squaring to
avoid radicals, holds at h=8192 and fails at h=16384 and 32768.
These finite checks accompany the general calculation; they do not
prove or refute the desired coefficient supplier for actual infinite
binary macro codes.
