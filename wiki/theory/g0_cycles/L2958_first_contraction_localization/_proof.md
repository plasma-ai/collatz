---
name: theory/g0_cycles/L2958_first_contraction_localization/_proof
desc: "A cycle minimum is its least ordinary prefix lift by first contraction, with an explicitly qualified prefix height bound."
tags: []
sources: []
created: 2026-10-27T19:34:40Z
updated: 2026-10-27T19:34:40Z
---

# theory/g0_cycles/L2958_first_contraction_localization/_proof

***

Let one positive ordinary odd cycle satisfy

    3x_i+1=2^{e_i}x_{i+1},  e_i>=1.

Root it at its minimum m. Write B_j=sum_{i<j} e_i and
S_0=0, S_{j+1}=3S_j+2^{B_j}, so that
2^{B_j}x_j=3^j m+S_j. Let j be its first coefficient contraction,
2^B>3^j, and put D_1=2^B-3^j. The full positive cycle contracts,
because its positive translation equals (2^A-3^K)m; thus j exists.

## The exact localization

For i<j one has 2^{B_i}<=3^i, including equality at i=0. Since
2^B>3^j,

    S_j/2^B=sum_{i<j}3^{j-1-i}2^{B_i-B}<j/3.

The minimum condition gives an even nonnegative difference x_j-m=2kappa.
The affine identity yields

    D_1 m=S_j-2^{B+1}kappa,
    0<=kappa<j/6,  m<=S_j/D_1.                              (1)

The ordinary starting class for this exact exponent prefix is
r_j modulo M_j=2^{B+1}, with 0<r_j<M_j. Indeed the odd terminal
condition is 3^j m+S_j=2^B modulo 2^{B+1}; it has a unique residue
because 3 is invertible. Prefix divisibility and oddness follow by
successively undoing its affine rows.

We prove 6D_1>j below. Consequently (1) gives

    m<=S_j/D_1<(j/(3D_1))2^B<2^{B+1}.

Thus m=r_j. For every longer prefix, the ordinary class contains m and
has a larger modulus, so its least positive representative is still m.
Every subsequent residue wrap is zero. This conclusion uses a single
ordinary source, not merely compatible finite words or a rational cycle.

## The arithmetic gap, with its exact premise

The only imported input is the first assertion of
[[theory/g0_cycles/L2921_uniform_sector_cycle_minimum/_index|L2921]]:
for integers n>=1, 0<c<n/2 and
Lambda=c log(4/3)-n log(9/8)>0,

    Lambda>2^{-18433} n^{-14/3}.                             (2)

It has author standing and consumes the explicit estimate and finite
continued-fraction certificate identified on that card. This proof does
not independently validate those premises or import an unspecified
threshold from another logarithm estimate.

It suffices to take the least B with 2^B>3^j. The evidence verifies
6(2^B-3^j)>j exactly for every 1<=j<=12000. For j>=12000,
3^12>2^19 and 3^17<2^27 give

    3/2 < B/j < 27/17+1/12000 < 8/5.

Set n=2j-B and c=2B-3j. These are integers with n>=1 and
0<c<n/2, and the logarithm in (2) is B log2-j log3. Also n<j/2.
Therefore

    D_1>3^j Lambda>3^j 2^{-18433}(j/2)^{-14/3}.

The desired lower bound j/6 follows after cubing from

    216*2^14*3^{3j}>2^{55299}j^{17}.

At j=12000, 3^{36000}>2^{57000}, while
2^{55299}12000^{17}<2^{55537}. The ratio increases with j because
(1+1/j)^{17}<27; its endpoint is checked as an integer inequality.
Larger B increase D_1. This proves the arithmetic gap for all B,j,
with the stated dependency on (2).

## Height at any contracting prefix

For a nontrivial positive unit cycle the exact descents of every odd
integer from 3 through 31 imply m>=33. The fifteen retained exponent
words replay these descents; their longest length is 37 odd rows.

At any contracting prefix of length t and weight C, let
Lambda_t=C log2-t log3>0. Multiplying its actual rows gives

    Lambda_t=sum_{i<t}log(1+1/(3x_i))-log(x_t/m)<t/(3m).

Since x_i,x_t>=m, one also has
C/t<=log_2(3+1/m)<=log_2(100/33)<8/5; the final comparison is
100^5<2^8*33^5. The lower slope exceeds log_2 3>3/2.
The integer coordinates n=2t-C, c=2C-3t meet (2), with n<t.
It follows that

    2^{-18433}t^{-14/3}<Lambda_t<t/(3m),
    m<(2^{18433}/3)t^{17/3}.                                (3)

In particular t may be the first contraction j, rather than the whole
period. This bounds the minimum only, not the period or the maximum label.

## Scope and verification

The residue append recurrence and its digit-charge interpretation are
proved in the [[research/g0_cycles/cyclic_lag_minors/minimum_rooted_repairs/residues_and_pins|residue and pin account]].
The arithmetic gap's finite range is fully enumerated, not sampled;
its infinite range uses (2). Positive 3x-1 has the opposite logarithm
sign, multiplier five changes log3 to log5, and negative sources are
outside the positive-minimum premise. The retained native controls are
not excluded. At a seam-only first contraction, the frozen least lift
does not add a condition beyond ordinary closure. A uniform exclusion
of such sources remains open.
