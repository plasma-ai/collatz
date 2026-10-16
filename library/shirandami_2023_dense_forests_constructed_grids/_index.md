---
name: shirandami_2023_dense_forests_constructed_grids
title: "Shirandami (2023): Dense forests constructed from grids"
desc: |
  Characterizes when finite unions of translated lattices are dense forests,
  and shows that, for almost all rotations, unions of enough rotated lattices
  have visibility bounds arbitrarily close to the optimal one, through a
  filling-time bound for linear flows on the torus. At one remove a possible
  technique beside the corpus's rotation sources; not consumed.
tags: []
sources: []
license: CC-BY-4.0
created: 2026-09-04T09:21:15Z
updated: 2026-10-16T00:44:01Z
---

# Shirandami (2023): Dense forests constructed from grids

[[_index|..]]

[[shirandami_2023_dense_forests_constructed_grids/shirandami_2023_dense_forests_constructed_grids.pdf|shirandami_2023_dense_forests_constructed_grids.pdf]]: ...

***

Victor Shirandami, Dense Forests Constructed from Grids. arXiv:2303.14719
(2023); Math. Z. 305 (2023), no. 1, Paper No. 15,
doi:10.1007/s00209-023-03331-5. The arXiv record
(https://arxiv.org/abs/2303.14719, read 2026-10-02) names the Creative Commons
Attribution 4.0 license. The folder-name PDF is arXiv v2 of 12 July 2023; the
statements and pages below are v2's, and the journal version was not compared.

A dense forest in R^n is a set every long enough line segment comes
epsilon-close to, with visibility function V(epsilon) recording the required
length. Theorem 1.1 (pp. 3-4) takes k >= 2 matrices M_1, ..., M_k in GL_n(R) and
proves two conditions equivalent. The first is that no nonzero vectors v_1, ...,
v_k, each with rationally dependent components, satisfy M_1 v_1 = ... = M_k v_k;
equivalently, every direction u makes at least one velocity M_i^{-1} u
rationally independent. The print omits "nonzero", which its proof (p. 8)
assumes. The second is that the union of the grids M_i' Z^n + g_i is a dense
forest for all translations g_i and all (M_1', ..., M_k') with the same image as
(M_1, ..., M_k) in (R^* \ GL_n(R) / GL_n(Q))^k. This answers a question of
Adiceam, Solomon and Weiss (2022). Theorem 1.2 (p. 4) complements it: with
d = n - 1, k > d^2, fixed M_1, ..., M_k in GL_{d+1}(R) and delta > 0, for
Haar-almost all rotations (R_1, ..., R_k) in SO(d+1)^k and all translations g_i,
the union of the grids R_i M_i Z^{d+1} + g_i is a dense forest with
V(epsilon) << epsilon^{-d-sigma_d(k)-delta}, with implied constant depending on
d and delta, where sigma_d(k) = d^2(d+1)/(k - d^2). As k grows, sigma_d(k) tends
to 0, so the bound approaches the optimal order epsilon^{-(n-1)}; one of
the paper's main novelties is measuring genericity against several measures
coming from the Iwasawa decomposition.

Source: <https://arxiv.org/abs/2303.14719v2>.

**Results.**

- Theorem 1.1: For k >= 2 and M_1, ..., M_k in GL_n(R), there are no nonzero
  v_1, ..., v_k with rationally dependent components and
  M_1 v_1 = ... = M_k v_k exactly when every union of the grids
  M_i' Z^n + g_i is a dense forest, over all translations g_i and all
  (M_1', ..., M_k') with the image of (M_1, ..., M_k) in
  (R^* \ GL_n(R) / GL_n(Q))^k; answers a question of Adiceam-Solomon-Weiss.
- Theorem 1.2: For d = n - 1, k > d^2, M_1, ..., M_k in GL_{d+1}(R) and
  delta > 0, for Haar-almost all rotations (R_1, ..., R_k) in SO(d+1)^k and
  all translations g_i, the union of the grids R_i M_i Z^{d+1} + g_i is a
  dense forest with V(epsilon) << epsilon^{-d-sigma_d(k)-delta}, the implied
  constant depending on d and delta, where sigma_d(k) = d^2(d+1)/(k - d^2).
- Optimality remark: Any finite union of grids admitting a visibility function V
  must satisfy V(epsilon) >> epsilon^{-(n-1)}, so Theorem 1.2 comes arbitrarily
  close to optimal as k grows, since sigma_d(k) tends to 0.

## Bears on

**Bears on.** At one remove: a possible technique, not a consumed result. The
corpus meets rotations of the circle on its rotation coordinate:
[[../wiki/research/spine_potential/g1_tower_kill_l527/doors/kesten_timetable_discrepancy/_index|the walled Kesten timetable door under L527]]
priced the bounded-remainder results of
[[kesten_1966_bounded_remainder/_index|Kesten]] against the deep-horn timetable,
[[grepstad_lev_2014_bounded_discrepancy_rotation/_index|Grepstad and Lev]] carry
the bounded-remainder question to rotations of the $d$-torus, and the
three-distance theorems of
[[alessandri_berthe_1998_three_distance_theorems/_index|Alessandri and Berthé]]
describe how one rotation's orbit fills the circle. This paper's Proposition 1.4
(p. 6) is a filling-time statement for linear flows on the torus in every
dimension: for a unit vector $\mathbf u$ in $\mathbb R^{d+1}$ and an integer
$S>(d+1)^{d/2}$, if $\{t\mathbf u\bmod1:|t|\le\sqrt{d+1}\,S\}$ is not
$\delta$-dense in the sup norm, then some nonzero integer vector $\mathbf q$
with $\|\mathbf q\|_\infty<S^{1-1/d}/\delta$ lies at projective distance less
than $(d+1)/(\|\mathbf q\|_\infty S^{1/d})$ from $\mathbf u$; Lemma 3.1 (p. 10)
reduces the flow to the orbit of the rotation by the ratios $u_i/u_{d+1}$. A
question about how soon several rotation coordinates jointly fill a torus could
use it. The paper says nothing about discrepancy, bounded remainder sets or
Collatz orbits, and no corpus page uses dense forests.
