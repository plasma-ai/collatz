---
name: theory/g1_tower/L3669_proportional_gap_source_connection/_proof
desc: The actual moving two-source windows have an invertible three-by-three connection
  and exact descent-lattice recurrence. Proof and scope.
tags: []
sources: []
created: '2026-10-27T16:00:00Z'
updated: '2026-10-27T16:00:00Z'
---

# theory/g1_tower/L3669_proportional_gap_source_connection/_proof

***

Retain $F,r,z_s,H,A_U,B_{s,U}$ from L3667, allowing $m$ to vary.
For any permitted input monomial write
$F_j=(A_{v^j}(1),B_{0,v^j}(1),B_{1,v^j}(1))$.
The matrix $F_{h,m}$ has rows $F_0,F_1,F_2$ and is invertible by L3664.
Put

$$N=2h,\quad u_s=r^{-m}/z_s,\quad s=u_0+u_1,\quad p=u_0u_1,$$
$$R=r^{-h-1},\quad q=r^{-N-3},\quad q'=r^{-N-4}.$$

The endpoint polynomials are $E_-=v^2-sv+p$ and
$E_+=v^2-Rsv+R^2p$. L3664's full-source relations give

$$F_{j+3}=(r^{-N-j-3}+Rs)F_{j+2}
 -(r^{-N-j-3}s+R^2p)F_{j+1}+r^{-N-j-3}pF_j. \tag{1}$$

Adding the two endpoint roots multiplies $H$ by $E_+$.
Substituting (1) at $j=0,1$ into the three new rows gives

$$J_h=\begin{pmatrix}
R^2p&-Rs&1\\
qp&-qs&q\\
q'qp&q'((1-R^2)p-qs)&q'(q+(R-1)s)
\end{pmatrix},\qquad F_{h+1,m}=J_hF_{h,m}. \tag{2}$$

For a shift of the entire window, $H_{h,m+1}(v)=r^{-N}H_{h,m}(rv)$.
The coefficient transform implies $F_j(\mathrm{new})=r^{-N-j}F_{j-1}$
for $j=1,2$. The temporary Laurent monomial $v^{-1}$ determines the
remaining row. Applying the telescoping identity of L3664 to
$v^{-1}(E_--r^{N+2}vE_+)$ gives its full-source value zero. Its lowest
degree is $-1$; the boundary term is exactly the degree-$m$ coefficient,
which vanishes at both roots $r^{-m}/z_s$. Solving for $F_{-1}$ gives

$$J_m=\begin{pmatrix}
\frac{r^{-N}}p(s+r^{N+2}R^2p)&-\frac{r^{-N}}p(1+r^{N+2}Rs)&r^2/p\\
r^{-N-1}&0&0\\
0&r^{-N-2}&0
\end{pmatrix},\qquad F_{h,m+1}=J_mF_{h,m}. \tag{3}$$

This auxiliary Laurent calculation makes no assertion about integer
orbits at negative indices. The stated domain ensures the finite
truncations on both sides; (2) is used only where its new degree-two
auxiliaries are defined, in particular throughout $m=4h+4$.

Direct determinant expansion gives

$$\det J_h=r^{-2N-7}p(R-1)^2(Ru_0-u_1)(Ru_1-u_0),\qquad
\det J_m=r^{-2N-1}/p. \tag{4}$$

All factors are nonzero. Since $a\ge3$, $r<1$ and $R>1$; hence
$R\ne1,2/a$. The equation $R=a/2$ would imply
$a^{10h}=2^{13h+3}$, impossible for odd $a$. A fixed-dimensional
adjugate now bounds the logarithmic power-basis numerator and denominator
heights of each matrix and its inverse by $O(h)$ at $m=4h+O(1)$.

For the actual windows define

$$T_h=J_m(h+1,m+3)J_m(h+1,m+2)J_m(h+1,m+1)J_m(h+1,m)J_h(h,m),
\quad m=4h+4.$$

Then $F_{h+1,4h+8}=T_hF_{h,4h+4}$. Lift right multiplication
$U\mapsto UT_h$ to its rational $60$-coordinate matrix $\mathcal L(T_h)$.
Let $G_h$ be the $60$-by-$5$ matrix of raw descent equations and
$O_h$ the $60$-by-$2$ raw rational output matrix, before any denominator
clearing. Linearity in the three source values proves

$$G_{h+1}=\mathcal L(T_h)G_h,\qquad
O_{h+1}=\mathcal L(T_h)O_h. \tag{5}$$

Taking the saturated integer kernel of the first matrix reconstructs
$S_{h+1}$. Clearing the actual output denominator and imposing the known
constant-coefficient congruence reconstructs $B_{h+1}$. No bank digits
enter either operation. Equality of raw constraint columns suffices;
there is no need to compare two large Hermite bases.

Conversely transport an old input as $UT_h^{-1}$ and clear rational
denominators. Its three full-source values are a common rational multiple
of the old values. Its nonzero primitive affine output is consequently
the same polynomial, up to sign. Transport alone gives no sequence of
improving primitive margins. Saturating the whole integer module can
add inputs and is a distinct operation, whose ordinary basis cost is open.
