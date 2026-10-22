---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/whole_plateau_descent/selective_relations
title: Selective relations in the complete paid module
desc: |
  A relation among several paid rows removes a determinant root only
  when its leading minor survives. The complete product price fits a
  larger per-root allowance. Literal size and denominator restrictions
  alone do not supply that relation; the binary supplier remains open.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T20:16:59Z
---

# Selective relations in the complete paid module

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/whole_plateau_descent/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/whole_plateau_descent/selective_relations/arithmetic_control|arithmetic_control]]: Proper integer-series rows have a positive integer comparison of
size 2^(2M), a growing genuine preceding segment, and full-module
defect at most six. Every independently evaluated row exceeds
the complete coefficient budget. Their future prefix is not binary.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/whole_plateau_descent/selective_relations/binary_matrix_lift|binary_matrix_lift]]: Parity excludes the integral conductor lift, and the full prefix
forces every determinant-one rational lift beyond its paid budget.
A polynomial determinant replaces its inverse by a linear scalar
equation. The simultaneous binary and literal construction is open.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/whole_plateau_descent/selective_relations/evidence/_index|evidence/]]: Exact several-row divisions, shared binary overlap identities,
the whole descent price, large-literal full-module controls,
and the failed triangular binary repair. No uniform supplier.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/whole_plateau_descent/selective_relations/matrix_normalization/_index|matrix_normalization/]]: Parity excludes the integral conductor lift. The full corrected
prefix also forces every determinant-one rational lift beyond its
paid coefficient budget. A polynomial determinant gives a distinct
linear-prefix successor whose simultaneous construction remains open.

***

This is author-recorded work by Plasma AI on the rank-two branch of
[whole-plateau descent](../_index.md). It retains that page's actual
integer weights, cap, contact and literal form. It does not exclude a
new arbitrary binary word or resolve L527.

The construction below allows a relation among the full affordable
collection. It proves the implication from a priced relation to a
root-order decrease, including the whole repeated price. The proposed
supplier from comparison size and denominator alone fails on the
[complete-module control](arithmetic_control.md), even with proper
rows and a genuine finite past. That control is not binary. The
[matrix-lift test](binary_matrix_lift.md) has a stronger failure:
parity excludes every odd-normalized matrix in both proposed degree
ranges. The [full-prefix pole proof](matrix_normalization/paid_pole_exclusion/_index.md)
also excludes determinant-one rational lifts at their paid budget.
A polynomial determinant gives a distinct linear-prefix construction,
still open. No uniform binary selecting theorem is asserted.

## A relation must preserve the leading minor

Keep the whole-plateau parameters and weights:

```text
M=2^n, k=M-1, d=n+6, D=3^d,
a=floor(d log_2 3)-2, x=2^a, q=x/D, R=Dz-x,
r=ceil(7M/d), L=M-r-1,
c_i=2^(sum_(j<i)b_j), e_j=log_2(c_(L+1)/c_(L+1-j)),
Q_j=2^e_j W_j, AW=0, P=(QH_M)_(degree<=L).
```

Let Sigma_H be all such integer-weight rows with maximum weight at
most H. Suppose their polynomial module has rank two but their
evaluated vectors span one line. Set

```text
mu=min ord_R(det(v,w)/z^M), v,w in Sigma_H,
```

where zero determinants are omitted. If mu=0 there are already two
independent evaluated vectors. If an evaluated row is zero, the
contracting operation z v/R from the owning page remains in Sigma_H.
Consequently a pair realizing a positive minimum mu cannot contain
a zero evaluated row: that division would lower its order.

A row with Q(q)=0 and P(q)!=0 separates every literal value. In the
remaining case choose an anchor v_* in a minimizing pair. A finite
allowed list v_i=(P_i,Q_i), including that pair and the anchor, gives

```text
m_i=Q_i(q),
eta_i=[det(v_*,v_i)/(z^M R^mu)]_(z=q).
```

The two rational functionals m and eta are independent. Indeed
m_*!=0, eta_*=0, and the other member of the minimizing pair has
nonzero eta. These are leading coefficients of determinants after
exact division, not an unproved higher-derivative denominator bound.

Seek integer polynomials F_i satisfying

```text
deg F_i+deg v_i<=L,
sum_i F_i(2q)m_i=0,
sum_i F_i(2q)eta_i!=0.                            (1)
```

Put T=sum_i F_i(2z)v_i and U=zT/R. Collinearity and the first
equality give T(q)=(0,0). Primitive integer division and the
weighted division lemma therefore give

```text
U has integral weights, cap L and contact at least M,
C=sum_i ||F_i(2z)||_1 ||rho(v_i)||_infinity,
||rho(U)||_infinity <= C/(D-2x).                  (2)
```

Here rho is the weight map. Every shift in F_i(2z) pays its factor
2^j. There is no free clearing of rational output coefficients.
The determinant identity is

```text
det(v_*,U)/z^M
 = (z/R) sum_i F_i(2z) det(v_*,v_i)/z^M.           (3)
```

Its R-order is exactly mu-1, by the second test in (1) and q!=0.
Retaining the old rows shows that the minimum order of the full
module at height max(H,C/(D-2x)) is at most mu-1. A later choice
from that larger cube cannot reset this order upwards.

Writing F_i=sum_j f_(i,j)z^j makes the missing construction exact:
find an integer vector in the kernel with columns (2q)^j m_i,
outside the kernel with columns (2q)^j eta_i, at cost

```text
sum_(i,j) |f_(i,j)| 2^j ||rho(v_i)||_infinity.       (4)
```

Constraint denominators can be cleared, but the integer kernel must
be saturated. A rational nullspace basis is not an integer generating
basis. Short relations annihilating both functionals do not advance
the descent. Constant coefficients prove existence of some relation
in (1), because m and eta are independent; they give no useful price.

The discrete word couples the contact and evaluation columns. With
epsilon_j=2^e_j q^j and
phi_j=epsilon_j sum_(t<=L-j)c_t q^t, the exact overlap identities are

```text
A_(h+1,j+1)=2^(b_(L-j)) A_(h,j),
epsilon_(j+1)=2^(b_(L-j))q epsilon_j,
phi_(j+1)=2^(b_(L-j))q phi_j-c_(L+1)q^(L+1).
```

Their ranges are j<L and, for the first equation, h<r-1. The SAME
bit controls all three equations. A uniform proof may use these
identities, but no bound on (4) follows merely from writing them down.

## The full product can tolerate a larger charge

At H_0=2^M the full-cube dimension argument gives, in its rank-two
branch,

```text
mu_0 <= [r log_2(L+1)+r(r-1)/2]/M
      = (49/2+o(1))M/d^2.
```

The complete reduced prefix containing the H_0 cube costs at most
2^(3M/2+o(M)). Its module contains the old module, so its minimum
order is no larger. Suppose every needed relation has

```text
tau=max(1,C/[(D-2x)H]),   log_2 tau<=d^2/16.       (5)
```

There are at most mu_0 charged steps. Their entire product gives

```text
log_2 H_final <= (3/2)M+(49/32+o(1))M
              = (97/32+o(1))M <4M.                (6)
```

A uniform o(d^2) addition per step also fits. A bound on the actual
total price suffices in place of (5). The prefix inflation is paid
once; recomputing another inflated prefix at every stage is not
included in (6).

The owning literal argument annihilates every row within weight
2^(4M), for every sufficiently late window under a fixed rational
seed. Thus reaching order zero contradicts that seed. This is a
conditional exclusion on cofinal windows where the construction is
supplied. Rank-one windows and arbitrary DIV*/TENDING profiles remain
separate obligations.

## Exact finite distinction between two and several rows

For integers p>=2 and 1<=mu<p, use the one-jump binary coefficients
c_i=1 for i<p and c_i=2 for i>=p. Take M=2p and

```text
v=(1+z+...+z^(p-1), 1-2z^p),
w=(1+z^p, 1-z),           det(v,w)=2z^M.
```

At cap p+mu set N=D^(2mu), (a_1,a_2,a_3)=(N,N+1,2N+1),
(b_1,b_2,b_3)=(1,1,3), and v_i=2(a_i v+b_i R^mu w).
These are integer-weight rows of contact M. Their pair-minor minimum
order is mu, and their evaluated multipliers are pairwise coprime.
Every nonzero constant relation between any two of their denominator
values has coefficient one-norm at least 2N+1. However

```text
v_1+v_2-v_3=-2R^mu w.
```

This three-row relation passes both tests in (1). Shifted division,
followed by the remaining individual common-root divisions, ends at
-2z^mu w and gives independent evaluations. Each division contracts
the actual weight norm.

This compares relation coefficient norms, not optimal heights of all
two-row outputs: cancellation can improve an output. It is also a
supplied-list control. The full binary cube contains the original
cheap rows and its bounded model. It is not an uncovered full-span
counterexample or a test of the universal bound (5).
The small finite controls test relative contraction at their actual
initial height; they are not whole-plateau instances of the 2^(4M)
literal budget.

## Literal restrictions and the remaining obligation

If all paid rows share t=P(q)/Q(q), literal equality requires
xi=-(1-2^d/D)t=y_k. The fixed-seed interfaces supply a fixed odd
denominator, signed growth at least c_nu 2^E_k, and height at most
C_nu 2^E_k, with M-1<=E_k<3(M-1). In particular
|xi|>=2^(M/2) and den(xi)<=D eventually. These necessary local
conditions are weaker than compatibility with one original seed.

The [arithmetic control](arithmetic_control.md) shows that properness,
a large positive integer comparison, a finite genuine preceding
segment, and small full-module defect do not imply a small root
price for integer series. Its comparison is of size 2^(2M), so
the coarse lower growth bound alone supplies no bounded-value exit.
The first future coefficient is negative. The same binary word must
control the contact matrix and the comparison; dropping that
coupling is the failed step.

The uniform relation bound remains open on binary words. The
[integral matrix test](binary_matrix_lift.md) fails: a first-doubling
parity argument forces degree greater than M/4-2, independently of
height. A finite-tail estimate also rules out degree o(M/d) at the
stated height even with a rational normalization. These restrictions
do not prove the actual binary supplier.

The [determinant-one rational construction](matrix_normalization/_index.md)
at degree ceil(4M/(3d)) fails too: the full corrected prefix forces
a clearing valuation of order Md, exceeding its O(M) coefficient
budget. This is not a proof of the binary relation supplier.
The [polynomial-determinant successor](matrix_normalization/paid_pole_exclusion/nonconstant_determinant.md)
replaces the inverse by a linear corrected-prefix equation and
preserves the conditional all-row price. Its simultaneous binary,
literal and coefficient construction remains open. A successful
construction would refute only the local relation supplier at the
stated paid stage, leaving the common global seed unresolved.

All arguments and [finite checks](evidence/_index.md) are author work.
No new binary exclusion, independent review or standing change is
claimed. The hard link remains the coupled binary price or an actual
literal exit on the same global word.
