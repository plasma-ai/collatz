---
name: theory/g0_cycles/L2960_descent_guarded_context_polynomials/_proof
desc: "Descent guards permit nonzero context polynomials beyond the first ordinary lift, with exact degree and forcing-dependent factorial costs."
tags: []
sources: []
created: 2026-10-27T19:34:40Z
updated: 2026-10-27T19:34:40Z
---

# theory/g0_cycles/L2960_descent_guarded_context_polynomials/_proof

***

Let a declared context at a positive cycle minimum m force
m in r+Delta Z, with integers 0<r<Delta. For d>=1 put

    t=(m-r)/Delta,
    P_d(m)=product_{j=0}^{d-1}(t-j)/d!
          =product_{j=0}^{d-1}(m-r-j Delta)/(d! Delta^d).      (1)

## Strict smallness and the nonvanishing guard

At every ordinary member of the class, P_d is an integer. More generally
it is integral at p=2,3 whenever t has denominator prime to six.
For each power p^a, at least floor(d/p^a) of the d consecutive factors
t-j are divisible by p^a. Summing these counts pays v_p(d!). Hence
N(P_d)<=|P_d|, where N(z)=|z|_infinity |z|_2 |z|_3.

For -1<t<0, bound the absolute factors strictly by 1,2,...,d.
For k<t<k+1, 0<=k<d, bound their product strictly by
(k+1)!(d-k-1)!<=d!. At intervening integers it vanishes. Thus

    |P_d|<1 for -1<t<d,

which covers 0<m<r+d Delta because r-Delta<0. Its only zeros in that
positive interval are r+j Delta, 0<=j<d.

Suppose every such integer has a justified strict forward descent for
the unit odd map. None can be a cycle minimum, so on a hypothetical
source P_d is nonzero. Its strict upper bound contradicts the ordinary
integer norm floor. This is a source-conditioned nonvanishing argument;
it does not assume a nonintegral denominator for the source.

Conversely, any nonzero polynomial integer-valued on this class with
absolute value below one throughout this interval must vanish at all
d ordinary points. Its degree is at least d. The degree in (1) is
optimal for that specified uniform interval problem; this does not
bound every possible selected-minor construction.

## Homogeneous representation and all costs

For native forcing c, the raw numerator is
product_j(m-c(r+j Delta)). Each factor m-ca equals

    (1+3a)m-2^{e_0}a x_1,

using one actual source row. Thus the raw homogeneous degree is d,
the label lag is one, and a coefficient l1 bound is

    [1+(3+2^{e_0})(r+(d-1)Delta)]^d.

The entire context remains necessary to justify its divisibility; lag
one does not erase that context cost. The unit normalization is
d! Delta^d. This auxiliary polynomial is not asserted to be one
prescribed evaluation minor whose rows are only actual shifted labels.
If represented using fixed-anchor Vandermonde rows, the anchor index is
Delta^{d(d-1)/2} product_{j=1}^{d-1}j!; neither that index nor the
distinction between anchor rows and actual source rows may be omitted.

For nonzero integer c define f_{c,d}(u)=product_{j<d}(u-cj). Its full
fixed divisor over u in Z is

    g_d(c)=product_{p not dividing c}p^{v_p(d!)}.              (2)

When p does not divide c, the roots c j are equidistributed modulo p^a,
so every value has valuation at least v_p(d!). The value at u=cd is
c^d d!, attaining this valuation. When p divides c, u=1 has valuation
zero. This proves (2), prime by prime.

In particular a literal clearing of a unit rational source by its
denominator q has integral u=(qm-qr)/Delta and correct normalized value

    f_{q,d}(u)/g_d(q)=q^d [d!/g_d(q)]P_d(m).                 (3)

Both the degree and the changed factorial divisor are charged. For
c=5,d=5,u=1, the raw product is 9576. Dividing by 120 gives 399/5,
whereas its correct fixed divisor is 24 and the value is 399. This is
realized by the ordinary offset label 8891=5*1471+1536, with forcing
five, preceding exponent two and future word (1,1,1,1,1,2,1). The
failure of unchanged factorial division is on an actual ordinary path.

## The context 1471 modulo 1536

The preceding exponent two and future word (1,1,1,1,1,2,1) force
m=1471 modulo 1536: the future congruence is m=447 modulo 512,
and the past congruence is m=1 modulo 3. These are eight exact rows
across the designated phase. The retained witnesses prove strict
descents for all sixteen integers 1471+1536j, 0<=j<16. Their
(start, odd length, endpoint) triples are

    (1471,19,797), (3007,13,2287), (4543,11,3071),
    (6079,11,4109), (7615,12,965), (9151,13,3479),
    (10687,12,5417), (12223,20,9925), (13759,32,2831),
    (15295,9,2297), (16831,10,7583), (18367,8,14711),
    (19903,37,3887), (21439,15,18337), (22975,15,19651),
    (24511,28,7969).

The input `assets/root_guards.json` in the
[[research/g0_cycles/cyclic_lag_minors/minimum_rooted_repairs/evidence/_index|shared evidence]]
retains each full exponent word. The checker verifies every exact row,
the strict endpoint, and an independent affine composition. Hence the
context cannot occur at a positive ordinary unit cycle minimum below
26047. Degree sixteen has normalization 16!*1536^16 and coefficient
l1 bound 122556^16. The calculation is not a uniform guard supplier.

## A closed test beyond the context-only ceiling

Rotate the committed L2171 word to its minimum and perform the two
zero-based transfers (e_301,e_302)=(3,2)->(4,1) and
(e_303,e_304)=(1,5)->(2,4). The full resulting word is retained in
`assets/modified_cycle.json` in that same evidence folder.
It has K=306,A=485, distinct labels, minimum at zero, and first
contraction only at the closing seam. Its minimum satisfies

    1487<m<1488.

The eight-row context is unchanged. Its basic mixed quadratic
Q=x_{-1}x_4-3x_0x_2=-(m+65)/48 has exact norm
(m+65)/1536>1. The guarded affine value is instead

    P_1=(m-1471)/1536=(2207x_0-1471x_1)/768.

Its raw coefficients are 2207,-1471 and its context divisor is 768;
0<N(P_1)<=|P_1|<1. Its sole possible zero is excluded by the retained
19-row descent from 1471 to 797. This supplies a strict certificate
beyond the context-only ceiling without assuming the word nonordinary
in the nonvanishing argument. Literal clearing multiplies the value
by q and restores an integral value of norm at least one.

## Verification and open scope

The exact evidence checks all 128 fixed divisors for d=1..16 and
c=-7,-5,-1,1,5,7,25,35, the retained descents, the closed test, and
literal forcing clearings at degrees 1,2,4,5,8,16. The proof above is
author-recorded; no independent review is claimed.

The [[research/g0_cycles/cyclic_lag_minors/minimum_rooted_repairs/root_cover|root-cover analysis]]
proves the infinite parameter tails supplied by each descent witness
and the failure of a fixed-horizon open-path cover. A uniform closed-source
choice of context, height, degree and nonvanishing guards remains open.
