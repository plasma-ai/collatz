---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/coefficient_profiles/auxiliary
title: "Conditional determinant and parity mechanisms"
desc: "Exact adjacent-minor identities and parity recovery, with the unresolved degree and boundary hypotheses retained."
tags: []
sources: []
created: 2026-10-29T05:10:00Z
updated: 2026-10-29T05:10:00Z
---

# Conditional determinant and parity mechanisms

***

The following conditional mechanisms retain their exact hypotheses. They are
not substitutes for the open all-word height and transversality input. The
free-minor construction uses the formal unit chart of L9967 and the boundary
certificate of L9966; no external source theorem is added.

## Adjacent support-restricted determinant identity

For a column set J with |J|=n+1, let R^J have components equal to the
signed n-by-n minors of T[1..n;J] (zero off J), so that TR^J=0. Expanding
row n+1 of T-hat by Laplace gives f_(R^J)+R^J_0 Y^Phi(n+1)
= +-det T-hat[1..n+1;J]. Hence, if 0 is not in J and 0 is in J',

    Delta(R^J,R^J') = +- det T[1..n;J'\{0}] * det T-hat[1..n+1;J].

Take J={1..n+1} and J'={0..n}, the Pade denominators [M-1/n] and [M/n].
Both factors are Toeplitz principal blocks with Y^0 on the diagonal. Their
constant matrices are banded on Z0. If Z0 is {0}, {0,1} or {-1,0}, the
constant matrix is the identity or uni-triangular bidiagonal, with
determinant 1. If Z0={-1,0,1} (eps_(M-1)=1, eps_M=0), it is the
tridiagonal all-ones determinant D_m in {0,+-1}, with D_m=0 iff
m=2 mod 3. Now let g, g' be the full polynomial gcds, contents included.
The primitive rows R'=R^J/g and U'=R^J'/g' satisfy
Delta(R',U') g g'=Delta(R^J,R^J'). When both determinant factors have constant term +-1, evaluating at 0 forces g(0),g'(0)=+-1
and Delta(R',U')(0)=+-1. So two primitive integral kernel rows with odd
constant boundary determinant exist for **every** word, except when
Z0={-1,0,1} and n is not 0 mod 3. Before division, the
coefficients are signed permutation counts, at most n!.


The raw determinant degrees have a cubic upper bound. The identity does not
prove a quadratic bound after common-factor division, nor a cofinal lower
bound forbidding such a repair. All divisions here are exact in Z[Y].

## Conditional parity recovery

Let R_1..R_r be Q(Y)-independent integral kernel rows of degree <=D with
heights H_i. In the unit chart at Y=0 (L9967), take the r-by-(n+1) free
block B and an r-subset S of free columns minimizing h=ord_Y det B_S. Set
p=det B_S and A=adj(B_S). By minimality of h, every Cramer minor of B
(with one S-column replaced) has order >=h. So all free, and hence (by the
integral formal chart) all, coordinates of A R vanish to order >=h, and

    G=Y^(-h) A_(<=h) R

is exact in Z[Y]. G has degree <=D, heights <= r!(D+1)^(r-1) prod H_i, and
constant free block [p_h I_r | integer minors]. If p_h is odd, the r
constants are independent mod 2. If additionally beta-bar has rank two on
their span (automatic when r=n+1, since beta-bar is surjective on
ker T-bar(0)), two G_i have odd Delta(0), hence independent original pairs
at complete surplus >= V-E log2 3-log2 5-D log2 9-log2((D+1)r!(D+1)^(r-1))
-sum log2 H_i. With r=n+1 and the hypotheses of L9944 this is the exact
bridge a quadratic degree cutoff and odd least-order minor imply the supplier. With L9974 it applies to the
first j+1 directions without DEG, given the parity and rank conditions.

**Relaxation R'.** For a full family (r=n+1), the recovered free block is
B_G(Y)=p_h I+Y C(Y) with C integral, so B_G(q)=p_h(I+(q/p_h)C(q)). If
v2(p_h)<=2 the bracket is invertible over Z_(2), and every 2-adic
invariant factor of B_G(q) equals 2^v2(p_h). Write G=B_G Xi with Xi the
integral chart basis, and delta_kl=Delta(Xi_k,Xi_l)(q), which has a unit
entry. Then Lambda^2 B_G(q) delta has entries Delta(G_a,G_b)(q), and
inverting gives min_(a<b) v2(Delta(G_a,G_b)(q)) <= 2 v2(p_h) <= 4 < 24n+7.
So v2(p_h)<=2, not only p_h odd, already suffices.


The full-block relaxation assumes the recovered full free block, not an
arbitrary partial family. The constant coefficient p_h is the coefficient at
the minimum Y-order h of the selected free minor. Neither its oddness nor
the required boundary rank is automatic. The alternating degree-20 example
in finite_results.md has a primitive free constant block but boundary rank one.
The needed uniform cheap-row selection remains open.

## How many field directions the cumulative bound can pay

For a fixed fraction 0<theta<1, take r<=theta n and degree
D=(7/(6(1-theta))+delta)n^2+O(n), delta>0. L9974's capacity proof gives
each selected coefficient height at most 2^(O(n log n/delta)); this uses the
weighted bound for the largest of these radii, not a product bound multiplied
by r. The coarse original price is positive whenever
7/(6(1-theta))+delta < (120-68log2(3))/log2(9).
Thus a positive linear fraction, approaching about 0.697n directions as the
slack decreases, is affordable over Q(Y). The rational-point recovery price
9^((r-1)D) is then cubic, so this observation does not supply a comparable
number of paid point directions or original pairs.
