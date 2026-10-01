---
name: research/spine_potential/g1_tower_kill_l527/routes/strip_zero_entropy_closure/evidence/h1_derivation
title: Candidate proof of the H1 obligation for the W_F skeleton
desc: Tier-0 candidate proof that the W_F skeleton word satisfies H1 in the eventually-always TENDING form -- greedy recovery clearances Q_j grow linearly (positive slope exactly because lambda < 5/3), late recovery anchors are the pd anchors, and the minimum pd depth ceil(Q_j/5) tends to infinity -- plus the exact stage-end excess bound E(N_j) >= j-3. Discharges only the H1 and excess obligations, not DIV*, factor complexity, or integer realizability.
tags: []
sources: []
created: 2026-07-31T15:26:17Z
updated: 2026-07-31T15:26:17Z
---

# Candidate proof of the H1 obligation for the W_F skeleton

***

Tier-0 lead argument, adversarially checked here; it discharges only obligation (i), not DIV*, factor complexity, or integer realizability.

Put `lambda=log_2 3`, `delta=lambda-1`, `beta=3-lambda`. Thus `0<delta<1`, `1<beta<2`, and `lambda<5/3` because `3^3=27<32=2^5`. At stage parameter `j`, choose `g_j` nearest to `(j-4)/beta`, as in the finite reconstruction. A gap has the form `00 + g_j cells + 00`; every cell has length 3 and exactly one 1. Its length and margin loss are

    L_j = 4+3g_j,
    G_j = L_j-lambda g_j = 4+beta g_j.

Nearest-integer choice gives `|G_j-j|<=beta/2<1`, hence `j-1<G_j<j+1`.

Let `m` be the margin at the previous recovery endpoint. Greedy least-length recovery means `0<=m<delta`; after the gap, the next recovery depth `d'` is the least integer with `m-G_j+d' delta>=0`. Consequently

    (G_j-m)/delta <= d' < (G_j-m)/delta+1.

In particular `d'` grows linearly in `j`. Define the next-recovery clearance measured from the preceding recovery exit by

    Q_j := 3d' - 2L_j.

Using `m<delta`, `G_j>j-1`, and `L_j=4+3(G_j-4)/beta < 4+3(j-3)/beta`,

    Q_j > 3(j-1-delta)/delta - 8 - 6(j-3)/beta.

The coefficient of `j` is `3/delta-6/beta`, positive iff `lambda<5/3`. Hence `Q_j -> infinity`; in particular eventually `Q_j>3`.

There are only two kinds of anchors. Recovery anchors have depth `d'`. Every cell 1 is isolated by zeros, hence is an internal depth-1 anchor. If `t` is any such internal anchor and `R'` the next recovery anchor, then `R'-t<=L_j`, so

    S(R')-S(t) = 3d'-2(R'-t)-3 >= Q_j-3 > 0.

Thus every late cell anchor is strictly beaten by the next recovery anchor and is not pd. Zero positions are lower still.

It remains to compare successive recovery anchors. If the current recovery has depth `d`, then

    S(current)-S(next) = 5d-Q_j.

At a stage transition the next parameter differs by at most one. The same greedy bounds give `d>(j-2-delta)/delta`, while `Q_j<3(j+1)/delta+3`; therefore `5d-Q_j>0` for all sufficiently large `j`. Recovery-anchor scores are eventually strictly decreasing. Together with the preceding paragraph, every late recovery anchor is a weak suffix maximum, hence pd, and the next recovery is the maximum-scoring later anchor.

For a point inside the current recovery run, scores fall by exactly 5 per step. Its minimum pd depth is therefore `ceil(Q_j/5)`, exactly the L577(E) formula with the next pd recovery as witness. Since `Q_j->infinity`, every sufficiently late pd time has depth tending to infinity. This is H1 in the eventually-always TENDING form.

The proof is independent of the choices `100` versus `010`: only length 3, one 1, and isolation by the two-zero spacers are used. It also gives the exact conceptual source of the observed `~0.18j` minimum-pd-depth slope: `(3/delta-6/beta)/5>0`.

The stage-end excess obligation is also exact. If `m'` is the margin after the recovery, then `m'>=0`, while the gap bottom has margin `m-G_j`. The recovery window therefore has excess

    m'-(m-G_j) = G_j-m+m' > (j-1)-delta > j-2.

Consequently `E(N_j)>=j-3` holds at every sufficiently defined stage end (indeed with one full bit to spare), independently of the cell controls. Thus obligation (iv) is discharged for the abstract skeleton, not merely observed at `J=20`.
