---
name: theory/g0_cycles/L1131_finite_depth_cycle_quotient_obstruction/_proof
desc: >-
  Four-step binary inverse branches give a bounded right inverse away
  from multiples of three. Generalized preimages force infinitely many
  quotient fixed classes, while the remaining chains prevent closed range.
tags: []
sources: []
created: 2026-10-24T13:06:49Z
updated: 2026-10-24T13:06:49Z
---

# theory/g0_cycles/L1131_finite_depth_cycle_quotient_obstruction/_proof

***

All Hilbert spaces and dimensions are over the complex numbers. Write
$H=\ell^2(\mathbb N_{\ge1})$, $Le_n=e_{T(n)}$, and $A=I-L$.
Every integer has at most two predecessors, so $\|L\|\le\sqrt2$.
Put $E=\{n\ge1:3\nmid n\}$, $D=\{n\ge1:3\mid n\}$, and
let $H_E,H_D$ denote the corresponding coordinate subspaces.

## A bounded right inverse on the 3-units

The subspace $H_E$ is $L$-invariant. For $y\in E$, choose
$a\in\{1,3\}$ when $y\equiv2\pmod3$, and
$a\in\{2,4\}$ when $y\equiv1\pmod3$, so that
$2^a y\not\equiv1\pmod9$. This is possible because the two choices
give distinct residues modulo nine, both congruent to one modulo three.
Define

$$
p(y)=16y,\qquad q(y)=2^{4-a}\frac{2^a y-1}{3}.
$$

The integer $x=(2^a y-1)/3$ is positive, odd, and prime to three.
Its exact shortcut path is
$x\longmapsto2^{a-1}y\longmapsto\cdots\longmapsto y$, of length $a$.
Consequently $p(y),q(y)$ are distinct positive integers in $E$ with
$T^4p(y)=T^4q(y)=y$. Pairs belonging to different $y$ are disjoint,
since their $T^4$ images differ.

Thus the map

$$
Re_y=\frac{e_{p(y)}+e_{q(y)}}2
$$

has norm $1/\sqrt2$ on $H_E$ and satisfies $L_E^4R=I$, where
$L_E=L|_{H_E}$. The norm-convergent geometric series defines

$$
U=-(I+L_E+L_E^2+L_E^3)R(I-R)^{-1}.
$$

Since $(I-L_E^4)R=R-I$, this gives

$$
(I-L_E)U=I,\qquad \|U\|\le9+6\sqrt2.
$$

In particular $A_E=A|_{H_E}$ is surjective. Surjectivity is asserted only
on $H_E$, not on all of $H$.

## Range decomposition and generalized kernels

Every $y\in D$ has exactly one predecessor, $2y$. For each odd positive
$s$ divisible by three, the coordinates $s2^j$, $j\ge0$, form a separate
chain in the compression to $H_D$. Let $S$ be the direct sum of backward
unilateral shifts on these chains. Relative to $H=H_E\oplus H_D$,

$$
L=\begin{pmatrix}L_E&C\\0&S\end{pmatrix},\qquad
A=\begin{pmatrix}A_E&-C\\0&I-S\end{pmatrix}.
$$

The operator $I-S$ is injective: a fixed chain sequence is constant and
cannot be square summable unless zero. Every positive power of $I-S$ is
therefore injective. The lower coordinate of $A^r$ is $(I-S)^r$, so

$$
\ker(A^r)\subset H_E\quad(r\ge1).
$$

Surjectivity of $A_E$ gives the exact description

$$
\operatorname{ran}A=H_E\oplus\operatorname{ran}(I-S). \tag{1}
$$

The range is dense: an adjoint fixed vector satisfies
$b(T(n))=b(n)$, hence $b(2^j n)=b(n)$ and must vanish by square
summability. It is not all of $H$. The square-summable vector having
coefficient $1/(j+1)$ at $3\cdot2^j$ and zero elsewhere is outside
the range. Otherwise its lower coordinates would give

$$
x(3\cdot2^j)-x(3\cdot2^{j+1})=\frac1{j+1}.
$$

Summing this equation contradicts $x(3\cdot2^j)\to0$. Thus the dense
range is nonclosed.

More generally, if $N$ is any closed $L$-invariant subspace of $H_E$,
then $N\subset\operatorname{ran}A$ by (1). For the quotient map $Q$,

$$
Q^{-1}\bigl(\operatorname{ran}(I-B)\bigr)
=\operatorname{ran}A+N=\operatorname{ran}A.
$$

A subset of $H/N$ is closed exactly when its inverse image under $Q$ is
closed. Hence the quotient range is nonclosed. It is dense because
$Q\operatorname{ran}A$ is dense in $H/N$.

## Infinite quotient kernel

Now assume $N\subset\ker(A^r)$ for a fixed integer $r\ge1$.
The preceding section supplies the range assertion.
[[theory/g0_cycles/L1130_hardy_cycle_transfer_obstruction/_index|L1130 supplies
an infinite-dimensional subspace of $\ker A$]]; by the coordinate argument
above the entire kernel lies in $H_E$.

For $h\in\ker A$ define $J(h)=QU^r h$. Since $A_EU=I$,

$$
A^rU^r h=h,\qquad A^{r+1}U^r h=0.
$$

Thus $J$ maps $\ker A$ into $\ker((I-B)^{r+1})$. It is injective:
$J(h)=0$ would put $U^r h$ in $N\subset\ker(A^r)$, forcing $h=0$.
The generalized quotient kernel is therefore infinite dimensional.

For any linear operator $G$ whose kernel is finite dimensional,

$$
\dim\ker(G^m)\le m\dim\ker G.
$$

Indeed $G$ maps $\ker(G^j)$ into $\ker(G^{j-1})$ with kernel
$\ker G$, and induction gives the inequality. Apply the contrapositive
with $G=I-B$ and $m=r+1$. Its kernel is infinite dimensional, proving
the theorem.

Even the closure of the union of all finite generalized kernels stays
inside $H_E$. Quotienting by a closed invariant subspace contained in
that closure therefore still has nonclosed range. No infinite-kernel
assertion for every such infinite-depth quotient is made.
