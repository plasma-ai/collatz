---
name: theory/g0_cycles/shifted_gcd/L2734_rotation_defects/_proof
title: "Rotation defects and their exact scope"
desc: "Author-recorded argument for L2734, with its hypotheses and limitations."
tags: []
sources: []
created: 2026-10-27T10:24:13Z
updated: 2026-10-27T10:24:13Z
---

# Rotation defects and their exact scope

***

For any window A write C(A)=sum_j 3^(r-1-j)2^S_j. Equal length and exponent
sum make every contribution outside the window cancel, hence

    C(w)-C(wprime)=2^P 3^ell (C(A)-C(B)).

The identity C(A)+(2^s-3^r)=2M T(A) is algebraic and needs only that H divide
every exponent increment in the window; its D may have either sign. Thus
Delta is an integer, and subtracting the two whole-word identities gives the
claimed T difference. Both whole-word T values are divisible by tau, which is
prime to six, so tau divides Delta.

At fixed r,s moving excess exponent to an earlier position increases each
intervening positive prefix contribution. Placing all excess at the last or
first letter therefore gives the extreme values

    C_min=3^r-2^r,
    C_max=3^(r-1)+2^(s-r+1)(3^(r-1)-2^(r-1)).

Subtract and divide by 2M to obtain the bound in the statement. For a swap
(1,H+1) versus (H+1,1), the numerator difference is plus or minus 2M, so
Delta=+1 or -1 and tau=1.

For the floor-coded family, adding intercept r/K gives a rotation because
jm mod K runs through all residues. Passing from intercept zero to 1/K
changes exactly one interior prefix floor: the unique j with jm congruent
to K-1 modulo K. It changes consecutive binary increments (0,1) to (1,0).
These are full rotations, so the unit-defect conclusion applies. The word is
primitive since a smaller period would give m/K a smaller reduced denominator.
There is no restriction on its block count. The further denominator conclusion
requires the separate one-block arithmetic identified on the claim card; it is
not part of this elementary unit-defect proof.

For the last assertion set A=2s at a letter one. Its next T is B=3s and the
following H+1 row gives 2^(H+1)C=9s+D. Therefore

    gcd(B-A,C-B)=gcd(s,C)=gcd(s,D)=gcd(A,D)=tau.

Here s is odd: B is the source of the exponent-H+1 row, so reduction of
2^(H+1)C=3B+D modulo two makes B, hence s, odd. Thus powers of two are
invertible modulo s, and gcd(s,C)=gcd(s,D). Removing
factors of two and three from both differences gives the same gcd. This is an
exact recovery identity, not an upper bound on tau.

**A necessary scope control.** For w=(1,3,1,1,1,3), the rotation
wprime=(1,1,1,3,1,3) can be reached by passing through (1,1,3,1,1,3).
The three T values are 290,236,200, while D=295 and tau=5. The two swap
contributions 54 and 36 are not divisible by five, though their sum 90 is.
The intermediate word is not a rotation. The whole three-letter window has
Delta=5 and preserves d=59. Thus one cannot localize a sequence of swaps
by asserting divisibility of each contribution separately.

The multiplier three is used exactly: for an odd multiplier a the analogous
shifted swap defect acquires a factor a-2, so at a=5 it is not a unit. Moreover
the multiplier-five word (1,1,5) has D=3<M=15, which also preserves its known
cycle against a false transfer of the one-block arithmetic. The retained tests
check 1224 primitive binary-exponent cases and 9129 floor-coded instances;
the proof above supplies the quantified conclusion at author standing.
