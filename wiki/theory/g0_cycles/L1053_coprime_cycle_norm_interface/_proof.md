---
name: theory/g0_cycles/L1053_coprime_cycle_norm_interface/_proof
desc: "Argument and exact scope for L1053."
tags: []
sources: []
created: 2026-10-24T10:53:50Z
updated: 2026-10-24T10:53:50Z
---

# theory/g0_cycles/L1053_coprime_cycle_norm_interface/_proof

***

The polynomial $X^K-2$ is Eisenstein at 2. Thus
$1,\alpha,\ldots,\alpha^{K-1}$ is a field basis, and every element
of $R=\mathbb Z[1/2][\alpha]$ has a unique dyadic coefficient vector.
The $K$ embeddings send $\alpha$ to $\alpha\zeta^\ell$.
Since multiplication by $A$ permutes the $K$th roots of unity,
$|N(\beta)|=|2^A-3^K|=|\Delta|$.

Choose integers $u,v$ with $uK+vA=1$ and put
$\gamma=2^u3^v\pmod\Delta$. All inverses exist, because
$\gcd(\Delta,6)=1$. Then $\gamma^K=2$ and $\gamma^A=3$.
Evaluation at $\gamma$ surjects $R/(\beta)$ onto
$\mathbb Z/\Delta\mathbb Z$. The multiplication matrix of $\beta$
has determinant $\pm\Delta$; localizing at 2 preserves this odd index.
The two finite groups have the same cardinality, so evaluation is an isomorphism.
This also covers $|\Delta|=1$ via the zero quotient ring.

Put $c_i=KE_i-Ai$ and $F=\sum_i\alpha^{c_i}$. Modulo $\beta$,

$$
3^{K-1}F\equiv\sum_i3^{K-1-i}2^{E_i}=\rho.
$$

Hence $\Delta\mid\rho$ is equivalent to $F\in\beta R$.
It implies $f=hF+\beta g\in\beta R$ for arbitrary $h,g\in R$;
the multiplier need not be a unit. Nonvanishing of $f$ is a separate condition.

For nonzero $f=\sum_{j<K}f_j\alpha^j$, put

$$
v=\min_{f_j\ne0}(K v_2(f_j)+j),\qquad f^*=\alpha^{-v}f.
$$

The minimum is unique since the displayed valuations have distinct residues
modulo $K$. After reducing powers by $\alpha^K=2$, all coefficients
of $f^*$ are integers and its constant coefficient is odd.
Modulo 2, multiplication by $f^*$ acts on
$\mathbb F_2[X]/(X^K)$ with determinant equal to the $K$th power
of that constant coefficient. Its determinant is odd. Since
$|N(\alpha)|=2$, this proves

$$
|N(f^*)|=\operatorname{oddpart}(|N(f)|).
$$

Here odd part removes any power of 2 from a nonzero dyadic rational.
If $f^*=\beta h^*$, its norm is $\pm\Delta N(h^*)$ with $N(h^*)$
dyadic. Since $N(f^*)$ is an odd integer and $\Delta$ is odd, $N(h^*)$
must be an odd integer. Therefore $|\Delta|$ divides $|N(f^*)|$.

Fourier orthogonality and arithmetic-geometric mean give

$$
\frac1K\sum_{\ell<K}|\sigma_\ell(f^*)|^2
=\sum_{j<K}(f_j^*)^2 4^{j/K}
=4^{-v/K}\sum_{j<K}f_j^2 4^{j/K}=:E(f),
$$

and hence the claimed bound $|\Delta|\le|N(f^*)|\le E(f)^{K/2}$.

The exact orbit interpretation prevents treating quotient positivity as
extra information. Let $x_i$ be the rational periodic orbit of $w$.
The recurrence $2^{e_i}x_{i+1}=3x_i+1$ and
$c_{i+1}=c_i+Ke_i-A$ imply

$$
(\alpha^A-3)\sum_i x_i\alpha^{c_i}=\sum_i\alpha^{c_i}=F.
$$

After the same normalization as $F$, its term in residue $j_i$ has
coefficient $2^{h_i}$, and $F^*/\beta$ has coefficient $2^{h_i}x_i$.
All are positive for every positive rational candidate. If $F^*/\beta$
belongs to $R$, it belongs to $\mathbb Z[\alpha]$: the inverse
multiplication matrix for $\beta$ has only the odd denominator $\Delta$,
and a rational number with both an odd denominator and a dyadic denominator
is an integer. Every $x_i$ has odd denominator, so the normalized quotient
coefficients are integers if and only if all $x_i$ are integers.
This is exactly the original cycle integrality, not a new height bound.

The bounds impose a strong requirement on any energy-based exclusion.
In the first positive cell $0<\Delta<3^K$, a successful strict bound
$E(f)^{K/2}<\Delta$ requires $E(f)<9$. Since $f^*$ has integer
coefficients and odd constant, $\sum_j(f_j^*)^2\le8$: at most eight
terms, constant $\pm1$, and at most one coefficient of magnitude 2.
For $K<A<2K$ the corresponding support bound is fifteen. In a
nontrivial positive integer cycle all odd values are at least 3, so
$2^{A/K}\le10/3$ and the support bound improves to eleven.
These are necessary conditions, not constructions of such representatives.

A bounded-support vector can be moved back to rational S-unit coordinates:
for $0\le j<K$, choose $0\le v_j<K$ and $u_jK+v_jA=j$.
Then $|u_j|\le A$ and
$\alpha^j\equiv2^{u_j}3^{v_j}\pmod\beta$.
With fixed support bound and coefficient alphabet this gives fixed
polynomials $U-V$ and $\sum c_jZ_j$ in fixed dimension and degrees 1.
It does not supply compression, exception classification, or effectivity.
Field nonvanishing does not imply nonvanishing after that substitution:
$\beta=2\alpha^{A-K}-3$ when $K<A<2K$ maps to $2(3/2)-3=0$.

For $d=\gcd(A,K)>1$, instead
$|N(\alpha^A-3)|=|2^{A/d}-3^{K/d}|^d$.
This is not the whole conductor; the preceding quotient-ring argument
does not treat that case.
