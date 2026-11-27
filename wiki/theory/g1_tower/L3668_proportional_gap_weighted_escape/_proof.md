---
name: theory/g1_tower/L3668_proportional_gap_weighted_escape/_proof
desc: An exact residue sublattice and a Gram--Schmidt deficit bound supply a conditional
  fixed-tape exclusion. Proof and scope.
tags: []
sources: []
created: '2026-10-27T16:00:00Z'
updated: '2026-10-27T16:00:00Z'
---

# theory/g1_tower/L3668_proportional_gap_weighted_escape/_proof

***

## Exact conservative residue sublattice

Use the definitions of L3667. Set $\alpha_0=h(2h+1)$,
$b_0=28h+60$ and $e_h=\alpha_0+b_0$. L3663's multiplier orders
imply $3^{e_h}\mid c_1(U)$ for every $U\in S_h$.
There is a member with $c_1$ of exact order $e_h$ and $c_0$ a unit
at three. Indeed $\overline A=A_1(1)/3^{\alpha_0}$ is integral at
three and a monomial unit modulo three. Choose
$u_0=\overline A^{-1}$, $u_1=u_2=0$, and clear denominators by an
integer prime to three. Its $A_U(1)$ is rational of exact order
$\alpha_0$, so it satisfies all five equations.

L3663's leading constant coefficient, after this normalization and
removal of unit factors, projects as

$$\pi\bigl(t^{52h^2+772h+1336}(1-t^{-6})\bigr).$$

Modulo twenty the exponent is $0,8$ or $16$. After removing a power
of two, the three values are respectively $1,2,2$, all units at three.
Thus $c_0$ is a unit at three. In particular the homomorphism
$S_h\longrightarrow\mathbb Z/3^{e_h}\mathbb Z$, $U\mapsto c_0(U)$,
is onto, and its kernel $B_h$ has index exactly $3^{e_h}$.
The inverse-field construction proves the index only; its height
need not be useful.

Outside $B_h$, $v_3(c_0)<e_h\le v_3(c_1)$. After dividing by the full
integer coefficient gcd, the constant coefficient is nonzero modulo
three and the linear coefficient is zero modulo three. Hence the
primitive polynomial is nonzero at every integer. Some inputs inside
$B_h$ may also escape after full division; $B_h$ is a conservative
exceptional lattice, not the exact set of all failing inputs.

## Basis certificate

Write $L_h=E_h(S_h)$, $N_h=E_h(B_h)$, both of rank $55$ in the same
real span. The index identity implies

$$\operatorname{covol}(N_h)=3^{e_h}\operatorname{covol}(L_h). \tag{1}$$

For any integer basis $b_1,\ldots,b_{55}$ of $N_h$, let
$\gamma_h=\min_i\|b_i^*\|$, with $b_i^*$ its Gram--Schmidt vectors.
If $v=\sum_i z_ib_i\ne0$, take the last $j$ with $z_j\ne0$.
Projection on $b_j^*$ is $z_jb_j^*$, so $\|v\|\ge\gamma_h$.
Minkowski applied to an orthonormal cube supplies a nonzero vector of
$L_h$ with norm at most

$$R_h=\sqrt{55}\operatorname{covol}(L_h)^{1/55}. \tag{2}$$

The closed endpoint follows by decreasing strict volume bounds and
lattice discreteness. Therefore $\gamma_h>R_h$ supplies an input
outside $B_h$ at the size used in L3667.

Define $\delta_h=\log_2\operatorname{covol}(N_h)/55-\log_2\gamma_h$.
If $\delta_h\le h^2/20+O(h)$ cofinally, then (1)--(2) and
$\log_2 3>19/12$ give

$$\log_2(\gamma_h/R_h)
=\frac{e_h\log_2 3}{55}-\delta_h-\frac12\log_2 55
\ge\frac1{132}h^2-O(h)>0$$

at sufficiently large orders of that cofinal set. The same escaping
vectors have L3667's raw norm bound and value lower bound. Complete
primitive division improves their margin by the logarithm of the
odd part of the content.

A realizing orbit supplies one fixed positive integer $M=\rho$, not
changing finite realizers. The escaping affine forms satisfy

$$0<|Q(M)|\le\max(1,M)\|Q\|_1<2^{v_2(Q(\rho))}$$

once the surplus exceeds $\log_2\max(1,M)$, impossible for an
ordinary integer. Real theta evaluation plays no role in this
integer identification.

## Exact finite certificate and its limitation

If $\Delta_i$ are leading principal determinants of a basis Gram matrix,
$\|b_i^*\|^2=\Delta_i/\Delta_{i-1}$, $\Delta_0=1$.
The strict comparison can be tested without real approximation as

$$\left(\min_i\Delta_i/\Delta_{i-1}\right)^{55}
>55^{55}\det\operatorname{Gram}(L_h).$$

The retained evidence verifies this at $h=6,8$ and its failure for the
chosen basis at $h=4$. An LLL row length is not a shortest-vector
certificate; the displayed Gram inequality is the certificate.
These finite statements do not prove the cofinal deficit hypothesis.

Nor does an index and an $O(h)$-height step connection prove it.
For $L_h=\mathbb Z^{54}\oplus2^{h^2}\mathbb Z$ and
$N_h=\mathbb Z^{54}\oplus2^{h^2}3^{2h^2}\mathbb Z$, the index is
$3^{2h^2}$ and both diagonal step connections have $O(h)$ height.
Every basis has $\gamma_h\le1$, since $N_h$ has unit vectors.
Its deficit is at least $(1+2\log_2 3)h^2/55>h^2/20$.
Additional structure of the actual source recurrence is necessary.
