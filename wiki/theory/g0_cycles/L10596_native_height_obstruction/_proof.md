---
name: theory/g0_cycles/L10596_native_height_obstruction/_proof
desc: "The ordinary 3x+5 cycle through 347 defeats radius-one and all minimum/positive-cover repairs, while a radius-two signed construction succeeds."
created: 2026-10-28T21:01:12Z
updated: 2026-10-28T21:01:12Z
---

# theory/g0_cycles/L10596_native_height_obstruction/_proof

***

All finite obligations below are re-enumerated by the portable
evidence; no stored success flag or floating-point comparison is used.
The source phases are

    (347,523,787,1183,1777,667,1003,1507,2263,
     3397,2549,1913,359,541,407,613,461).

The literal 3x+5 rows and seam give (K,A)=(17,27), D=5077565.
Iterate every odd integer 1<=n<3397 for seventeen steps, requiring
all phases below3397, closure and total exponent27. The only resulting
rotation class has word

    v=(1,1,1,1,1,2,1,1,2,1,2,3,2,1,1,1,5)

and root187, maximum2773. Every smaller-maximum ordinary same-count
cycle is covered, since every one of its phases is an enumerated integer.
A smaller primitive period would divide both17 and27, hence equal one;
it cannot have these presented counts. The source and target have
seventeen distinct phases, so their primitive ranks are the stated ones.

The actual-value band word is

    (2,1,2,2,1,2,1,2,1,2,2,1,2,1,2,2,1).

For every rotation of v, integrate target-minus-band exponents.
The smallest max-minus-min of these seventeen height lists is three.
Common shifts do not change that oscillation, whereas a vector in
[-1,1]^17 has oscillation at most two. This excludes radius one.
The direct full-D residue join has 315 and1989 internal half profiles
and no residue match, independently confirming its anchored scope.

For the entire minimum class, integrate v-e with h_0=0. The result is

    h=(0,0,0,0,0,-2,-1,-1,-1,0,-1,-1,-2,-1,-2,-2,-3).

The complete membership test of
[[theory/g0_cycles/L10595_rotation_minimum_return/_index|L10595]]
has eight uncovered coordinates for every one of the seventeen target
rotations. No choice of integer shifts or support can change that verdict.

For the stronger nonnegative-cover class put A_ij=2^(H^j_i) and q_i=2^h_i.
At phase10, every source column satisfies the exact inequality

    A_(10,j)*x_(10+j)/q_10 >= 5098*A_(0,j),    q_0=1.

The zeroth column attains equality. For c>=0 with Ac>=q this implies

    sum_j c_j A_(10,j)x_(10+j)/q_10 >= 5098*(Ac)_0 >= 5098.

This single-coordinate dual certificate applies at phase(10-r) modulo17
and anchor(-r) modulo17 for target rotation r, with the corresponding
normalization of q. The checker verifies all289 column inequalities.
It rules out that rank certificate on the only eligible target, not the
target itself.

At radius two the source-only height join has1276 and20005 internal
half profiles,33 residue matches and12 positive words: six source
rotations and six rotations of the one lower class. The stated height
has C_h=2611899436 and r_0=5 C_h/D=2572. It decodes to

    (643,967,1453,1091,1639,2461,1847,2773,2081,
     781,587,883,1327,1993,187,283,427).

Every 3x+5 edge, valuation and the seam is checked by integer numerator
iteration. The signed construction of
[[theory/g0_cycles/L10597_signed_source_majorant/_index|L10597]]
gives a dyadic majorant with six negative coefficients and all normalized
values at most12429/4. Its exact coefficients are regenerated from the
source matrix and h before the target is decoded; separate replay checks
every forcing inequality and source-clock row. The coefficient list is
not used as a surrogate for admission or closure.

Thus a radius-two excursion with a signed rank certificate repairs this
particular obstruction. No uniform radius-two theorem follows, and the
forcing-five source does not refute a supplier restricted to ordinary
positive unit sources.
