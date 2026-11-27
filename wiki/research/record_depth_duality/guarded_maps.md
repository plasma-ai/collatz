---
name: research/record_depth_duality/guarded_maps
desc: |
  Full phase-dependent mechanical maps, exact correction polynomials and CRT concatenation, with ordered least-input queries that retain the original endpoint.
tags: []
sources: []
created: 2026-10-27T16:26:47Z
updated: 2026-10-27T16:26:47Z
---

# research/record_depth_duality/guarded_maps

***

The target is the restricted guarded family of
[[theory/models_computation/L7952_guarded_mechanical_blocks/_index|L7952]].
It has no proved coverage of all literal sub-record paths. Its original endpoint y undergoes two odd inverse
steps, followed by q blocks, each containing one odd inverse. For odd
a>=3, c in {-1,1}, write L=log2(a). The prescribed block lengths are
e_i=floor(iL)-floor((i-1)L). At a block entrance z the map is

    z'=(2^e z-c d)/a,  d in {1,2,...,2^(e-1)} (powers of two).

The original interval, the residue guards, every d, and the order of the
blocks are retained. The statements below are author-recorded proofs.
They do not settle the exponential minimum M(q), the unrestricted
logarithmic depth gap, or FAST. The full target remains in the
[[research/record_depth_duality/_index|record-time split]].

## Exact phase and continued-fraction composition

Use t=2^theta in [1,2) to label a mechanical phase. For a length-q
factor put

    s_j=floor(log2(t*a^j)),  e_j=s_j-s_(j-1),
    t'=t*a^q/2^s_q.

Then 1<=t'<2. Concatenation advances this phase; it does not restart at
t=1. All phase boundaries are the exact rational numbers
2^ceil(jL)/a^j, 1<=j<=q, together with 1 and 2. These q distinct
interior boundaries give q+1 possible length-q driver words on
left-closed, right-open cells. Within each cell all e_j are constant,
and every subsequent phase is an exact
rational multiple of the entering t.

For any split q+r, the full operator is the length-q operator at t
followed by the length-r operator at t'. At continued-fraction
denominators q_n=b_n*q_(n-1)+q_(n-2), apply this rule b_n times at
length q_(n-1), advancing t each time, then once at q_(n-2). Each
phase cell at the parent level maps into one cell of each child level:
a child boundary pulls back to one of the parent's listed boundaries.
This gives a finite directed acyclic representation of every full map;
it does not identify the maps' different arithmetic branches.

For a=3 the denominator levels 1,2,5,12,41,53 have respectively
2,3,6,13,42,54 phase cells, 120 cells in total. A full length-53 map
has 2^31 or 2^32 corrections according to the phase. Its factored
description needs neither of those lists to be expanded.

The phase-zero five-block prefix is ABABA, with total inverse length
7 and slope 128/243. The near-identity convergent uses length 8 and
slope 256/243, valid at phases t>=256/243. In particular, the latter
cannot replace the original prefix. The first twelve blocks are
ABABABBABABB; restarting after ABABA would instead begin the tail
with A. A phase-free continued-fraction recursion is false.

## Full correction sets and native classes

For a driver word u with q blocks and total length s, set
P_u=2^s, Q_u=a^q. Its correction set is

    C_u={sum_(i=1)^q d_i*a^(i-1)*2^(s-s_i): d_i in D_(e_i)}.

Each r in C_u gives the affine branch

    F_u(x)=(P_u*x-c*r)/Q_u,
    x = c*r*P_u^(-1) modulo Q_u.

Each class has exactly its native branch; its positive realizations
are positive. Integrality determines the odd position within every
block, so different position choices give different endpoint classes.
Consequently |C_u|=product e_i, with no duplicate corrections modulo
Q_u after multiplication by P_u^(-1).

For u followed by v,

    P_(uv)=P_v*P_u,  Q_(uv)=Q_v*Q_u,
    C_(uv)=P_v*C_u + Q_u*C_v.

The Cartesian sum is disjoint as a collection of native branches.
The generating polynomial obeys the exact identity

    Pcal_(uv)(X)=Pcal_u(X^P_v)*Pcal_v(X^Q_u).

For a=3 each e is 1 or 2. If
W_i=3^(i-1)*2^(s-s_i), the complete correction polynomial is

    X^(sum W_i) * product_(i:e_i=2)(1+X^W_i).

This is a compact representation of all corrections, not permission
to replace them by their mean or one affine map. Replacing each exponent r by c*r*P_u^(-1) modulo Q_u locates
the native classes for the chosen sign. Their least positive exponent is still an arithmetic input.

To include the original two odd inverse steps, replace the descriptor by

    P=4*P_u,  Q=a^2*Q_u,
    r_total=P_u*(a+2)+a^2*r.

For a=3,c=1 this also says z_0=(4y-5)/9 and z_0=3 modulo 4.
Dropping this original coset changes the least-input problem: the bare
five-block map has least input 20, but its original endpoint minimum
is 593, with block entrance 263.

## Exact CRT concatenation and order queries

Let a left branch have least positive input rho and output eta. All
its positive inputs and corresponding outputs are

    rho+Q_u*h,  eta+P_u*h,  h>=0.

If sigma is a right native input class modulo Q_v, the least lift
that joins them is

    h_0=P_u^(-1)*(sigma-eta) modulo Q_v,  0<=h_0<Q_v,
    rho_new=rho+Q_u*h_0.

This is the exact least-residue recurrence. It retains both the old
input and its actual image. A zero lift occurs exactly when the old
image already passes the right guard. The original minimum 593
survives the five- through nine-block prefixes, so a positive charge
at every concatenation is false. The observed plateau is permitted,
not discarded.

The elementary blocks are strictly increasing on their native input
sets. For c=1 they are guarded floor maps, and for c=-1 guarded
ceiling maps. More directly, two inputs producing the same output
would satisfy 2^e*(x'-x)=c*(d'-d), impossible for distinct integers
because |d'-d|<2^e. Composition preserves strict order and

    F_u(x+Q_u)=F_u(x)+P_u.

Thus sorted native inputs rho_j have sorted images eta_j, whose span
is less than P_u. One obtains exact domain-ceiling and image-ceiling
queries by a period division and a binary search in these two lists.

To find the least input of F_v composed with F_u, start at the least
left input. Raise its image to the next right-domain value, then raise
that value to the next left-image value, and repeat. At each jump,
strict order proves that the skipped interval contains no solution.
The first intersection is the exact least input. Coprimality of P_u
and Q_v guarantees an eventual intersection of each pair of residue
progressions. The same procedure works above any prescribed lower
input bound.

This query reproduces the original 30-block plus-three minimum
27702048275 from a split after twelve blocks. The two component maps
have 128 and 1024 branches, whereas their full concatenation has
131072. The reduction is an exact computation method; there is no
proved uniform bound on the number or sizes of its order jumps.

An exact supermultiplicative scalar minimum is false even for the
phase-zero driver. A has least input 2, its following BABA has least
input 13, and ABABA has least input 20<2*13. The native trace is
20,13,17,11,14,9. This does not refute an exponential bound with
constants and a threshold, or every possible weakened recurrence.


## What the construction supplies and what is missing

[[theory/models_computation/L7955_mechanical_window_depth/_index|L7955]]
proves a restricted power bound from window codes. At multiplier three,
$q=O(y^{1-1/\log_2 3}\log(y+1))$. The bounded height strip then
implies a positive constant lower bound on every plus-path value divided
by $y$, for sufficiently large $y$. This consequence is restricted to
this family. The additive corrections still matter in native guards.

[[theory/models_computation/L7956_native_gap_duality/_index|L7956]]
provides an exact two-input map and a conditional route from uniform
logarithmic gap survival to the missing logarithmic duration. The
[[research/record_depth_duality/gap_survival|gap-survival analysis]]
retains all phases and identifies the next global estimate. Neither
this conditional bridge nor ordered intersections supply unrestricted
wide-path coverage or the independent forward FAST input.

## Verification and finite scope

These are author-recorded constructions. The
[[research/record_depth_duality/evidence/_index|executable evidence]]
checks every small native branch for both signs at three and the plus
sign at five, phase advancement, the correction polynomial, CRT lifts,
and ordered intersections. The larger continued-fraction levels are
represented symbolically; no enumeration of billions of branches is
used. Reproducing a retained minimum is an exact finite query, not a
proof of an asymptotic jump bound.
