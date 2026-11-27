---
name: research/spine_potential/g1_tower_kill_l527/fixed_source_windows/native_profiles
desc: |
  Complete native clocks have separate binary and ternary profiles;
  grouping and corrected slow and square-depth fixtures delimit transfer.
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T13:02:34Z
---

# research/spine_potential/g1_tower_kill_l527/fixed_source_windows/native_profiles

[[research/spine_potential/g1_tower_kill_l527/fixed_source_windows/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/fixed_source_windows/native_profiles/evidence/_index|evidence/]]: Exact native replay of separate clock profiles, complete grouped
carries and 26 primitive source-form witnesses at fixed sources.

***

The [[research/spine_potential/g1_tower_kill_l527/fixed_source_windows/binary_coupling|coupled construction]]
uses a particular unit-gap depth grammar. Extending its exact binary
profile to arbitrary coefficient units does not extend its ternary
price to every native carry. This account records the transfer failure,
a restricted grouping calculation and fully paid finite tests of other
grammars. The calculations are author-recorded. Neither a cofinal
two-prime price nor a supplier for every actual H1 orbit is proved.

## The two profiles must remain separate

Let complete native rows be

    3^D_i u_i+A_i=2^k_i u_(i+1),
    P_i=sum_(j<i)D_j,  K_i=sum_(j<i)k_j.

At z=2^a/3^b, the source-series coefficient with initial depth d_0 is

    f_i=A_i 2^(K_i-ai)/3^(P_(i+1)-d_0-bi).          (1)

Indeed f_i z^i=3^d_0 A_i 2^K_i/3^P_(i+1), so summing
through a complete endpoint gives 3^d_0 C_N/3^P_N. The binary
profile, ternary profile and actual carry valuation all enter (1).
Replacing f_i by A_i(2/3) raised to its binary exponent is generally
incorrect.

The complete seed 21819 has original bank 5455 and two rows
(D,A,k)=(2,1,3),(2,63,11). Its total carry is 513. At z=2/3,
d_0=2, equation (1) gives f_1=84 and

    1+84(2/3)=57=9(513)/3^4.

The proposed equal-profile substitute is 63(2/3)^2=28. It loses a
factor of three. Random odd carries with unchanged unit-gap clocks
need not be native either: a gap of one even shortcut step has carry
exactly one.

## What bounded-gap grouping repairs

Starting at x_i+1=2^d_i u_i, the deep run ends at 3^d_i u_i-1.
Let the complete following gap have t_i shortcut steps, s_i odd
steps and ordinary affine carry c_i. Then

    D_i=d_i+s_i,  k_i=t_i+d_(i+1),
    A_i=2^t_i-3^s_i+c_i.                            (2)

Assume exactly d_i=d_0+i and 1<=t_i<=B, with 0<=s_i<=t_i.
For a fixed integer M>B, group consecutive blocks of M complete rows.
Write their clocks as

    kbar_l=sum_(i=lM)^((l+1)M-1) k_i,
    Dbar_l=sum_(i=lM)^((l+1)M-1) D_i.

Pairing each i in a block with i+M in the next one gives

    kbar_(l+1)-kbar_l >= M^2-M(B-1)>0,
    Dbar_(l+1)-Dbar_l >= M^2-MB>0.                  (3)

The depth differences contribute M for each of M rows. The gap
differences are at least -(B-1), and the odd-count differences at
least -B. This proves (3). The grouped cumulative clocks at N blocks
are both (M^2/2)N^2+O(N), with constants depending on the fixed
parameters. Each grouped carry is the complete composition

    Abar=sum_i 3^(sum_(j>i)D_j) 2^(sum_(j<i)k_j) A_i,

and its endpoints are the original endpoints. Thus no incoming
connector, outside factor or carry column is discarded.

The ungrouped clocks need not be convex. Set d_i=16+i and use
all-even gaps 3,1,3,1,... . The rows are
(16+i,2^t_i-1,17+i+t_i), whose first binary clocks are 20,19.
One fixed 1660-bit positive bank realizes the retained 42 rows,
including their exact terminal depth. They have positive clearance
and strictly decreasing anchor scores. This is a finite native
counterexample to automatic clock convexity, not an infinite H1 orbit.

Grouping four rows gives ten complete epochs with
Dbar_l=70+16l and kbar_l=82+16l. Each retained carry is positive,
odd and less than 3^Dbar_l; the grouped composition agrees exactly
with the first forty original rows at the same source.

This repairs **clock convexity only**. For general grouped carries,
v3(Abar_l) can still alter the ternary coefficient profile in (1).
Neither bounded gaps and exactly linear depths nor a useful price
for their grouped forms has been acquired on every actual H1 orbit.

## Correct precision for slow unit-gap profiles

For d_i=16+g(i), with one even step in every gap, put

    c_0=0,  c_i=sum_(t=1)^i(g(t)-1),
    f_i=(2/3)^c_i,  z=2^18/3^17.

The full prefix clock is K_L=c_L+18L. For m=3r,n=2r,L=m+n+1,
use the profile-dependent scales

    b=c_(m+1)-c_m,
    h_j=sum_(t=0)^(j-1)(c_(m+n-2t)-c_(m+n-2t-1)),
    q_j=2^(bj)a_j/3^h_j,
    E=c_m+(n+1)b+18L.                              (4)

For the listed nondecreasing profiles, E<=K_L. Using the quadratic
precision of a different grammar can violate this endpoint bound.
Every condition v2([X^k]QF)+18k>=E for k>m is imposed. Later
conditions become automatic once each column reaches E; monotonicity
of c makes this implication exact.

Weak convexity does not supply the unit-head construction used for
the strictly convex grammar. The retained vectors use their actual
positive integer head, include it in W=sum_j|q_j|z^j, and divide by
the whole content only after both original source columns are cleared.
No claim that their heads are minimal is needed by these certificates.

The prescribed ternary phase gives 3|A and 3 not dividing B after
primitive division. With common content g_* and
hprice=h_n+17n+1, the checked original bound is

    max(|A|,|B|)<=3^hprice W/2^v2(g_*),
    v2(Au_0+B)>=E-v2(g_*).                         (5)

Both the original endpoint and complete carry residual are checked
before (5). The source is fixed once for all four orders of each row
of the table; each uses 62 native rows. The entries are integer lower
bounds for E-v2(g_*)-log2 max(|A|,|B|) of the retained vectors.

| g(i) | source bits | r=2 | r=4 | r=8 | r=12 |
| --- | --- | --- | --- | --- | --- |
| floor(sqrt(i)) | 1356 | 49 | 76 | 119 | 205 |
| floor(i^(3/4)) | 1819 | 44 | 90 | 172 | 261 |
| floor(log2(i+1)) | 1312 | 25 | 45 | 116 | 107 |
| i | 3007 | 47 | 95 | 192 | 307 |
| i+floor(sqrt(i)) | 3309 | 51 | 103 | 208 | 335 |

These are source-form witnesses, not a replay of a whole-coset covering
bound. They give no asymptotic threshold for slow profiles. In
particular the global source phase is already included in the complete
price; subtracting it again cannot establish such a threshold.

## A square-depth aspect-ratio test

For g(i)=i^2, equations (4)--(5) give

    E=m^3/3+nm^2+O(r^2),
    hprice=m^2 n+n^3/3+O(r^2),
    T=E-(log2 3)hprice.

The second identity follows by summing (m+n-2t)^2 over 0<=t<n;
fixed shifts affect only the O(r^2) terms. With alpha=log2 3,
the coefficient of r^3 in T is 27-62alpha/3<0 for m=3r,n=2r.
Since a positive integer head forces W>=1, this particular T-log2 W
price cannot give eventual positive gain. It is not an upper bound
on every possible primitive form's actual gain.

Using m=5r,n=2r instead changes that coefficient to
(275-158alpha)/3>0. The exact witnesses at both widths use the
same positive 67716-bit source realizing 58 native rows:

| window width m:n | r=2 | r=4 | r=8 |
| --- | --- | --- | --- |
| 3:2 | 56 | -87 | -2192 |
| 5:2 | 220 | 1035 | 5944 |

The entries have the same meaning as in (5). Negative entries mean
only that the stated certified lower bound is negative. The wider
window passes this finite price test, but its cofinal ternary price
is still open.

## Scope and next input

The [[research/spine_potential/g1_tower_kill_l527/fixed_source_windows/native_profiles/evidence/_index|exact evidence]]
retains all 26 coefficient vectors, all denominators and primitive
contents, the alternating-gap source and every grouped carry. It
also preserves the negative-toll cycle, the multiplier-five chart
2^d u=1 modulo3, seed21819 and the source-zero form at u=7.

These fixtures refute several automatic transfers and preserve
specific repairs. None supplies the actual-H1 arithmetic restriction
needed to acquire a cofinal usable profile or to pay its coupled
ternary phase. The complete original-source upper estimate, including
outside factors and common contents, remains the open link to L527.
