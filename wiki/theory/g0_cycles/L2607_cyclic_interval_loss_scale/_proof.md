---
name: theory/g0_cycles/L2607_cyclic_interval_loss_scale/_proof
desc: Full cyclic interval residuals force any noncentral loss on an ordinary positive-unit cycle to occur below scale 8K.
tags: []
sources: []
created: 2026-10-27T23:35:00Z
updated: 2026-10-27T23:35:00Z
---

# theory/g0_cycles/L2607_cyclic_interval_loss_scale/_proof

***

Use the notation and necessary normal forms of
[[theory/g0_cycles/L2606_joint_rank_residuals/_index|L2606]], which supplies
the common dependence ratio, the few-jump cases and the minimum bound.
The strict initial pair is supplied by
[[theory/g0_cycles/L2602_initial_mixed_residual_area/_index|L2602]].
All coordinates here are integral for the claimed ordinary-source bound.

## 1. Two restrictions supplied by the actual unit matching

Let a nontrivial ordinary source have K distinct odd values in increasing
order x_0 < ... < x_(K-1). Its connected rows are

    2^e_i y_(i+1) = 3 y_i + 1.

With the baseline 3, write

    x_j = 3+2j+2s_j,   s_j=sum_(l<=j) a_l,   a_l>=0 integral.

Every cut between x_(j-1) and x_j has an upcrossing. The largest possible
successor of any source below that cut is (3x_(j-1)+1)/2. Consequently

    2 a_j <= j-1+s_(j-1),                       1<=j<K.       (CUT)

This uses one connected closed matching and the literal maximum growth
of its actual edges. It is stronger than balancing unweighted cut counts.
It remains only a necessary condition: the source of a particular
upcrossing is not specified by this inequality.

Let N be the actual minimum. If N>23/5 then

    16 max y >= 27N+23.                                      (HEIGHT)

Indeed its outgoing exponent is one, so the next value is (3N+1)/2.
If that value has exponent one, the next value (9N+5)/4 is larger than
(27N+23)/16. An exponent at least three would return below N. The
remaining exponent two gives (9N+5)/8. Its next exponent cannot be at
least two when N>23/5, so it is one and produces (27N+23)/16.
For an ordinary nontrivial cycle N>=7: the only smaller odd candidates
3 and 5 reach 1 directly. Thus (HEIGHT) applies to the target domain.

## 2. The existing noncentral forms with an active adjacent gap

Assume the joint adjacent/prefix area vanishes noncentrally. On an
ordinary source, the N1/N2/N-/N0 forms from the joint classification are integral.
For N1, beta>=4. For N-, n=1-beta>=3. In N2, if an entry of t is one
then beta>=4; if its only entry is two, 2beta=2 mod6 is an integer,
so beta is an integer 1 mod3, and beta>1 again gives beta>=4.

Here are necessary bounds from (CUT) and (HEIGHT). An index is a rank
index, starting at zero. The inequalities are deliberately not claimed
to be converse characterizations.

| Form and placement | Necessary bound |
| --- | --- |
| N1, its active gap at 0 | 3d <= 4K-15 |
| N1, its active gap at j>0 | 6d <= j-2 |
| N-, its active gap at 0 | 17d <= 16K-60 |
| N-, its active gap at j>0 | 5d <= j-2 |
| N2, t_0=2 | 18d <= 4K-15 |
| N2, t_0=1 and the other active gap at j | 3d <= j-2 |
| N2, the first active gap at j>0, of mass 1 | 7d <= j-2 |
| N2, its sole gap of mass 2 at j>0 | 15d <= j-2 |

For example, N1 with its jump at zero has N>=8d+3 and

    max y-N <= 2K+4d-4.

The equivalent form `16(max y-N)>=11N+23` of (HEIGHT) gives
3d<=4K-15. For N- the corresponding bounds are N>=6d+3 and width
at most 2K+2d-4; they give 17d<=16K-60. The doubled initial N2
jump has N>=16d+3 and the same width bound, giving 18d<=4K-15.

For a jump after zero, apply (CUT) at that very gap. In N1 the total
background is at most 2d-1, so

    2d beta+3 eta_j <= j+2d-2,

and beta>=4 gives the listed 6d bound. In N- the total background is
at most d-1, giving `(2n-1)d+3r_j<=j-2`. In N2, before the first
jump there is only the background of total at most d-1; this gives
the bounds with coefficients 7 and 15. If t_0=1, the background and
the first jump precede the second, so `(beta-1)d<=j-2`.

In every feasible integral case in the table these imply

    3d <= 4K-15.                                             (ACTIVE)

They do not yet handle N0.

## 3. The two-block N0 repair fails, on an explicit family

N0 means that every a_j<2d, while 3d<=S=sum a_j<4d. The dependence
ratio is one. If j is the first prefix reaching 3d, its preceding
prefix P satisfies, by (CUT),

    2d-(j-1)/3 <= P < 2d.

This localizes the crossing, but does not bound d in terms of K.
The following K=8 family shows why CUT, HEIGHT, the correct minimum
step, the crossing edge, and odd nonmultiples of three still do not
exclude N0 at arbitrarily large dyadic d.

Take d=2^m with odd m>=3. Put

    N=(8d-7)/3 if this is not divisible by three,
      (8d+5)/3 otherwise,

    x=(N,4d-3,4d-1,4d+3,4d+5,4d+9,4d+11,6d+17).

These are increasing odd nonmultiples of three. N=3 mod4, its actual
unit successor belongs to x, and the penultimate value's actual unit
successor is the last value. The rank excesses have S=3d and lie in
N0. They satisfy CUT and HEIGHT for all these d. For example d=32
gives

    x=(83,125,127,131,133,137,139,209),
    a=(40,20,0,1,0,1,0,34).

This is not a cycle: 125 has unit successor 47, among other failed
incidences. Thus the stronger claim that these particular necessary
conditions force d=O(K) is false. The missing premise is the full
connected row matching, not integrality of the individual values.

## 4. Repair: add all cyclic rank-prefix transforms

For r=0,...,K-1 let R_r cyclically rotate the rank-gap coordinates,
and let T_r=C R_r, where C takes cumulative sums. T_r is a positive
integer unimodular matrix. Define

    W_(p,d) = ( B L_(pd)(a),
                ( B T_r^(-1) L_(pd)(T_r a) )_(0<=r<K) ),
    I^cyc_d = Gram(W_(2,d),W_(3,d)).

Each block has the same original forcing, without an independent edge
choice:

    B T_r^(-1) L_(pd)(T_r a)
      = (u-B T_r^(-1) rho_(pd)(T_r a))/(pd),   u=B a.

The entries are integral. Every shared value is still acted on by the
same original row matrix A, through B=A P. The transformed auxiliary
profiles need not be increasing. The original increasing lift and all
its rank-floor inequalities are retained separately.

The r=0 block is the joint prefix block since B C^(-1)=A Q. Each block
matrix is invertible. Therefore vanishing area is exactly a common
dependence ratio for the adjacent coordinates and every cyclic interval
sum of a. Nonnegative original tails imply nonnegative quotients for
all these intervals. This is a nonlinear orbit-conditioned collection
of full residuals, not an additive finite-window potential.

Initial strictness follows from the included first block of L2602. For
integer a, the zero-vector branch remains exactly S<3d. Central
proportionality remains exactly

    R=sum_j rho_(6d)(a_j)<2d.                                (CB)

Necessity follows from the already included adjacent and prefix blocks.
For sufficiency, the sum of the nonnegative residues on any interval
is at most R<2d, so that interval also satisfies the central relation.
Thus this repair does not dispose of either zero or central loss.

## 5. All intervals force the N0 mass into two coordinates

Suppose the cyclic-interval area vanishes in N0, and write S=3d+t,
0<=t<d. The ratio is one. Every cyclic interval sum lies below 2d or
at least 3d. Its complementary interval must satisfy the same condition.
Consequently any interval sum x has to lie in

    [0,t],  (d+t,2d),  or [3d,S].

Each individual a_j<2d is therefore either at most t or strictly greater
than d+t. Call the latter coordinates large. A contiguous run of small
coordinates has total at most t: its first partial sum above t would be
at most 2t<d+t, in a forbidden interval. There can be at most two large
coordinates because three exceed 3d+3t>=S. Zero large coordinates are
impossible by the small-run argument. One is impossible because it and
the remaining run sum to less than 2d+t<S. Hence there are exactly two,
at ranks i<j. Each of the two intervening cyclic runs has total at most t.

Apply CUT at the second large coordinate and use integrality:

    3a_j <= S+j-1,  a_j>=d+t+1,
    2t <= j-4.                                               (T)

If i>0, the background preceding the first large coordinate is at most
t. CUT there gives `2d+t<=i-3`, hence

    2d <= K-5.

If i=0, the background has total at most 2t, and the portion between
the two large coordinates has total at most t. CUT at j gives

    a_0 >= 2d-t-(j-1)/3.

Here N=3+2a_0>23/5. Since max y=2K+1+2S, HEIGHT gives

    6d <= 43t+9j+16K-53.

Using (T) and j<=K-1 yields

    12d <= 93K-339.

Combining this with ACTIVE proves the ordinary-source necessary condition

    I^cyc_d=0 noncentrally  ==>  d<8K.                       (NC)

It also implies `min y<68K+8` by the joint minimum bound. Neither
inequality excludes an ordinary cycle. They replace an unbounded N0
scale with an explicit scale relative to K. The K=8 family above is
strict for the cyclic-interval area; a cyclic interval crossing the end of its rank
list supplies a forbidden sum. This repair was tested before retention.
