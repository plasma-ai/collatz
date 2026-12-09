---
name: theory/g0_cycles/L13577_signed_dual_lattice_l1_barrier/_proof
desc: |
  Proof of L13577: signed dual-lattice coset minimization and K = 10
  cross-polytope barrier, plus exact covolume identities and two-sided
  lambda_K(L_M) bounds for the cycle-relation hyperplane H_X.
tags: []
sources: []
created: 2026-12-07T08:23:06Z
updated: 2026-12-08T22:53:40Z
---

# theory/g0_cycles/L13577_signed_dual_lattice_l1_barrier/_proof

[[theory/g0_cycles/L13577_signed_dual_lattice_l1_barrier/_index|..]]

***

The proof has two parts corresponding to clauses (1) and (2) of
[[theory/g0_cycles/L13577_signed_dual_lattice_l1_barrier/_index|L13577]].

## 1. Signed coset representatives and the $K=10$ barrier (clause 1)

### 1.1 Determinant and coset representatives of $\Lambda/\mathbb Z^K$

For $K=1$, $L=[2^{e_0}-3]=[\Delta]$, so
$\det(L^{\mathsf T})=\det(L)=\Delta=(-1)^{1-1}\Delta$. For $K\ge2$, the
$K\times K$ matrix $L$ has entries $-3$ on the main diagonal,
$2^{e_i}$ at $(i,i+1\bmod K)$, and $0$ elsewhere; expanding along the
first row (or summing over the two permutations with nonzero product: the
identity and the $K$-cycle $(0,1,\dots,K-1)$ of sign $(-1)^{K-1}$) gives

$$
\det(L^{\mathsf T})=\det(L)=(-3)^K+(-1)^{K-1}2^A=(-1)^{K-1}(2^A-3^K)=(-1)^{K-1}\Delta.
$$

Because $L^{\mathsf T}$ has integer entries and nonzero determinant,
$\mathbb Z^K\subset\Lambda=L^{-\mathsf T}\mathbb Z^K$ with finite index
$[\Lambda:\mathbb Z^K]=|\det(L^{\mathsf T})|=\Delta$.

Since $\Delta=2^A-3^K$ is odd and coprime to $3$, $v_i\equiv 2^{E_i}3^{-i}\pmod{\Delta}$
is well defined for $0\le i<K$, with $v_0\equiv1\pmod{\Delta}$. For any
integer $t\in\{0,1,\dots,\Delta-1\}$, set
$s_i(t)=\operatorname{smod}(t v_i,\Delta)\in[-(\Delta-1)/2,(\Delta-1)/2]$,
so $h_{\mathrm{sig},i}(t)=s_i(t)/\Delta\in(-1/2,1/2)$ and
$s_i(t)\equiv t v_i\pmod{\Delta}$. For $1\le j<K$,

$$
2^{e_{j-1}}s_{j-1}(t)-3 s_j(t)\equiv
t\bigl(2^{e_{j-1}}2^{E_{j-1}}3^{-(j-1)}-3\cdot 2^{E_j}3^{-j}\bigr)=0
\pmod{\Delta},
$$

and for $j=0$ (with index $j-1\equiv K-1\pmod K$),

$$
2^{e_{K-1}}s_{K-1}(t)-3 s_0(t)\equiv
t\bigl(2^{E_{K-1}+e_{K-1}}3^{-(K-1)}-3\bigr)
=t\bigl(2^A 3^{1-K}-3\bigr)\equiv t\bigl(3^K 3^{1-K}-3\bigr)=0
\pmod{\Delta},
$$

using $2^A\equiv 3^K\pmod{\Delta}$. Dividing by $\Delta$ shows
$L^{\mathsf T}h_{\mathrm{sig}}(t)\in\mathbb Z^K$, hence
$h_{\mathrm{sig}}(t)\in\Lambda$.

Moreover, since $v_0=1$, the $0$-th coordinates
$h_{\mathrm{sig},0}(t)=\operatorname{smod}(t,\Delta)/\Delta\in(-1/2,1/2)$
are pairwise distinct modulo $1$ for $0\le t<\Delta$. Thus the $\Delta$
vectors $h_{\mathrm{sig}}(t)$ represent all $\Delta$ distinct cosets of
$\Lambda/\mathbb Z^K$, with $t=0$ corresponding to $\mathbb Z^K$.

### 1.2 Simultaneous $\ell_p$ minimization

Fix $0\le t<\Delta$ and any integer vector $m=(m_0,\dots,m_{K-1})\in\mathbb Z^K$.
For every coordinate $i$, $|h_{\mathrm{sig},i}(t)|\le(\Delta-1)/(2\Delta)<1/2$.
If $m_i\ne0$, then $|m_i|\ge1$ and the triangle inequality gives

$$
|h_{\mathrm{sig},i}(t)+m_i|\ge 1-|h_{\mathrm{sig},i}(t)|>\frac12>|h_{\mathrm{sig},i}(t)|.
$$

Therefore every coordinate of $h_{\mathrm{sig}}(t)+m$ has absolute value
at least $|h_{\mathrm{sig},i}(t)|$, with strict inequality on every
coordinate where $m_i\ne0$. For $1\le p<\infty$ this gives
$\|h_{\mathrm{sig}}(t)+m\|_p>\|h_{\mathrm{sig}}(t)\|_p$ whenever $m\ne0$,
and for $p=\infty$ any $m\ne0$ has a coordinate $m_i\ne0$ with
$\|h_{\mathrm{sig}}(t)+m\|_\infty\ge|h_{\mathrm{sig},i}(t)+m_i|>1/2>\|h_{\mathrm{sig}}(t)\|_\infty$.
Hence $h_{\mathrm{sig}}(t)$ is the unique vector minimizing $\|\lambda\|_p$
over $h_{\mathrm{sig}}(t)+\mathbb Z^K$ for every $1\le p\le\infty$.

### 1.3 Exhaustive verification on $w=(1,1,2,1,2,2,1,2,2,2)$

For $w=(1,1,2,1,2,2,1,2,2,2)$ we have $K=10$, $A=16$, and
$\Delta=2^{16}-3^{10}=65536-59049=6487=13\cdot 499$. Direct computation
gives $r_0=123073$, which is coprime to $6487$ (since $123073\equiv 2\pmod{13}$
and $123073\equiv 319\pmod{499}$), so $q(w)=\Delta=6487$.

Evaluating $\sum_{i=0}^9|\operatorname{smod}(t v_i,6487)|$ over all $6486$
integers $1\le t\le 6486$ in exact integer arithmetic (verified in
`evidence/main.py`) yields the exact minimum numerator $6867$, so

$$
\min_{1\le t<6487}\|h_{\mathrm{sig}}(t)\|_1=\frac{6867}{6487}>1.
$$

By Section 1.2, every vector $\lambda\in\Lambda\setminus\mathbb Z^K$
lies in $h_{\mathrm{sig}}(t)+\mathbb Z^K$ for some $1\le t<6487$, hence
satisfies $\|\lambda\|_1\ge\|h_{\mathrm{sig}}(t)\|_1\ge 6867/6487>1$.
Finally, every nonzero integer vector $m\in\mathbb Z^K\setminus\{0\}$
satisfies $\|m\|_1\ge1$, so no nonzero vector
$\lambda\in\Lambda\setminus\{0\}$ satisfies $\|\lambda\|_1<1$.

## 2. Cycle-relation kernel and $\lambda_K(\mathcal L_M)$ bounds (clause 2)

Assume $K\ge2$ and fix $M\ge1$.

### 2.1 Primitivity and oddness of $X$

Recall $x_i=r_i/\Delta$ with $2^{e_i}r_{i+1}-3 r_i=\Delta$. Since
$\gcd(2,\Delta)=\gcd(3,\Delta)=1$, any prime dividing $\Delta$ divides
$r_i$ if and only if it divides $r_{i+1}$. By induction
$g:=\gcd(\Delta,r_i)$ is independent of $i$, $q(w)=\Delta/g$ is odd, and
$X_i=r_i/g=q(w)x_i\in\mathbb Z$ satisfies

$$
2^{e_i}X_{i+1}-3 X_i=q(w)\qquad(0\le i<K)
$$

with $\gcd(X_0,q(w))=1$. Since $q(w)$ is odd and $2^{e_i}X_{i+1}$ is
even ($e_i\ge1$), $3X_i\equiv1\pmod2$, so every coordinate $X_i$ is odd.
Any common divisor $d$ of $X_0,\dots,X_{K-1}$ divides
$2^{e_0}X_1-3X_0=q(w)$ as well as $X_0$, hence divides
$\gcd(X_0,q(w))=1$. Therefore $X=(X_0,\dots,X_{K-1})\in\mathbb Z^K$ is
primitive.

### 2.2 Inclusions, index, and covolumes

Let $r^{(i)}:=2^{e_i}\mathbf b_{i+1}-3\mathbf b_i$ be the $i$-th row of
$L$ ($0\le i<K$), so the rows $r^{(0)},\dots,r^{(K-1)}$ form a $\mathbb Z$-basis
of $L^{\mathsf T}\mathbb Z^K$, a full-rank sublattice of $\mathbb Z^K$
of index $|\det L|=\Delta$. Define the linear homomorphism
$\phi:\mathbb Z^K\to\mathbb Z$ by $\phi(c)=c\cdot X$.

- Because $X$ is primitive, $\phi(\mathbb Z^K)=\mathbb Z$ and
  $\ker(\phi)=H_X$. A standard identity for primitive integer hyperplanes
  gives $\det(H_X)=\|X\|_2=q(w)\|x\|_2$: indeed, extending a $\mathbb Z$-basis
  $u_1,\dots,u_{K-1}$ of $H_X$ by a vector $u_K\in\mathbb Z^K$ with
  $u_K\cdot X=1$ yields a $\mathbb Z$-basis of $\mathbb Z^K$ of unit
  determinant, whose component orthogonal to $H_X$ has length
  $|u_K\cdot X|/\|X\|_2=1/\|X\|_2$, so $1=\det(H_X)/\|X\|_2$.
- For every $0\le i<K$, $\phi(r^{(i)})=2^{e_i}X_{i+1}-3X_i=q(w)$. Hence
  $\phi(L^{\mathsf T}\mathbb Z^K)=q(w)\mathbb Z$, and an element
  $c=\sum_{i=0}^{K-1}m_i r^{(i)}\in L^{\mathsf T}\mathbb Z^K$ lies in
  $\ker(\phi)=H_X$ if and only if $\sum_{i=0}^{K-1}m_i=0$, which holds
  if and only if $c=\sum_{i=1}^{K-1}m_i(r^{(i)}-r^{(0)})=\sum_{i=1}^{K-1}m_i v^{(i)}\in\mathcal L_0$.
  Thus $\mathcal L_0=H_X\cap L^{\mathsf T}\mathbb Z^K$.
- By the exact sequence
  $0\to H_X/\mathcal L_0\to\mathbb Z^K/L^{\mathsf T}\mathbb Z^K\to\mathbb Z/q(w)\mathbb Z\to0$,

  $$
  [H_X:\mathcal L_0]
  =\frac{[\mathbb Z^K:L^{\mathsf T}\mathbb Z^K]}{[\mathbb Z:q(w)\mathbb Z]}
  =\frac{\Delta}{q(w)}=\gcd(\Delta,r_0).
  $$

  Consequently $\det(\mathcal L_0)=[H_X:\mathcal L_0]\det(H_X)=\Delta\|x\|_2$.

- Finally, $\mathcal L_M=\phi^{-1}(2^M\mathbb Z)\supset\ker(\phi)=H_X$.
  Since $\phi(\mathbb Z^K)=\mathbb Z$,
  $\det(\mathcal L_M)=[\mathbb Z^K:\mathcal L_M]=[\mathbb Z:2^M\mathbb Z]=2^M$.

### 2.3 Two-sided bounds on $\lambda_K(\mathcal L_M)$

First, let $c_1,\dots,c_K\in\mathcal L_M$ be any $K$ linearly independent
vectors. Because $\dim_{\mathbb R}(H_X\otimes\mathbb R)=K-1$, at least
one vector $c_j$ lies outside $H_X$, so $c_j\cdot X$ is a nonzero integer
divisible by $2^M$, whence $|c_j\cdot X|\ge 2^M$. By Cauchy-Schwarz and
Hölder's inequality,

$$
2^M\le|c_j\cdot X|\le\|c_j\|_2\|X\|_2=q(w)\|x\|_2\|c_j\|_2,
\qquad
2^M\le|c_j\cdot X|\le\|c_j\|_\infty\sum_{i=0}^{K-1}X_i
\le K\,q(w)\,x_{\max}\,\|c_j\|_\infty.
$$

Taking the minimum over all linearly independent $K$-tuples in
$\mathcal L_M$ yields unconditionally

$$
\lambda_K(\mathcal L_M,\|\cdot\|_2)\ge\frac{2^M}{q(w)\|x\|_2},
\qquad
\lambda_K(\mathcal L_M,\|\cdot\|_\infty)\ge\frac{2^M}{K\,q(w)\,x_{\max}}.
$$

Now suppose $\lambda_{K-1}(H_X,\|\cdot\|_2)<2^M/(q(w)\|x\|_2)$. For every
vector $c\in\mathcal L_M$ with $\|c\|_2<2^M/(q(w)\|x\|_2)$, Cauchy-Schwarz
gives $|c\cdot X|\le\|c\|_2\|X\|_2<2^M$; since $2^M\mid c\cdot X$, this
forces $c\cdot X=0$ and hence $c\in H_X$. Thus $\mathcal L_M$ and $H_X$
have the exact same lattice points in the open Euclidean ball of radius
$2^M/(q(w)\|x\|_2)$, which already contains $K-1$ linearly independent
vectors of $H_X$. Therefore

$$
\lambda_i(\mathcal L_M,\|\cdot\|_2)=\lambda_i(H_X,\|\cdot\|_2)
\qquad(1\le i\le K-1).
$$

Choose $K-1$ linearly independent vectors $b_1,\dots,b_{K-1}\in H_X$ with
$\|b_i\|_2=\lambda_i(H_X,\|\cdot\|_2)$. The sublattice
$\Gamma:=\operatorname{span}_{\mathbb Z}(b_1,\dots,b_{K-1})\subset H_X$
has finite index in $H_X$, so by Hadamard's inequality,

$$
\prod_{i=1}^{K-1}\lambda_i(\mathcal L_M,\|\cdot\|_2)
=\prod_{i=1}^{K-1}\|b_i\|_2\ge\det(\Gamma)\ge\det(H_X)=q(w)\|x\|_2.
$$

On the other hand, Minkowski's Second Theorem for the Euclidean unit
ball of volume $\omega_K$ applied to the rank-$K$ lattice $\mathcal L_M$
of covolume $2^M$ gives

$$
\prod_{i=1}^{K}\lambda_i(\mathcal L_M,\|\cdot\|_2)
\le\frac{2^K}{\omega_K}\det(\mathcal L_M)
=\frac{2^K}{\omega_K}\,2^M.
$$

Dividing by $\prod_{i=1}^{K-1}\lambda_i(\mathcal L_M,\|\cdot\|_2)\ge q(w)\|x\|_2$
yields

$$
\lambda_K(\mathcal L_M,\|\cdot\|_2)\le\frac{2^K}{\omega_K}\cdot\frac{2^M}{q(w)\|x\|_2},
$$

completing the proof of clause (2). $\square$
