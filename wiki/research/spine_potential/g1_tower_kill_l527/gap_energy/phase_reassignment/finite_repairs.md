---
name: research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/finite_repairs
desc: Exact one-residual transport prices, complete shift optimization, and the limits of nested relations and moving-bank peeling on retained integral fixtures.
tags: []
sources: []
created: 2026-10-27T09:30:00Z
updated: 2026-10-27T12:48:30Z
---

# research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/finite_repairs

Use the fixed bank, complete tolls and functional Phi of the
[[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/_index|full sketch]].
The claims here are author-recorded. The
[[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/evidence/_index|executable evidence]]
regenerates the exact inputs; displayed logarithms are for presentation.

## Terminal block and a signed lower-phase source

If [l,K) is a maximal all-one block of 3^a B_j-1, let r be its low
remainder and D=2^l-1-r. The left endpoint of a maximal block of an
even number has l>=1 and a preceding zero, so D>0. Its upper endpoint
gives an odd Q such that

    L=2^(N+K)Q=3^(O+a)B_0+sum_i 3^a T_i+2^N D.      (1)

The analogous lower bound for Phi gains K-log D>=K-l, but provides no
ranked interval assignment. Put A=O+a and denote the unchanged positive
terms by X_i. For every b<A and r>=0 there is an exact operation

    Z=3^A B_0=U+E,
    U=2^r 3^b B_0,
    E=3^b B_0(3^(A-b)-2^r),
    L=U+E+sum_i X_i.                                (2)

The residual retains its sign, full coefficient, source dependence,
dyadic support, and actual phase. The original toll indices remain
their ancestry labels; no new packing rank is inferred.

Let g be the old gcd, g'=gcd(g,U), h=A-b, z=out(3^h-2^r), and
M=max(L,U). The source and residual outside factors, and all remaining
factors, give the exact price

    Phi_new-Phi_old
      =log(M/L)+log(g/g')-log(out(B_0)/out(g))-log z.  (3)

Indeed 3 does not divide 3^h-2^r, the outside part of the common gcd
is unchanged, the old source contributes one outside bank factor, and
the new pair contributes two such factors and z. Also |E|<=M, so M
is the new maximum. No omitted correction is hidden by a congruence.

When E<0, nondegeneracy requires a check. A proper zero subsum is
equivalent to -E being a subset sum of the unchanged X_i; the only
other possibility is its complementary subsum involving L and U.
In the fixtures these X_i have distinct dyadic valuations, so successive
low bits force each subset choice and decide membership exactly. All
tested splits pass. Positivity alone does not prove the signed case.

## Merging the entire residual

The alternative operation is L=U+(L-U). Its three nonzero coordinates
are nondegenerate. It retains the entire signed residual, but divides
the nominal clock by the full gcd. Write L=2^W Q with Q odd,
V=3^b B_0, and assume v3(V)!=v3(Q). For r!=W,

    2^Phi=[g_*^2/(out(B_0)out(Q))]
           *max(L,2^r V)/|L-2^r V|,
    g_*=gcd(out(B_0),out(Q)).                        (4)

Direct cancellation of the minimum dyadic and ternary valuations gives
(4). Its last ratio increases to the crossing 2^r V=L and decreases
after it. Consequently the complete nonnegative shift domain reduces
to r=0, r=W, and the two integer neighbors of the crossing. The r=W
case is evaluated separately because its residual can have extra
2-content. Integer comparisons locate the crossing. Equal ternary
valuations are outside this reduction, and the checker explicitly
rejects that case instead of claiming coverage.

The finite input uses the longest terminal block at a=0 for each
listed prefix. Split (2) tests every h=1,...,A with shifts zero,
floor(log2(3^h)) and its successor. The merged repair tests every
b=0,...,A-1 and, by (4), every r>=0.

| Fixture / rows | Original Phi | Best tested split | Best merged, all shifts |
| --- | ---: | ---: | ---: |
| CRT / 1 | -595.360875 | -1448.891675 | -1537.165560 |
| CRT / 2 | -154.943079 | -1008.473879 | -693.945837 |
| Deep / 1 | -9259.112757 | -19543.810477 | -21159.397040 |
| Deep / 2 | -8746.112757 | -19030.810477 | -21448.799576 |
| Deep / 19 | 4.887243 | -10279.810477 | -26536.966992 |

The deep full merged optimum has b=9087,r=1054 and positive residual;
CRT's full optimum has b=0,r=1312 and negative residual. The split
winner is h=1,r=2 in all five cases. Exact integer cross-products,
rather than rounded Phi, decide every winner and comparison. These
failures concern the stated operations and input domain, not all paid
phase assignments. The old literal ranked optima 14897/25 and 25047/50
remain values of a different functional, as recorded in
[[research/spine_potential/g1_tower_kill_l527/gap_energy/terminal_inventory|terminal inventory]].

## Several source copies and block normalization

The sublinear-count construction of
[[theory/g1_tower/L3832_sparse_source_rephasing/_index|L3832]] passes
the full equality and price check but is expensive on these finite
banks, which have large outside factors.

| Fixture / rows | Source exponent | Phase cap | Copies | Expanded Phi |
| --- | ---: | ---: | ---: | ---: |
| CRT / 1 | 128 | 11 | 37 | -31337.411017 |
| CRT / 2 | 256 | 16 | 70 | -59077.205852 |
| Deep / 1 | 512 | 22 | 129 | -1325753.545681 |
| Deep / 2 | 1024 | 32 | 235 | -2415462.497947 |
| Deep / 19 | 9752 | 98 | 1888 | -19408002.885632 |

Every row has min b_t=0. On the full deep fixture the bounding supports
of 1371 whole coefficients overlap at one point; sorting by dyadic
start gives 863 adjacent phase descents. These are coefficient supports,
not all-one intervals. The finite costs do not refute the asymptotic
theorem, which fixes B_0 before letting the prefix grow.

The
[[theory/g1_tower/L3831_paid_toll_normalization/_index|paid toll normalization]]
leaves the two CRT and nineteen deep tolls unchanged. It merges both
tolls in every tested integral phase-reversal instance. The free model
G=1,d=2,o=0 with coefficients (1,1,9) gives terms
3^6,2^3*3^4,2^6*3^4: the last two merge to phase six, then the entire
sum is 3^8. This is a genuine cascade, and not an orbit claim (the
free coefficients do not obey the G=1 carry upper bound). Every triple
of odd coefficients at most 81 is tested in this model: 68921 triples,
12711 with merges, and at most two merges. All 2711 eligible actual pd
subwindows from seeds 1 through 500 satisfy the geometric estimate;
none needs a merge. The explicit integral reversal family supplies the
nontrivial actual cases.

A local two-term estimate is also useful. For adjacent raw terms,
put h=d_(i+1)+o_(i+1), a=v3(A_i), b=v3(A_(i+1)), and k=G_i+d_(i+1).
If b>=h+a, then

    out(3^h A_i+2^k A_(i+1))/(out(A_i)out(A_(i+1)))
      <= 1/out(A_(i+1))+2^k 3^(b-h)/A_i
      <= 3^b [3^(-d_(i+1))+2(2/3)^d_(i+1)].         (5)

Use A_i>=2^(G_i-1) and b>=d_(i+1). Additional ternary cancellation
in a tie only improves the estimate. The bracket is at most one for
depth at least two, and at most 5/3 for depth one. The finite scan of
10167 eligible adjacent pairs has 786 overlaps, all depth-one ties;
the integral reversal family tests deeper cases. Iterating (5) alone
can recharge a merged coefficient; L3831 supplies the cumulative
single-use proof.

## Nested relations and moving-bank costs

The normalized prefixes B_0+sum_i 2^N_i 3^(-O_i-o_i)A_i are nested.
Retained exact integer-kernel witnesses span the rational relation
space for CRT prefixes one and two and deep prefixes one, two, three
and six. The smallest maximum coefficient bit lengths found are
905,363 and 11100,812,812,812 respectively. These are found witnesses,
not claims that a lattice search always finds shortest relations.

For the deep unit-toll rows, a separate lower bound is elementary.
In any nonzero relation, reduce at its last involved toll modulo the
ternary gap to the preceding toll. Its coefficient must be divisible
by 3^d for that gap. If only the source and first toll occur, a
coefficient has magnitude at least B_0. Thus every relation pays at
least the minimum of those quantities, giving the 812-bit scale when
there are at least two tolls. Nesting alone cannot imply uniformly
small relations over these finite chains. A theorem forcing an extra
relation from a sufficiently large arithmetic violation remains open.

Merging the source and the first toll gives the exact identity

    3^O B_0+3^(O-o_0)A_0=2^k_0 3^(O-O_1)B_1.

Every remaining coordinate is divisible by 2^k_0. This is a moving-bank
restart with preliminary price

    -k_0+log out(B_0)+log out(A_0)-log out(B_1),       (6)

followed by the full gcd correction. In the nineteen-row deep fixture,
Phi is -514.112757 initially, -1328.783483 after one peel, and
-15152.826414 after eighteen. In CRT one peel improves Phi by
107.696237. There is no inferred universal sign rule or constant-cost
elimination theorem.

The fixed-term estimate
[[theory/g1_tower/L1452_fixed_term_run_concentration/_index|L1452]]
and late exit mass give only the boundary-corrected inequality

    (1+epsilon)log m_i
      >(delta_0-alpha epsilon)N(i,k)
        -epsilon alpha d_i-c(k,epsilon).             (7)

At an H1 anchor minimizing all future anchor depths, N(i,k)>=k d_i.
Such anchors occur cofinally. Equation (7) then has coefficient
delta_0-alpha epsilon(1+1/k) on N(i,k). It is a lower bank-cost bound;
it supplies no cheap-restart upper bound.

Actual finite parity realizers of 1^D 0 (1^d 0)^6 with
(D,d)=(256,16),(1024,24),(4096,32),(16384,40) have, just after the
drop, log m divided by the next five exit-stretch lengths equal to
5.784186,13.979606,40.350528,127.663912. In the last case log m is
26171.102022 and those five lengths sum to 205. The evidence checks
the complete finite parity windows and exact mantissas; it does not
turn them into one H1 orbit. Depth collapse is not by itself a cheap
bank restart.

The free least-positive-residue staircase test is likewise insufficient:
with fixed B_0 in {1,7,27}, phase increments in
{1,2,3,4,6,8,12,16,24,32}, dyadic increments at most 64, beam width
80 and forty rows, it only explores formal affine chains. Neither a
finite beam nor a positive odd residue proves the complete pd geometry
or a uniform arithmetic theorem. Its useful lesson is to retain the
actual complete-stretch lower bound in (1) of the full sketch, rather
than treating every positive reset coefficient as a realizable row.

## Controls

Three complete stretches of the 3x-1 cycle 5,7,10 in y=x-1 have
N=9,O=6, original terminal Phi=10.192645 and best merged Phi=4.299560.
The 5x+1 cycle 1,3,8,4,2 in y=3x+1 has N=15,O=6 and corresponding
values 8.770580,5.415037. Each all-shift test checks its actual parity,
source congruence, signed tolls and gcd. These cycles remain intact.

The negative-toll source expansion has source B_0=9,A=6 and copies
5184,1296,81; its other coordinates are
-729,-648,-576,3584,-8192. The proper subsum
1296+81-729-648=0 shows why the positive nondegeneracy proof cannot be
extended to arbitrary signed input. All copied coefficients remain paid.

The seed-seven rational banks are (1/8,1/8), (27/32,35/32),
(81/256,201/256), (243/4096,2395/4096). Weights
(629,-963,295,195) and scales (9,1,1,1) give exactly
(9/4096,-63/4096), preserving Delta(u)=9(u-7)/4096 at u=7.

The failed one-residual, free-order and cheap-restart shortcuts do not
close the signed route. Paid cumulative normalization and low-phase
source expansion supply genuine replacements. Their remaining joint
outside-coefficient and residual-valuation cost is the open link, as
the full sketch and grouping interface state. The
[[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/signed_transport/_index|paid terminal-transfer repair]]
permits large signed coefficients and solves their exact endpoint-factor
congruence. Its real finite gains retain the complete norm; the actual
H1 residue supplier and binary support/rank assignment remain open.
