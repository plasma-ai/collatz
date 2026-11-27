---
name: theory/g2_divergence/L4412_sparse_defect_logmass_countermodel/_proof
title: Sparse halving runs with arbitrarily large logarithmic mass
desc: A fourth-moment lower bound lets each new run dominate all preceding terms while the starting value remains 20.
tags: []
sources: []
created: 2026-10-26T23:40:00Z
updated: 2026-10-26T23:40:00Z
---

# Sparse halving runs with arbitrarily large logarithmic mass

We prove [[theory/g2_divergence/L4412_sparse_defect_logmass_countermodel/_index|the
fixed-seed defect countermodel]]. Write M(P) for the normalized torus
integral of log(1+|P|^2). Put c_j=4j+5 and L_0=2. Concatenate

$$
2^{L_j}c_j,\ 2^{L_j-1}c_j,\ \ldots,\ 2c_j,\ c_j
\qquad(j=0,1,\ldots).
$$

For j>=1 choose L_j>L_(j-1), with L_j>=j, and enlarge it further
as specified below. The first three entries are always 20,10,5.
Distinct odd parts distinguish the runs, and every term within a
run is distinct. Every interior step is exact halving. The jump
from c_j to 2^(L_(j+1))c_(j+1) is strictly above T(c_j), so these
run boundaries are exactly the forcing defects.

## The infinite support conditions

All even entries have depth zero and each c_j, being 1 modulo 4,
has depth one. At an entry 2^i c_j with i>=2 the first possible
future depth-one entry is at offset i>=2. All subsequent depths
are at most one. Thus this entry is pd of depth zero against
the entire infinite future. Such entries occur cofinally.
The run minima c_j tend to infinity, so the sequence tends to
infinity. Since L_j>=j, the density of run boundaries is zero.

Fix ell>=1. Eventually all run lengths exceed ell. A lag-ell
pair within a run has absolute difference at least c_j. If it
crosses one boundary, its earlier value is at most 2^(ell-1)c_j
and its later value is at least 2^(L_(j+1)-ell+1)c_(j+1).
Their difference tends to infinity. It cannot cross two
boundaries once every intervening run has length greater than ell.
This proves fixed-lag separation.

## Mass of one run

For a run of length L+1 define

$$
H_L(s,u)=\sum_{i=0}^L s^i u^{2^{L-i}}.
$$

The sum of two powers of two determines their unordered pair,
including the repeated-power case. Orthogonality therefore gives

$$
\int |H_L|^2=L+1,\qquad
\int |H_L|^4=2(L+1)^2-(L+1).
$$

For any nonnegative Y with mean a, Cauchy-Schwarz applied on
{Y>=a/2} gives probability at least a^2/(4 integral Y^2).
Apply this to Y=|H_L|^2. The probability is at least 1/8, and
hence

$$
M(H_L)\geq\frac18\log\left(1+\frac{L+1}{2}\right).
\tag{1}
$$

Replacing u by u^(c_j) preserves Haar measure, so (1) also
bounds the j-th run polynomial. A time shift does not change
its modulus.

## Choosing the lengths with the correct quantifiers

Let tau_j be the number of entries preceding run j, and let P_j
be their polynomial. Time orthogonality gives integral |P_j|^2=tau_j,
so Jensen gives M(P_j)<=log(1+tau_j). Pointwise,

$$
1+|A+B|^2\leq2(1+|A|^2)(1+|B|^2).
$$

If F_(N_j) is the polynomial through the end of run j, applying
this inequality to its run part F_(N_j)-P_j yields

$$
M(F_{N_j})\geq M(H_{L_j})-\log2-\log(1+\tau_j).
\tag{2}
$$

For each j>=1 choose L_j so that the right side of (1) exceeds

$$
\max\{\Phi(j),\Phi(j+1)\}+j+\log2+\log(1+\tau_j).
$$

This is possible because tau_j is fixed before L_j is chosen
and (1) is unbounded in L_j. Equation (2) proves both excesses
are greater than j. Thus one sequence, starting at 20 independently
of Phi, defeats every finite additive constant at that seed.

The prefix F_(N_j) contains exactly j defective transitions
between its terms. Counting defects t<N_j also includes the
outgoing reset from its last term, so gives j+1. The construction
handles both counts. Its resets violate the usual ternary height
margin; no estimate that retains that additional hypothesis is
refuted by this construction alone.
