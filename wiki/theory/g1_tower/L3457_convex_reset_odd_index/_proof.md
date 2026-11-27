---
name: theory/g1_tower/L3457_convex_reset_odd_index/_proof
desc: A two-row primitive coefficient basis and its exact Casoratian certify the full odd-index counterexample on an actual positive prefix.
tags: []
sources: []
created: 2026-10-27T11:51:44Z
updated: 2026-10-27T11:51:44Z
---

# theory/g1_tower/L3457_convex_reset_odd_index/_proof

Let $c_0=1,c_9=2,c_{23}=4,c_{40}=8,c_{61}=16$, with every other
$c_j=0$ for $0\le j<87$. Define $P_i=[Q_i\Phi]_{\le37}$,
where

$$
 Q_0=1+X+X^2-2\sum_{j=17}^{23}X^j+4\sum_{j=34}^{37}X^j
$$

and the coefficients of $Q_1$, in increasing degree order, are

```text
0,1,2,-2,-2,-2,8,-2,-2,-2,8,-2,-2,-2,8,-2,-2,8,-4,
-6,12,0,-2,-4,4,4,4,-16,4,4,4,-16,4,4,-16,8,12,-24.
```

Direct multiplication gives $[X^j]Q_i\Phi=0$ for $38\le j<74$.
The constraint matrix $C_{j,k}=c_{k-j}$, $0\le j\le37$,
$38\le k\le73$, has the square submatrix on rows $2,\ldots,37$
of determinant $-2^{96}$. Thus its kernel has rational dimension two.
The first two coordinates of $Q_0,Q_1$ form the matrix
$\left(\begin{smallmatrix}1&1\\0&1\end{smallmatrix}\right)$.
Subtracting an integral combination to cancel these coordinates from any
integral kernel row leaves zero, by the nonsingular constraint submatrix.
Consequently the displayed rows form the full integer kernel.

The paired maximum coefficient heights are 4 and 60. Another direct
polynomial multiplication gives

$$
 P_0Q_1-P_1Q_0=-160X^{74}.
$$

Clearing evaluations by $3^{37}$ therefore gives determinant
$-160\cdot2^{74}=-5\cdot2^{79}$. Since this is the full source
basis, its absolute value is the full image index. Direct source evaluation
modulo $2^{87}$ gives common precision 79, and both images satisfy
$|A|+243|B|<2^{79}$. Terms starting at degree 87 cannot change this
precision. All these calculations are reproduced by the exact evidence.

The support gaps $9,14,17,21,26$ strictly increase. They are the
initial gaps of the determinant-defined binary calibration retained with
[[theory/g1_tower/L3450_integral_pade_image_escape/_index|L3450's finite integral-image tests]]. The actual initial depth is five and the five
even gaps are all one. A positive original bank and state are

$$
 M=930917798565159894860809157,\qquad
 x_0=29789369554085116635545893023.
$$

The complete prefix has

$$
 S=66,\quad T=92,\quad E=133835041789452772499098838291.
$$

The recurrence $M_{j+1}=(3^{d_j}M_j+2^{g_j}-1)/2^{g_j+d_{j+1}}$
and every shortcut step are verified at this same positive bank. Thus the
odd index is present for actual reset tolls and increasing gaps. The result
does not assert that any positive integer realizes the entire infinite
binary word.
