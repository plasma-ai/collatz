---
name: research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/endpoint_curvature/mixed_roots/signed_transport/joint_schur/residue_factors
title: "Source residue Schur factors and their complete cost"
desc: "Cyclic principal-minor sandwiches and an exact complementary charge explain why bounded selected factors alone do not bound the original mass."
tags: []
sources: []
created: 2026-10-29T00:21:11Z
updated: 2026-10-29T00:21:11Z
---

# Source residue Schur factors and their complete cost

***

Fix one positive ordinary source n, x_t=T_3^t(n), with
F_N(s,u)=sum_(t<N)s^t u^(x_t), D_N=sum_(t<N)s^t and
W_N=integral log(1+|F_N|^2+|D_N|^2), using normalized Haar measure.
Let C=C_m(u) have C e_j=e_(j+1) for j<m-1 and C e_(m-1)=u e_0.
For this cyclic cover, the channel formula is

    [F_N(s,C)]_(i,j)=sum_(t : j+x_t=i mod m)
                       s^t u^(floor((j+x_t)/m)).

For B=I+F*F+|D_N|^2 I every diagonal entry is

    beta_m=1+sum_(c mod m)|G_c|^2+|D_N|^2,
    G_c=sum_(t:x_t=c mod m) s^t u^(floor(x_t/m)).

Thus Hadamard gives W_N<=(integral log beta_m). If m exceeds all state
sizes in an injective window, beta_m=1+N+|D_N|^2, which already costs at
least log(N+1). At fixed source N can grow; this fine-channel bound supplies
no source-dependent constant.


## A single original-source coordinate

Keep B complete, select the coordinate j=n mod m, and eliminate its complement. Its exact Schur
factor is

    S_j = 1/[B^(-1)]_(j,j),
    det B = det B_(j^c,j^c) * S_j.                     (P1)

Because B commutes with C, so does B^(-1). Conjugation by C cyclically
permutes coordinate diagonals, with phases of modulus 1. Consequently

    [B^(-1)]_(j,j)=(1/m)tr B^(-1)
                  =(1/m)sum_(t^m=u) 1/b_N(s,t),        (P2)

independently of j. The source-selected factor is therefore the harmonic
mean of the complete scalar densities over the cover. Choosing j from the
actual source does not locate that source arithmetically: every coordinate
has the same value. All off-diagonal covariance has been kept in (P1), but
it resides in the complementary determinant as well as in S_j.

The geometric/harmonic mean inequality is

    log S_j <= (1/m)log det B,

in the WRONG direction for an upper bound on W. It is false that a bounded
S_j alone controls the complete determinant, even in this commuting algebra.
For C_4(1), P=(I+C^2)/2, F=k(I+C^2), and B=I+F*F, let R=1+4k^2. Then

    eigenvalues(B)=(R,R,1,1),
    S_j=2R/(R+1)<2, det B=R^2,
    det B_(j^c,j^c)=R(R+1)/2.

This is a generic positive-symbol counterexample, NOT a native divergent
orbit. It refutes the attempted implication from a paid selected Schur
factor plus positivity to a paid complete determinant. It does not refute
an arithmetic estimate using the full native source histories.

## Several actual source residues

Let C=C_m(u), B=I+F_N(s,C)^*F_N(s,C)+|D_N(s)|^2 I, and let A be any
nonempty coordinate set, of size k. It may be selected from several
actual states of the SAME original orbit, not only from n mod m. Write

    S_A = [(B^(-1))_(A,A)]^(-1).

This is the complete Schur complement after eliminating A^c. It keeps
all cross entries and the full inverse weight. Since B commutes with C,
all cyclic translates of a principal minor have the same determinant,
including the wrap phases. Then

    (log det S_A)/k <= (log det B)/m <= (log det B_(A,A))/k.  (P3)

Here is a proof without treating a matrix inequality as an extra premise.
For a positive matrix M, expand each principal log determinant as the sum
of the logarithms of its successive scalar Schur pivots, using the ambient
coordinate order. A pivot conditioned on fewer preceding coordinates is
at least the pivot conditioned on ALL preceding coordinates: its quadratic
minimization runs over a smaller set. Sum this inequality over all m
cyclic translates of A. Each ambient coordinate occurs k times, hence

    m log det M_(A,A) >= k log det M.

Apply it first to M=B and then to M=B^(-1). Cyclic translation invariance
holds for both matrices. The latter application gives the left side of
(P3). The argument also applies to the scalar-compatible finite time Schur
matrix E_(m,N,p), which is positive and commutes with C. Thus carrying out
time elimination first does not reverse this sandwich.

**Consequence.** Keeping several actual source residues is a real
strengthening of the one-coordinate test, but their normalized Schur
determinant is still a LOWER bound on the full normalized determinant.
Their principal minor supplies the upper bound, and its cost is not paid
by bounding S_A. This is not a claim that every use of those residues fails.

There is a useful exact price for a possible growing-rank repair. If
beta_m is the common diagonal entry of B, B>=I gives

    0 <= log det B - log det S_A
       = log det B_(A^c,A^c) <= (m-k) log beta_m.

Integrating and using integral beta_m=2N+1 yields

    0 <= W_N - (1/m) integral log det S_A
       <= (1-k/m) log(2N+1).                          (P4)

All integrals here include s and u. Thus, IF one could bound the retained
normalized factor while retaining a fraction 1-O(1/log N) of the
coordinates, this crude complementary charge would be bounded. This is a
sufficient bookkeeping criterion, not a necessary rank theorem about native
orbits. It leaves an almost complete weighted determinant to control and
does not disallow arbitrary growing order. No estimate for that retained
factor follows from H2 here.

**Finite checks.** The exact test takes up to three distinct residues from
the actual original window, starting with the source. It keeps this same
set in the original, shifted and reinserted windows. All 36 complete
factorizations and both sides of (P3) pass, as do all cyclic translations.
The following ORIGINAL-window prices at s=u=i, m=4 retain the complement:

| source / N | A | det B | det S_A | det B_(A^c,A^c) |
|---|---|---:|---:|---:|
| 27 / 4 | {1,2,3} | 751 | 751/7 | 7 |
| 27 / 6 | {1,2,3} | 27823 | 27823/15 | 15 |
| 61570880603 / 42 | {1,2,3} | 34289 | 2017 | 17 |
| 106603 / 24 | {1,2,3} | 3217 | 3217/13 | 13 |
| 924287004271 / 44 | {1,2,3} | 41633 | 41633/25 | 25 |

These are finite point prices, not Haar bounds. The nonvanishing
source-27 complementary-row check at v=(3+4i)/5 remains essential; a root
of unity used in this extra test cannot authorize dropping that row. The
same suite includes the complete source-1 cycle, source 4, source 19,
37,10075, the positive 3x-1 cycle and native 5x+1. The opposite 37/10075
norm changes and both source-19 mixed evaluations remain as previously
checked; no new monotonicity assumption is inserted.

## The integrated complete-cost obstruction

[[theory/g2_divergence/L10304_proper_schur_factors_miss_full_mass/_index|L10304]]
proves that all proper coordinate factors can stay bounded after Haar
integration and after every finite time elimination while the complete
mean log determinant tends to infinity. Its fixed-head family has positive
rational packet coefficients and is explicitly not a native orbit. It
refutes only the generic implication, not the original-source estimate.

Keeping nearly all coordinates leaves the retained factor in (P4) to pay.
Selecting the large spectral modes detects the cost in L10304 but does
not bound it. The missing input is a native source-dependent estimate for
those retained modes or the complete complementary determinant. None is
proved. The [radial analysis](boundary_flux.md) provides a different exact
representation of the same unpaid cost, not an automatic refund.

The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/endpoint_curvature/mixed_roots/signed_transport/evidence/_index|shared evidence]] includes the
complete original, shifted and reinserted windows and all mandatory controls.
