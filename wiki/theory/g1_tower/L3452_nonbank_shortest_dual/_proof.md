---
name: theory/g1_tower/L3452_nonbank_shortest_dual/_proof
desc: Saturation, exact dual Gram matrices, a two-dimensional bank minimum and a nonzero phase certify the three counterexamples.
tags: []
sources: []
created: 2026-10-27T09:12:31Z
updated: 2026-10-27T09:12:31Z
---

# theory/g1_tower/L3452_nonbank_shortest_dual/_proof

***

For the binary series, start with $\beta_0=1$. For each size $m$,
append the first bit in $0,1$ making the Hankel matrix
$(\beta_{1+i+j})_{0\leq i,j<m}$ nonsingular over $\mathbb F_3$,
then append the first bit making
$(2\beta_{2+i+j}-1)_{0\leq i,j<m}$ nonsingular. The finite checker
verifies every required choice. Set $b_0=0$, $b_j=1-\beta_j$,
$d_j=4j+5+b_j$, $e_0=0$, $e_j=\sum_{i=1}^jd_i$, and
$\Phi=\sum_j2^jX^{e_j}$. Only the finite prefixes needed by the
three stated windows are used in this claim.

The control uses $e_j=2j^2+7j$, $u_0=-243$, and
$m_j=2^{4j+10}$. Choose the positive odd $a_j<2m_j$ congruent
to $u_j$ modulo $m_j$ for which $(u_j-a_j)/m_j$ is odd, and
set $u_{j+1}=3^{4j+9}(u_j-a_j)/m_j$. Put
$\Phi_{\rm ctl}=\sum_j2^ja_jX^{e_j}$. The negative odd recurrence
is well-defined. Telescoping gives

$$
 -243=\sum_{j<N}2^ja_j(2/3)^{e_j}
            +2^N(2/3)^{e_N}u_N.
$$

The last term tends to zero dyadically, proving a rational bank of one.
This series has the same support and exact coefficient valuations as the
affine reset calibration, but different odd toll factors. It is not an actual
reset tape and is not a Collatz counterexample.

For each window let $q_i$ be the retained homogeneous integer kernel
basis, and let $B$ have rows $(q_{i,j}2^j3^{D-j})_j$.
The checker verifies all contact and zero-coordinate equations, rational rank,
and maximal-minor content one. These imply that the rows span the full integer
kernel. In this integer-scaled coordinate system the dual basis is

$$
 B^*=(BB^{\mathsf T})^{-1}B.
$$

Every dual vector is $zB^*$ for an integer row $z$. The normalized
weights of the statement multiply each dual vector by $3^D$, a common
factor that leaves all comparisons unchanged.

Let $U$ be the retained integer dual transform. Its determinant is
$\pm1$, checked exactly. The Gram matrix of the resulting complete dual
basis is $U(BB^{\mathsf T})^{-1}U^{\mathsf T}$. Exact Schur
complements give its Gram-Schmidt squared lengths $g_i$. Every nonzero
integer combination has squared norm at least $\min_i g_i$: take its
last nonzero basis coefficient and project onto the corresponding orthogonal
direction. At the second binary and control windows this lower bound equals
the selected row norm, proving exact shortestness. At the first binary window
an upper witness suffices for the comparison below.

Let $E$ have rows consisting of the cleared evaluations $(A_i,B_i)$
of $(P_i,Q_i)$. A dual is bank-type exactly when
$z\in\operatorname{col}_{\mathbb Q}(E)\cap\mathbb Z^r$.
Hermite reduction of $E$, together with its unimodular transform,
constructs this saturated rank-two integer lattice of pairings. The retained
two-row basis is checked against that lattice by Hermite form. Its metric is
again $(BB^{\mathsf T})^{-1}$. The exact two-dimensional Gauss
inequalities certify its first minimum by completing the square, as in the
proof of the image minimum in L3450; no result about a returned high-dimensional
LLL basis is used.

In every window the squared norm of the nonbank witness is strictly less than
this minimum bank-type squared norm. Its pairing row also increases
$\operatorname{rank}E$ from two to three. Thus it is outside the bank
subspace and no shortest dual can be bank-type, whether or not the chosen
witness itself has been proved shortest.

Finally, if $u\in\Lambda_0^*$, every representative of a coset
$t+\Lambda_0$ obeys

$$
 \|t+v\|_1\geq
 \frac{\operatorname{dist}(\langle u,t\rangle,\mathbb Z)}{\|u\|_\infty}.
$$

The numerator is unchanged modulo integers when $v\in\Lambda_0$.
The inequality follows from the dual l1/sup-norm inequality. The retained
control target has constant three. The exact rational phase of the selected
dual and its normalized sup norm make the displayed quotient exceed
$2^{192}$, as checked by integer comparison. The phase, not the dual
length alone, makes this a genuine obstruction to that coset.
