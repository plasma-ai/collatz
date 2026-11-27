---
name: theory/g0_cycles/L2606_joint_rank_residuals/_proof
desc: Adding full prefix residuals limits noncentral dependence to few jumps and central dependence to one total-residue budget.
tags: []
sources: []
created: 2026-10-27T23:35:00Z
updated: 2026-10-27T23:35:00Z
---

# theory/g0_cycles/L2606_joint_rank_residuals/_proof

***

## 1. Both blocks keep the original unit equation

Let `2^e_i y_(i+1) = m y_i + c` be one connected positive source with
distinct odd rational values, common reduced denominator q prime to six,
and actual increasing order sigma. For the positive-unit application use
m=3, c=1, lower bound L=3 and y_i>1. Put

    (A v)_i = 2^e_i v_(i+1) - m v_i,
    (Q v)_sigma(j) = v_j,
    (C v)_j = sum_(l<=j) v_l,
    P = Q C, B = A P,
    h0_sigma(j) = L+2j,
    a_0 = (y_sigma(0)-L)/2,
    a_j = (y_sigma(j)-y_sigma(j-1))/2-1,
    u = (c*1-A*h0)/2 = B a.

Thus C is unimodular, and B C^(-1)=A Q. For s prime to q let
`rho_s(x)` be the integer in [0,s) congruent to x modulo s, and put
`L_s(x)=(x-rho_s(x))/s`, componentwise. Define the two-block residual

    G_(p,d) = ( B L_(pd)(a), A Q L_(pd)(C a) ),  p=2,3,
    I_d = ||G_(2,d)||^2 ||G_(3,d)||^2 - <G_(2,d),G_(3,d)>^2.

Every entry of G is integral. Indeed the two block formulas are

    B L_(pd)(a) = (u-B rho_(pd)(a))/(pd),
    A Q L_(pd)(Ca) = (u-A Q rho_(pd)(Ca))/(pd).

The numerators are integral and zero modulo pd. Both use the same original
u; no value or row is independently lifted. The second block is the row
residual of `h0+2Q rho_(pd)(Ca)`. That profile need not be increasing;
no minimal-profile claim is made about it. The original increasing lift
and its entire rank-floor condition are retained separately.

Assume all original modulus-12d rank floors survive:
`a_j >= rho_(6d)(a_j)` for every j. Then all adjacent and prefix quotients
in both blocks are nonnegative. To see this for a prefix, sum the
nonnegative tails `a_j-rho_(6d)(a_j)` and observe that replacing the sum
of the nonnegative residues by its least residue only decreases it.

A, B, C and Q are invertible. Consequently I_d=0 is equivalent to a
single common dependence ratio for the adjacent quotient pair and the
prefix quotient pair. This is why using the full residual blocks, rather
than appending unrelated scalar edge moments, matters.

At d=1, the first block is the pair of
[[theory/g0_cycles/L2602_initial_mixed_residual_area/_index|L2602]],
which supplies initial strictness. Thus I_1>0 on its stated
positive-unit domain. For an integer source, put S=sum a_j. Once 3d>S,
the whole ternary block vanishes, so I_d=0. First-loss exclusion remains
necessary; adding the prefix block has not removed integer absorption.

## 2. Noncentral dependence has at most two active adjacent gaps

Suppose both stacked vectors are nonzero and
`G_(2,d)=lambda G_(3,d)`, lambda>0, lambda!=3/2. Write

    b = L_d(a), u2 = rho_2(b), v3 = rho_3(b),
    beta = 2lambda/(2lambda-3), t=v3-u2.

By the full-vector classification of
[[theory/g0_cycles/L2603_mixed_residual_dependence/_index|L2603]], the adjacent dependence gives `b=u2+beta*t`, with table

| rho_6(b) | u2 | t | b |
| --- | ---: | ---: | --- |
| 0 | 0 | 0 | 0 |
| 1 | 1 | 0 | 1 |
| 2 | 0 | 2 | 2 beta |
| 3 | 1 | -1 | 1-beta |
| 4 | 0 | 1 | beta |
| 5 | 1 | 1 | 1+beta |

For beta>1, t has entries 0,1,2. For beta<0, t has entries -1,0,
and any -1 entry has b=1-beta>=3. The same table holds for every
prefix quotient. In particular, with `bS=L_d(S)`,

    bS = sum b_j + floor(sum rho_d(a_j)/d) >= sum b_j.

For beta>1 the table bounds bS by 2beta. Since
`sum b_j >= beta sum t_j`, we obtain `sum t_j<=2`.
For beta<0 the table bounds bS by 1-beta. Every nonzero t_j contributes
1-beta to sum b, so there is at most one such j.

If t=0, b and hence a are integral, so q=1. Otherwise, write beta=p/Q0
in lowest terms. By the full-vector classification of
[[theory/g0_cycles/L2603_mixed_residual_dependence/_index|L2603]], `q|Q0` and `Q0|B t` coordinatewise.
The vector Pt has one sign and absolute values at most sum|t|. Therefore

    q <= max_i |(B t)_i| <= max(m,2^max(e_i)) sum |t_i|
      <= 2 max(m,2^max(e_i)).

The same last bound is automatic when q=1. For the positive unit it is
`q <= 2^(max(e_i)+1)`. This removes the factor K from the single-block bound.
It still permits q=1 and does not exclude an ordinary cycle.

## 3. Exact noncentral normal forms

Put r=rho_d(a), and let kappa_j be the integer carry in the sum of
the first j+1 entries of r. A prefix quotient increases at an inactive
coordinate t_j=0 by at most two, since b_j is zero or one and the
new residue carry is zero or one.

If beta>1 and sum t=2, the bound bS<=2beta and the identity for bS
force all u2_j and the total residue carry to be zero. Thus

    a = r + d beta t,  sum r < d,  t in {0,1,2}^K, sum t=2.       (N2)

If beta>1 and sum t=1, its sole active coordinate has t=1. The
floor hypothesis and the table force beta>=4. Before that coordinate,
prefix quotients cannot jump from {0,1} to beta: inactive increments
are at most two and beta-1>=3. At the active coordinate the increment
is at most beta+2, so the new value cannot be 2beta; afterward another
inactive increment cannot bridge beta+1 to 2beta. Hence bS<=beta+1.
With eta=r+d*u2 this yields

    a = eta + d beta e_j,  eta>=0 integral, sum eta < 2d.          (N1)

If beta<0 and t is nonzero, its sole active coordinate already
contributes the maximum allowed value 1-beta to bS. All other b_j
and the total residue carry vanish. Thus

    a = r + d(1-beta)e_j,  sum r<d.                              (N-)

There is a small but necessary exception to those forms. If t=0,
a is integral and each a_j<2d. The nonzero prefix pair still can be
dependent. Its beta must be -2: positive integral b values in the
positive-beta branch first occur at four or higher, and in the
negative-beta branch they are 3,9,15,...; a prefix with increments
at most two cannot reach any of these from {0,1}, except three.
Thus precisely the following necessary conditions hold in this case:

    q=1, beta=-2, all a_j<2d, 3d<=S<4d.                         (N0)

These are necessary normal forms, not converse characterizations by
the displayed inequalities alone. They are checked on 33,330 integer
profile/scale states and on additional rational profiles; the proofs
above, rather than the checks, supply the universal statements.

For integer sources the zero-vector branch is exactly S<3d, since
the total prefix is the largest nonnegative prefix and the ternary
quotients all vanish exactly below that threshold.

The unit minimum gives a useful, deliberately loose size corollary:
in any noncentral state satisfying the original floor hypothesis,

    min y < 4K + 8d + 8.                                       (N-size)

Here is a proof retaining the actual successor of the minimum. In N0,
or if the active jump is after rank zero, min y<4d+3. Otherwise write
the ordered source as `H_j+C*T_j`, where
`H_j=3+2j+2 sum_(l<=j) eta_l` and T is the cumulative jump vector.
In N1 there is one level, `Hmax<2K+4d+1`; the required successor
`(3N+1)/2` gives `N+1<=2(Hmax-H0)`, which is stronger than N-size.
N- and a doubled initial jump in N2 have one level with an even smaller
background. In the remaining N2 case T starts at one and later rises
to two, and `Hmax<2K+2d+1`. If the minimum's successor is in the
first level, the same width bound applies. If it is in the second,
`(3(H0+C)+1)/2 >= H0+2C`, so C<=H0+1 and N<=2H0+1<4d+7.
This proves the claimed loose bound in every case. It localizes this
branch; it gives no contradiction at scales comparable to the minimum.

## 4. Central dependence is one total-residue budget

For lambda=3/2 the adjacent dependence requires
`rho_2(b)=rho_3(b)`. Equivalently each
`r6_j=rho_(6d)(a_j)` lies in [0,2d). The prefix block requires the
same for every prefix sum of a. Suppose the sum of the r6_j first
reaches 2d. Its preceding partial sum and its last summand are both
below 2d, so that sum is below 4d<6d. It is its own residue and
contradicts the prefix condition. Conversely a total below 2d makes
every prefix satisfy the condition. Thus

    G_(2,d)=(3/2)G_(3,d)  iff  R:=sum_j rho_(6d)(a_j) < 2d.      (CB)

This includes the case where both vectors vanish. In the nonzero
central branch at least one tail is nonzero. The common ordinary
rank profile has

    Hmax = 2K+1+2R < 2K+4d+1,       (L=3).

Now suppose m=3, c>0, min y>c, and c=1 modulo 12d. Its actual minimum
has outgoing exponent one. The first H value is therefore 3 modulo
4, and every H value is nonzero modulo 3. Thus Hmin>=7. The K least
odd numbers >=7 not divisible by three give

    R >= floor(K/2)+2,
    K <= 4d-5.                                                 (CB-size)

In particular Hmax<12d, so this profile consists of distinct, correctly
ordered representatives in one modulus interval. This global condition
excludes the cumulative wraps allowed by the separate common-profile test.

There is no nonzero central state of this stronger kind at d=1 or d=2
on that domain. At d=1 the K bound is impossible. At d=2 it gives
K<=3. For K<=2, the product inequalities
`3^K<2^E<4^K` already exclude a source with every y/c>1. For K=3
they force E=5. The two exponent multisets are {1,1,3} and {1,2,2};
up to rotation their unit sources are (19,31,49)/5 and (23,37,29)/5.
Their minimum residues modulo 24 are 23 and 19, respectively. Central
at d=2 would require Hmin<=9 and Hmin=3 mod4, nonzero mod3, hence
Hmin=7. Neither source qualifies. This finite classification uses
literal forcing and is not an assertion about all d.
