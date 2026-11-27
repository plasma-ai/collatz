---
name: theory/g2_divergence/L10288_collisions_with_divergent_log_mass/_proof
title: "Proof of the fixed collision and mass tape"
desc: "An explicit alternating linear and quadratic block construction, exact moments, a direct mass lower bound and the fixed-lag rationality obstruction."
tags: []
sources: []
created: 2026-10-28T09:20:54Z
updated: 2026-10-28T09:20:54Z
---

# Proof of the fixed collision and mass tape

***

All measures are normalized Haar measures. The construction below fixes
one integer sequence once and for all. It is not a family of completed
orbit seeds and is not an actual shortcut orbit.

## Construction and arithmetic controls

Use the recurrence in the statement. The line and quadratic blocks both
have length L_j and start after R_j terms. Each successive increment in z
within the linear block and at its join is d_j; within the quadratic
block it is d_j+2h+1; at the next stage it is d_(j+1).
All are positive, and their minimum after stage j tends to infinity.
Thus x_t=4z_t+1 is increasing, x_0=401, and every fixed positive lag
satisfies x_(t+h)-x_t -> infinity. Also x_t+1=4z_t+2, so its depth is
always one and every time is full pd.

The recurrences imply a_j>=100d_j: this holds initially, and each
stage increases a by at least100 because L_j>=16384.
The height condition follows from 2(z_(t+1)-z_t)<=z_t.
For a linear step this is immediate from z_t>=a_j>=100d_j.
For a quadratic step it amounts to

    h^2+(d_j-4)h+b_j-2d_j-2>=0.

Since h^2+(d_j-4)h>=h^2-3h>=-9/4 and b_j>=100d_j,
this expression is positive. At a stage transition,
d_(j+1)<=2d_j and the previous value is at least100d_j.
Therefore the same inequality holds there too. Since x=4z+1,
it implies 2(x_(t+1)+1)<=3(x_t+1).

Exact forcing fails at the first transition: the line gives401->405,
whereas the shortcut ternary successor is602. No subsequent argument
turns the sequence into an orbit.

## Abundant same-lag collisions

At the cut N=R+2L, the line block supplies L-h starts with the same
spatial displacement 4dh for each lag 1<=h<L. Hence

    Cpair_N >= sum_(h=1)^(L-1) binom(L-h,2)=binom(L,3).     (1)

By construction R<=sqrt(L)/8, and L tends to infinity. Thus
N<=3L and the ratio of (1) to N^2 log N tends to infinity.
The calculation counts actual pairs in the one fixed tape.

## A simultaneous lower bound on logarithmic mass

At the same cut split F_N=P+G+Q into the earlier terms, the line block
and the quadratic block. The deterministic bound is |P|<=R.
Up to a unit monomial G=D_L(su^(4d)), so

    |G|<=2/|1-su^(4d)|.

Using |1-exp(2pi i t)|>=4 dist(t,Z), the set
|G|>sqrt(L)/8 has measure at most8/sqrt(L)<=1/16.

For Q, time orthogonality and cancellation of its linear spatial term
reduce the fourth-moment equation to equality of two sums of squares
with the same sum. These equations force the same unordered pair.
Consequently

    integral |Q|^2=L, integral |Q|^4=2L^2-L.               (2)

For X=|Q|^2, Cauchy-Schwarz on X>=L/2 gives measure at least
L^2/[4(2L^2-L)]>=1/8. Removing the exceptional set for G leaves
measure at least1/16. There R<=sqrt(L)/8 and

    |F_N| >= (1/sqrt2-1/4)sqrt(L)>sqrt(L/8).

Thus

    M_N >= (1/16)log(1+L/8).                              (3)

This gives a direct lower bound at the same cuts as the cubic
collision count. The retained finite checks verify (1)-(2) for the
stated small block lengths; (1)-(3) are proved for every stage.

## Divergence at every cut

For completeness, fixed-lag separation makes M_N tend to infinity
at all cuts, not merely along the stage ends. This uses the parameter
criterion of
[[theory/g2_divergence/L4404_integer_hardy_quotient_rationality/_index|L4404]]
at its retained author standing.

Suppose M_(N_j)<=C for an unbounded sequence of cuts. For fixed u define

    w_N(theta,u)=1+|F_N(exp(i theta),u)|^2,
    m_N(u)=integral_theta log w_N(theta,u),
    b_N(s,u)=exp(-1/2 integral_theta
                [(exp(i theta)+s)/(exp(i theta)-s)] log w_N(theta,u)).

This time outer factor is analytic in s and measurable in u.
Its boundary modulus is w_N^(-1/2), so b_N and b_N F_N are bounded
by one on the time disk. Also b_N(0,u)=exp(-m_N(u)/2) lies in (0,1]
and integral -log b_N(0,u)<=C/2.

Take weak-star subsequential limits h,g in the unit ball of
L-infinity(T^2); L1(T^2) is separable. The nonnegative time
frequencies remain, their coefficients are square summable in L2(u),
and, for each fixed time t, the finite product identity passes to the
limit because the coefficients u^(x_t) are eventually fixed.
Thus g_t=sum_(k<=t)h_k u^(x_(t-k)).

The limit h_0 is real in [0,1]. The functional integral -log h_0 is
weak-star lower semicontinuous: use
-log x=sup_(q>0)(1+log q-qx) and bounded measurable simple choices
of q. Therefore integral -log h_0<=C/2 and h_0>0 almost everywhere.
These are exactly the parameter Hardy-quotient hypotheses in L4404.
The fixed series F=sum_(t>=0)s^t u^(x_t), whose coefficients are
integer polynomials, belongs to Q(u)(s).

Clearing denominators gives a nonzero fixed recurrence

    sum_(k=0)^q q_k(u)u^(x_(t-k))=0

for all sufficiently large t, with q_k in Q[u].
Fixed-lag separation makes the finite spatial supports of its nonzero
summands eventually disjoint, so they cannot cancel. This contradiction
rules out every bounded-mass subsequence. Since M_N>=0, it proves
M_N -> infinity.

Only the explicit gap separation, not the shortcut map, was used in
this last contradiction. Integer formal tapes satisfy the coefficient
hypothesis of L4404; what they need not supply is the bounded mass or
the exact orbit equations of a particular application.

## Logical consequence and limitation

A necessary implication from bounded mass to a large collision count
does not imply that divergent mass forces a small collision count.
The present fixed tape has both divergent mass and much larger
collision counts on unbounded cuts, while preserving the shallow and
height controls. Its forcing failure is explicit.

An assertion restricted to actual divergent shortcut orbits is not
refuted by this tape. Such an assertion needs an additional arithmetic
proof. Neither this counterexample nor the equivalence of a supplier
to its target establishes exhaustion of that arithmetic approach.
