---
name: research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/short_spanning
desc: Cofinal formal rank, weighted integer kernels and exact burst compression isolate the remaining arithmetic supplier for arbitrary H1 tapes.
tags: []
sources: []
created: 2026-10-27T02:00:00Z
updated: 2026-10-27T09:12:31Z
---

# research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/short_spanning

***

The [[research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/positive_cosets|paid positive-coset construction]] and
[[research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/integral_images|complete integral-image construction]] develop
the quantitative gap below. They include exact counterexamples to the
shortest-bank-dual and universal odd-unit shortcuts, and a complete two-block
index/lift calculation. Cofinal alignment and arbitrary-H1 selection remain
open; no first-minimum or full-rank statement is used as a short companion.


The target is [[theory/spine_potential/L527_g1_tower_kill/_index|L527's
exclusion of divergent positive integer orbits with tending pd depths]].
The full-space rank link is proved. The arithmetic size and actual-tape
selection link remains open. One explicit family with infinitely many shallow
anchors has a complete positive-bank exclusion.

## Current argument

For the complete reset tape use one original integer M and the exact clocks

    S_(j+1)=S_j+d_j,
    T_(j+1)=T_j+g_j+d_(j+1),
    E_(j+1)=3^d_j E_j+(2^g_j-1)2^T_j,

starting from zero. Its bank at reset s is
(3^S_s M+E_s)/2^T_s. The original parameter series is

    Phi(X)=sum_j(2^g_j-1)2^G_j X^e_j,
    G_j=sum_(i<j)g_i,  e_j=S_(j+1)-d_0,
    Phi_2(2/3)=-3^d_0 rho.

[[theory/g1_tower/L3444_parameter_polynomial_suppliers/_index|L3444 proves
this identity and the first-vector coefficient bound]]. The present chain is:

1. Use the complete H1 anchor list, retaining shallow intermediate anchors.
   [[theory/g1_tower/L1453_pd_exit_mass_uniformity/_index|L1453 gives exit-time
   mass, without an all-times density or constant-regime window assertion]].
2. [[theory/g1_tower/L3446_cofinal_pade_evaluation_rank/_index|L3446 gives
   cofinal full-space evaluation rank two]] for V(D,floor(tD)+1), 1<t<2.
   The support gaps make every H1 parameter series formally nonrational.
3. [[theory/g1_tower/L3447_weighted_parameter_norm/_index|L3447 gives the exact
   sup-norm and paid-prefix criterion]]. An actual rank-two family of norm
   H_s and common precision e_s excludes the original bank if
   e_s-D log2(3)-log2 H_s-log2(3C_s) tends to infinity, where
   C_s=1+3^d_s(3^S_s+E_s)/2^T_s.
4. **Open:** supply such families at the same indices as the rank condition,
   or supply nonvanishing by another exact argument. An independently cofinal
   rank sequence and size sequence need not meet cofinally.
5. A structured alternative is complete:
   [[theory/g1_tower/L3448_shallow_burst_bank_exclusion/_index|L3448 compresses
   a genuine shallow-burst tape and constructs positive original-bank forms]].
   Every finite prefix is paid. Positional H1 does not force that block pattern.
6. **Open:** transfer arithmetic size or paid compression to every actual H1
   tape. This is the remaining whole-target supplier, not a proved strictly
   weaker keystone.

The [[research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/coefficient_suppliers|first-row and parameter-supplier argument]]
retains the Gaussian root alternative. Neither a determinant nor a product of
minima is a substitute for the required short escaping family.

## Exact finite dual comparison

For the alternating calibration write

    F(X)=sum_(k>=0)6^k[9X^(k^2+2k)+8X^(k^2+3k+1)],
    h=256/6561,  F_2(h)=-2187rho.

The bounded-digit control C starts with u_0=-2187 and uses
c_j=u_j mod 256, u_(j+1)=6561(u_j-c_j)/256. It is formally nonrational,
has nonnegative bounded coefficients, and has C_2(h)=-2187. These properties
do not distinguish it from a successful size/rank input.

For an integer row basis B of the coefficient kernel, put G=BB^t. Its dual
basis in its own span is G^(-1)B. An exact denominator clearing and LLL
reduction, followed by rational Gram-Schmidt elimination, gives a lower
bound on the dual first minimum from the least Gram-Schmidt length, and an
upper bound from the shortest returned row. The lower bound follows by taking
the last nonzero integer coefficient in a lattice vector's orthogonal expansion.

| D | series | log2 dual first minimum, lower / upper | log2 dual geometric mean |
|---|---|---|---|
| 48 | F | -33.704 / -33.562 | -33.444 |
| 48 | C | -85.865 / -85.865 | -39.503 |
| 96 | F | -43.056 / -42.448 | -42.677 |
| 96 | C | -165.801 / -165.801 | -42.762 |

The displayed logarithms describe exact rational squared-norm certificates;
they are not exact decimal endpoints. For C, if z is the coefficient vector
of 6561^D(P(h)+2187Q(h)), the shortest dual vector is exactly
Pi_W(z)/2^(8L), up to sign, in both cases. Its norm is about ten bits smaller
than the unprojected functional's norm. A geometric pattern of ambient
evaluation coefficients need not survive orthogonal projection unchanged.

At D=96 the primal log determinants are 896.216 for F and 898.002 for C.
Their near equality does not control the distribution of minima. The finite
dual separation is promising, but a lower bound for the actual dual at every
needed order remains open. No external transference theorem is used.

## Why simple kernel induction does not close size

The kernel of q_0 on the integer pair lattice is exactly
X Lambda(D-1,L-1): p_0=c_0 q_0, so both polynomials divide by X. A row
with q_0 nonzero plus the shifted predecessor spans over Q whenever q_0 is
nonzero on the space. Primitive q_0 is not needed for this spanning statement.

The span assertion gives no short-coset bound. For F, repeated shifting keeps
L-D=77 and leads to:

| (D,L) | full basis maximum bits | predecessor maximum bits | one q_0-nonzero row |
|---|---|---|---|
| (96,173) | 43 | 44 | 42 |
| (87,164) | 57 | 61 | 56 |
| (77,154) | 224 | 421 | 222 |

The last predecessor is rank one, with a forced primitive 421-bit vector.
Carrying that vector unchanged back to (96,173) loses the available margin,
although the full lattice there has a 43-bit basis. The missing operation is
simultaneous reduction of the shifted cosets with the new direction. C also
has a 36-bit q_0-nonzero row at D=96 but a 165-bit maximum basis row.

Large returned basis rows are upper bounds for a last minimum, not lower-bound
obstructions. Only the rational control has the lower bound supplied by the
integer evaluation functional. The mixed-toll model's poor returned basis
therefore obstructs that certificate, not every possible family.

Plain rational RREF followed by denominator clearing produces only a spanning
sublattice. At D=24,48,96 on F its maximum bits are 92,190,385, versus
26,34,43 for the primitive integer kernel. At D=96 the log determinants are
8062.024 and 896.216. A bounded-column HNF restriction preserves the whole
integer kernel: start with Z^(D+1), impose eight equations, retain the zero
rows of the unimodular HNF transform, and repeat, using LLL between steps.
Reconstruct P before the final reduction. The Gram determinants agree with
the one-shot kernel at these degrees. This is an exact computational method,
not an asymptotic height theorem.

## Paid model windows and weighted transfer

The finite model has d_j=3+floor(j/4). Put g_j equal to the nearest integer
to d_j/2 on odd doubling blocks and to d_j/4 on even blocks, with a minimum
of one; ties use the nearest even integer. The block number is
floor(log2(j+2)). This model has all depths growing. It is distinct from a
literal tape with infinitely many shallow anchors.

Every prefix offset E_s and every coefficient is computed exactly. The
reported precision e is the minimum of i+v2(error coefficient at i) over
the returned basis. It is a certified common evaluation lower bound, not a
claim that cancellation between terms cannot raise the actual error valuation.
Once i reaches the current minimum, later integral coefficients cannot lower
it. The evidence requires this stopping threshold to lie in the generated range.

| s | D | L | maximum basis bits | e | paid sup-norm margin |
|---|---|---|---|---|---|
| 14 | 64 | 122 | 28 | 150 | +2.928 |
| 30 | 128 | 231 | 96 | 331 | -30.724 |
| 30 | 160 | 289 | 122 | 415 | -23.443 |
| 30 | 192 | 346 | 145 | 495 | -17.162 |
| 30 | 224 | 404 | 170 | 579 | -8.881 |
| 30 | 239 | 455 | 206 | 665 | +17.345 |

Every listed family has evaluation rank two. The first regime transition is
at degree 132 for s=14 and 456 for s=30. The complete future tape still
supplies the coefficients beyond L. Positive margins are finite exclusion
bounds, not a cofinal theorem.

For w_i=floor(sigma i), L3447's normalization constructs an actual integer
sublattice with precision at least L+w_L. Its entry bound retains K+A, and
a normalized coefficient bound H_tilde maps to 2^w_D H_tilde. Finite tests give:

| s,D,L | sigma | K | A, bit bound | normalized basis bits | mapped bits | proved floor / coefficient precision |
|---|---|---|---|---|---|---|
| 14,64,122 | 1/4 | 0 | 4 | 17 | 32 | 152 / 153 |
| 30,48,87 | 1/2 | 0 | 7 | 21 | 45 | 130 / 132 |
| 30,96,173 | 1/2 | 2 | 7 | 40 | 88 | 259 / 261 |
| 30,239,455 | 1/2 | 4 | 7 | 111 | 230 | 682 / 685 |

At the last window, even the proved floor leaves about 10.345 bits after
the full prefix cost. The coefficient precision leaves 13.345 bits. This
supplies a concrete normalized matrix for further arithmetic analysis, but
does not prove a subexponential last minimum.

## Two precise generic failures

A finite rational-coefficient alteration cannot turn an irrational value at a
rational point into a rational value: if Phi'=Phi+R with R in Q[X], then
Phi'_2(x) is rational exactly when Phi_2(x) is. An infinite-tail splice is
possible. After N coefficients of F, choose a negative integer p_N congruent
to S_N=sum_(j<N)c_j h^j modulo 2^(8N). Then
u_N=h^(-N)(p_N-S_N) is a negative integer. Continuing the bounded-digit carry
recursion yields a rational-value series with that finite prefix. Its actual
height |p_N| must be paid, and it loses the quadratic support. It does not
refute a support-sensitive arithmetic estimate for F.

The inequality L<=2D does not by itself forbid a rank-two norm criterion at
x=2/5: it bounds formal order, not the entire valuation. For an abstract
control put Y=2X, Phi=1+sum_(j>=0)Y^(4^j), D=4^j, d=D/4, L=7D/4, and
A=1+sum_(i<j)Y^(4^i). The two pairs
(A+Y^D,1) and (Y^(D-d)A,Y^(D-d)) have degrees at most D, coefficient norm
at most 2^D, cross determinant Y^L and error valuations at least 2L at
x=2/5. Their sufficient margin is (5/2-log2(5))D, which tends to infinity.
This proves irrationality for that abstract series value, not for a reset
tape. The actual 3x+1, 3x-1 and 5x+1 cyclic controls retain their roots and
remain the mandatory sign and integrality tests. Delta(s)=9(s-7)/4096 is
unchanged.

## A completed shallow-burst repair and the next input

L3448 uses deep depths 15i+3, with 7i depth-two runs between consecutive deep
anchors and gap one everywhere. Multiplication by 1-2X^2 cancels the shallow
interiors. The two surviving quadratic ladders have common parameter
2^36/3^29. An explicit pair has positive evaluations, clearing denominator
3^(261n^2-73n+11), and exact error valuation 414n^2-91n-1. The exact
inequality 2^46>3^29 gives cofinal gain. No full-spanning estimate or
rank-two evaluation is needed because positivity excludes the bank root.

The unresolved arithmetic choice is now concrete: bound the actual normalized
kernel's last minimum or find a short sign-certified family after a paid
compression. Arbitrary H1 supplies neither repeated shallow blocks nor
quadratic surviving exponents. The explicit family closes a calibration with
genuine shallow bursts; the whole arbitrary-H1 selector remains open.

All finite kernel, dual, recursion and window comparisons are rerun by
[[theory/g1_tower/L3447_weighted_parameter_norm/evidence/_index|the exact weighted-kernel evidence]].
[[theory/g1_tower/L3446_cofinal_pade_evaluation_rank/evidence/_index|The rank evidence]]
checks the rank interface and abstract multiplier-five control, and
[[theory/g1_tower/L3448_shallow_burst_bank_exclusion/evidence/_index|the burst evidence]]
reconstructs the actual shallow word and every part of the explicit pair.
These are author checks, not independent review.
