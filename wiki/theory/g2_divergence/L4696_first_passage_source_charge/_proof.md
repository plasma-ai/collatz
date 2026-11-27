---
name: theory/g2_divergence/L4696_first_passage_source_charge/_proof
title: First passages preserve a margin but require a completion rate
desc: Exact pre-step deposits separate a proved input charge from the unproved rate and complete-future output obligations.
tags: []
sources: []
created: 2026-10-28T08:40:00Z
updated: 2026-10-28T08:40:00Z
---

# First passages preserve a margin but require a completion rate

***

All products are homogeneous products of the actual original orbits.
For a group starting at t_j, write H(s)=P_x(t_j+s)/P_x(t_j) and
G(s)=P_y(t_j+s)/P_y(t_j). Its even deposits are sums of 1/H(s) and
1/G(s) before the corresponding even steps. Thus

    Z_next=H_j(Z+E_j),
    y_next+1=G_j(y+1+A_j).

The comparison slope changes by 1,3 or 1/3 at each shortcut step. Before
the first strict fall it is at least a_j, so G(s)>=H(s). At the fall it
is exactly a_j/3; this is an input odd/source even step. Hence

    G_j=H_j/3,
    A_j<=sum_(s<ell_j)1/H(s),
    V_j-V_next/G_j=a_j^2(2Z/3-E_j/3).             (1)

No assumption on source nonrepetition enters these identities.

## A complete input bound on W words

For W_r=(110)^r0 put v=(8/9)^r. Direct summation over the r triples
and the final even step gives

    H_r=1/(2v),       S_r=sum_(s<3r+1)1/H(s)=19-18v.

Let M=5378787/7153. Since r>=6,

    S_r+M/H_r=19+(2M-18)v<=M,

with equality at r=6. Iteration and positivity bound the complete
all-step reciprocal sum at every W boundary by M. At an internal
phase the recurrence for the remaining sum is R -> 1+2R/3 at an
odd step and R -> 1+2R at an even step, read backwards. The last
I-even followed by the extra even gives the bound 3+4M. Earlier
triples map R to 19/9+8R/9, towards the fixed point 19; intervening
odd steps cannot raise a value above 3+4M. Therefore every phase has
the complete bound

    M_all=3+4M=21536607/7153.                      (2)

Every subinterval of a W concatenation has homogeneous gain at least
1/4. A full I expands, a full W expands for r>=6, and the largest
remaining partial loss is its two consecutive even steps. Thus every
completed first-passage group has G_j=H_j/3>=1/12. This is a gain
floor, not an expansion assertion.

At a block start x+5 is a positive multiple of 2^(3r). Under an I
triple x+5 multiplies by 9/8, and across a full W block
x_next+5=H_r(x+5)+5/2. Internal states are no smaller than the block
start. Consequently Z>=2^18-4>2M_all at every phase. Applying (1)
with E_j<=M_all proves the half-margin V_j/2 and A_j<=M_all.

## An arbitrary divergent input

For one divergent positive integer input all its states are distinct.
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000's uniform finite-prefix bound]]
therefore bounds its infinite reciprocal sum by monotone passage to
the limit. Its tails tend to zero. At every sufficiently late cut,

    R=sum_(s>=0)1/(x_s+1)<=1/3.

Here s is local to the cut and Z=x_0+1. The exact product correction is

    Q_s=(x_s+1)/(P_x(s)Z)
       =product_(u<s,x_u even)(1+1/(x_u+1)).

For nonnegative terms with sum at most R<1, expanding the product
and bounding each elementary symmetric sum by R^k gives
Q_s<=1/(1-R). Therefore

    sum_s 1/P_x(s)<=ZR/(1-R),
    E_j<=ZR/(1-R)<=Z/2.

The pre-stop comparison G(s)>=H(s) supplies the same bound for A_j.
Equation (1) now proves the half-margin at every sufficiently late
first passage, without an input language assumption. Only the input
uses L6000; applying distinctness to the unproved divergent source
would be circular.

## The unpaid quantity is a geometric completion rate

Use one fixed normalization P_x(0)=P_y(0)=1 and put

    K_x(t)=(x_t+1)/P_x(t),       L_y(t)=(y_t+1)/P_y(t).

The preceding input product bound gives constants 0<c<=K_x(t)<=C_x
on the whole input future. Direct substitution yields

    V_j/P_y(t_j)=a0 a_j K_x(t_j),
    A_j/V_j=(L_y(t_(j+1))-L_y(t_j))/(a0 a_j K_x(t_j)).  (3)

For infinitely many first passages a_j=a_*3^(-j). Thus boundedness
of A_j/V_j is equivalent to

    L_y(t_(j+1))-L_y(t_j)<=C 3^(-j).              (4)

Summing (4) bounds the complete tail by another constant times
3^(-j). The nonnegative completed deposits at every intermediate
clock lie between consecutive record values, so this really is the
whole source completion L_y(infinity). Conversely a bound for the
whole tail bounds each increment. This proves the stated equivalence.
Convergence of a positive series alone would not give this rate.

For comparison with a remaining-deposit budget, if A_j<=K V_j and
(1) has its half-margin, then

    A_j+2K V_next/G_j<=2K V_j.

Divide by the original P_y(t_j) and telescope. This also proves finite
total completed source deposits. A bounded positive shortcut orbit is
eventually cyclic. Its cycle has at least one even step, and the exact
cycle equation Z=G(Z+A), A>0, forces G<1. Repetition then makes its
completed deposits infinite. Finite completion thus implies source
divergence. Equivalently an unbounded deterministic positive integer
orbit must tend to infinity, since a repeated bounded value would make
it eventually periodic.

If there are only finitely many records, the comparison slope has a
positive lower bound. The input satisfies P_x(t)=(x_t+1)/K_x(t) ->
infinity, so P_y(t)>=c P_x(t) -> infinity. The shifted source identity
then proves source divergence directly. Neither case supplies H2.

## A complete depth consumer

Assume infinitely many records and let ell_j=t_(j+1)-t_j. The final
source step of every group is even. For any u in the j-th group its
initial odd run has length at most ell_j-1-(u-t_j). Consequently

    3d(y_u)-2(u-t_i)
      <=3(ell_j-1)-2(t_j-t_i)-5(u-t_j)
      <=3(ell_j-1)-2(t_j-t_i).

Taking the supremum over every future group and every clock in it gives

    D(y_(t_i))<=sup_(j>=i)[3(ell_j-1)-2(t_j-t_i)]. (5)

[[theory/g2_divergence/L4506_depth_envelope_h2_transfer/_index|L4506 turns cofinal boundedness of this complete envelope into H2]].
Equation (5) is not an assertion that its right side is bounded or has
bounded limit inferior. Uniform bounds at every record fail on the
guarded finite families of L4697; cofinal bounds along one actual
original remain a separate question.

The literal input arithmetic is ternary. For 3x-1 even deposits reverse
sign. The reciprocal proof consumed through L6000 is specific to the
ternary map and is not a quinary reciprocal theorem; the relevant
quinary density interval between 1/2 and log_5(2) is empty. Native
signed and quinary cycles are replayed by the shared evidence and no
divergence conclusion is applied to them. All conclusions here are
author-recorded and retain L6000's stated standing.
