---
name: theory/g1_tower/L3324_matching_reflection_images/_proof
desc: |
  A dyadic unit pivot, a monomial cross determinant and a finite
  Fourier bound prove the matching reflection image and its scope.
created: 2026-10-28T13:00:00Z
updated: 2026-10-28T13:00:00Z
---

# theory/g1_tower/L3324_matching_reflection_images/_proof

Write $c_k=q^{e_k}$, so $c_0=1$. The contact equations eliminate $B$:

$$
\sum_{j=0}^h c_{|n-j|}a_j=0\quad(1\le n<h),\qquad
b_0=0,\quad b_h=-a_h/2,\quad
b_n=\frac12\sum_{j<n}a_jc_{n-j}\quad(0<n<h).
$$

Since $e_k\ge k$ for $k\ge1$, the interior matrix
$M_h=(c_{|n-j|})_{1\le n,j<h}$ is the identity modulo two in
$\mathbb Z_{(2)}$. Its determinant is an odd unit. For $h=1$ the
interior is empty. Thus the endpoints determine a unique solution
and the solution space has dimension two for every $h$.

Let $L,R$ have endpoints $(1,0),(0,1)$. Reversing the equations gives
$R(z)=z^hL(1/z)$. Their interior coefficients are even elements of
$\mathbb Z_{(2)}$. Eliminating the interior in the full matrix $K_h$
leaves the endpoint Schur complement

$$
\begin{pmatrix}s_h&t_h\\t_h&s_h\end{pmatrix},\qquad
s_h=1-c^{\mathsf T}M_h^{-1}c,\qquad
c=(c_1,\ldots,c_{h-1})^{\mathsf T}.
$$

Here $s_h$ is odd and $t_h$ is even. The future residual coefficients
at degree $h$ of $A_+=L-R$ and $A_-=L+R$ are respectively
$-(t_h-s_h)/2$ and $-(t_h+s_h)/2$. Each has dyadic order $-1$.
All higher coefficients of either template residual are in
$\mathbb Z_{(2)}$.

Put $C=A_+B_--A_-B_+$. Using the future residuals cancels $Y_f$
and proves that $C$ is divisible by $z^h$. Using the past residuals
cancels $Y_b$ and bounds its degree by $h$, since each past residual
is $O(1)$ at infinity. The coefficient of degree $h$ is the difference
of the displayed future coefficients, because $A_+(0)=A_-(0)=1$.
It equals $-s_h$. Hence

$$
A_+B_--A_-B_+=-s_hz^h.
$$

## Uniform real bound

The absolutely convergent symbol is
$f(\theta)=1+2\sum_{k\ge1}q^{e_k}\cos(k\theta)$. For
$x=\cos\theta$ its first four terms are

$$
1+2q\cos\theta+2q^2\cos(2\theta)+2q^4\cos(3\theta)
=\frac{9+12x+144x^2+128x^3}{81}\ge\frac8{81}.
$$

For $x\ge-1/2$, the numerator minus eight is at least
$1+12x+80x^2\ge11/20$. For $x=-1+t$, $0\le t\le1/2$, it is
$5+108t-240t^2+128t^3$, a concave polynomial whose endpoint
values are five and fifteen.

Now $e_4=8$ and $e_{k+1}-e_k=k+1-\tau(k)\ge4$ for $k\ge4$.
The absolute remaining tail is at most

$$
\frac{2q^8}{1-q^4}=\frac{512}{5265},\qquad
\frac8{81}-\frac{512}{5265}=\frac8{5265}.
$$

Also $f\le1+2\sum_{k\ge1}q^k=5$. Integrating $f$ against the
squared absolute value of a finite trigonometric polynomial gives
$(8/5265)I\le K_h\le5I$. This bounds real inverses and Schur
complements, not the denominators of rational solutions.

## Literal source and finite matching block

At $i=4^t$ the binary identities, valid for $0\le k<i$, are

$$
d_{i+k}=d_i+k-\tau(k),\qquad
d_{i-1-k}=d_i-k-2+\tau(k),\qquad d_i=i+7.
$$

The first follows from adding $k$ below the sole nonzero bit of $i$.
For the second, the lower $2t$ bits of $i-1-k$ complement those of
$k$; their parity is $\tau(k)$ because $2t$ is even.
No identity for an infinite past is needed.

For clarity the formal bank can be constructed directly from its
convergent dyadic series in the statement. Its normalized bank at
cut $i$ is

$$
Y_i=2^{d_i-T_i}(3^{S_i}\rho+E_i)
   =-\sum_{k\ge1}2^{k-1}q^{d_i+\cdots+d_{i+k-1}}.
$$

This follows by iterating $Y_j=q^{d_j}(2Y_{j+1}-1)$; it also follows
by substituting the defining sum for $\rho$ and cancelling its first
$i$ terms with $E_i$. Each omitted term has increasing dyadic order.
For $k\le h\le i$ the displayed depth identity turns its term into
$-c_k z_i^k/2$, where $z_i=3q^{d_i}$. Therefore the needed finite
future contact is the one defining $A_\pm,B_\pm$. The backward depth
identity supplies the past coefficients used in the same finite
equations.

The leading residual at $z_i$ has order $d_i h-1$. Terms of formal
degree greater than $h$ in the matched finite product have order at
least $d_i(h+1)$. The actual source terms beyond its matched block
also have strictly larger order: the $h$th source term already has
order $d_i h+e_h-1$, and every subsequent source term increases
order by $1+d_{i+k}$. All coefficients of $A$ are dyadically
integral. Thus the leading order cannot cancel.

For each pulled row,

$$
U\rho+V
=2^{T_i-d_i}\bigl(A(z_i)Y_i+B(z_i)\bigr).
$$

It has exact order $W=T_i+d_i(h-1)-1$. Also $U$ is odd in
$\mathbb Z_{(2)}$, since $A(0)=1$ and $z_i$ is even. Both $U,V$
are in $\mathbb Z_{(2)}$: $T_i-d_i=S_i+i-6\ge0$ for $i\ge1$,
and the sole possibly half-integral coefficient of $B$ is its
degree-$h$ coefficient, whose evaluation is integral.

Clearing coordinate denominators and dividing the complete integer
gcd scales each row by an odd unit. Hence it preserves both the
residual order and the odd first coordinate. Equivalently one can
first clear every polynomial coefficient denominator, including the
factor two in $b_h$, evaluate, and divide the complete evaluated
content. That even factor is explicitly cancelled in this
normalization; it is not free membership in an integral coefficient
lattice.

The $E_i A(z_i)$ terms cancel in the determinant. The cross
polynomial gives

$$
\det\begin{pmatrix}U_+&V_+\\U_-&V_-\end{pmatrix}
=-3^{S_i}2^{T_i-d_i}s_h z_i^h,
$$

of order $T_i+d_i(h-1)=W+1$. Primitive normalization preserves it.

## Image and price

Both primitive rows have odd first coordinate and residual order
exactly $W$. Thus their slopes are
$-\rho+2^W$ modulo $2^{W+1}$. Their odd saturation lies in the
stated $E_h$. By Smith normal form, the index of the odd saturation
of a nonsingular integer row lattice is the power of two in its
determinant. That index is $2^{W+1}$ here, equal to the index of
$E_h$, so containment is equality.

Reducing its congruence modulo $2^W$ gives
$E_h\subset\Lambda_W(\rho)$. If $(u,v)\in\Lambda_W(\rho)$, then

$$
2v-(-\rho+2^W)\,2u
=2(v+\rho u)-2^{W+1}u\equiv0\pmod{2^{W+1}},
$$

so $2\Lambda_W(\rho)\subset E_h$. The positive cones contain integer
points, and their integer prices have minima. Inclusion gives the
lower price bound; doubling a minimizing point in $\Lambda_W$
gives the upper bound.

The scalar coefficients lifting an integer point of the saturation
have odd denominators by its definition, or directly by Cramer's
rule. Their actual evaluated content can be cleared and cancelled.
No coefficient height estimate, cofinal price saving or ordinary
integer realization follows from this lifting statement.
