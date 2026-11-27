---
name: tao_2019_almost_all_orbits/black_triangle_geometry
title: "Black triangles and stopped white-point discounts"
desc: "The black-set decomposition and many-triangle white-point discount in Section 7, with the marked holding-walk conventions used by the power-rate argument."
tags: []
sources: []
created: 2026-10-24T10:51:30Z
updated: 2026-10-24T10:51:30Z
---

# Black triangles and stopped white-point discounts

***

## Source and scope

These are Lemma 7.4, *Structure of black set*, and Lemma 7.9, *Many triangles
usually implies many white points*, in Section 7 of
[[tao_2019_almost_all_orbits/_index|the recorded Tao edition]]. **Read status:
claims checked.** Their statements and displays (7.11) and (7.57) were checked
on printed pages 36 and 50, respectively, also PDF pages 36 and 50. The
proofs were read in that edition's TeX source; no independent verification
of the whole source is asserted. The consuming arguments keep the geometric
lemmas as explicit inputs; the stopped-discount mechanism is also derived in
[[../wiki/theory/models_computation/tao_power_rate/L1153_sparse_crossing_mixing_bridge/_proof|the probability bridge]].

## Geometric statement

For primitive $\xi$ modulo $3^n$ and sufficiently small fixed $\epsilon>0$,
put $\vartheta(j,l)=\{\xi3^{2j-2}2^{1-l}/3^n\}$, centered modulo one.
The black points $|\vartheta(j,l)|\leq\epsilon$ in
$1\leq j\leq\lfloor n/2\rfloor$ form disjoint maximal triangles

$$j\geq j_*,\quad l\leq l_*,\quad
 (j-j_*)\log9+(l_*-l)\log2\leq s_*.$$

Distinct triangles are separated by Euclidean distance at least
$\frac1{10}\log(1/\epsilon)$, and lie that far to the left of the right
edge. The phase at the top determines $s_*$ by
$|\vartheta(j_*,l_*)|=\epsilon e^{-s_*}$.
Disjointness and the corner formulas are used by
[[../wiki/theory/models_computation/tao_power_rate/L1151_fixed_crossing_depth_budget/_proof|the fixed-crossing arithmetic proof]].

## Stopped-discount statement

Let $b_j$ be independent with $\Pr(b_j=b)=(b-1)2^{-b}$, and retain the
points $(j,\sum_{h\leq j}b_h)$ for which $b_j=3$. Their holding increments
have means $(4,16)$. Starting at a marked point, enter the first black
triangle, wait until above its top, then seek the next black triangle.
Let $\mathcal R$ count entries and $t_r$ be the marked index of entry $r$.
For $r\geq1$, the lemma states

$$\mathbb E\left[1_{\mathcal R\geq r}
 \exp\left(-\sum_{p=1}^{t_r}1_W(V_p)+\epsilon r\right)\right]
 \leq e^\epsilon.$$

Only points before entry $r$, hence inside the horizontal horizon, occur in
this expression. If $W_n$ counts all white marks up to that horizon, it
follows that
$\mathbb E[1_{\mathcal R\geq r}e^{-W_n}]\leq e^\epsilon e^{-\epsilon r}$,
with a fixed factor if the initial mark is counted differently. This is the
input in [[../wiki/theory/models_computation/tao_power_rate/L1153_sparse_crossing_mixing_bridge/_proof|the many-crossing part of the mixing bridge]].
It costs an exponential in the number of crossings, not automatically in $n$.
