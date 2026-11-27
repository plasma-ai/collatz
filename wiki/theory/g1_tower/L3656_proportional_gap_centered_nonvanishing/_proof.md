---
name: theory/g1_tower/L3656_proportional_gap_centered_nonvanishing/_proof
desc: Rational tail bounds, Gaussian rescaling, root control and full coefficient norms.
tags: []
sources: []
created: 2026-10-27T01:40:00Z
updated: 2026-10-27T01:40:00Z
---

# theory/g1_tower/L3656_proportional_gap_centered_nonvanishing/_proof

***

## Affine normalization at all integer indices

Use $q=a/2$, $\nu=q^{10}/8$, $S_m=m(m+19)/2$ and

$$
G_{10b+r}=15b^2+(36+3r)b+G_r,\qquad
(G_0,\ldots,G_9)=(0,4,8,12,17,22,27,33,39,45).
$$

Euclidean division $m=10b+r$, $0\le r<10$, defines this for every
integer $m$. The forward and backward recurrence in
[[theory/g1_tower/L3650_proportional_gap_normalization/_proof|L3650's normalization]]
has $y_0=1024M$ and

$$
y_{m+1}=q^{m+10}2^{-g_m}y_m+\eta(1-2^{-g_m}),\qquad
A_m=1024q^{S_m}2^{-G_m}.
$$

Write $y_m=A_m(M+c_m)$. At $a=3,\eta=1$ we claim

$$
-3/8<c_m<1/1024\qquad(m\in\mathbb Z).                 \tag{1}
$$

The increments are $(1-2^{-g_m})/A_{m+1}$. The exact rational
certificate in evidence/util/centered_certificates.py under the
owning research page checks (1) for $-30\le m\le30$.
It also checks the following tail conditions, each on ten residue
classes. If $f_i=A_{i+1}/A_i$, then $f_{i+10}=\nu f_i$,
$f_i\ge2$ for $30\le i<40$, and $\nu>1$. The positive tail has
total variation at most $2/A_{31}$, with
$0\le c_{30}$ and $c_{30}+2/A_{31}<1/1024$.

For $i\le-31$, $g_i<0$ and
$|c_{i+1}-c_i|\le U_i=q^{-i-10}/A_i$.
The ratio $U_{i-1}/U_i=qf_{i-1}\le1/2$ is checked for
$-40\le i\le-31$ and decreases by $\nu^{-1}$ every ten steps left.
The remaining variation is at most $2q^{21}/A_{-31}$.
Both $c_{-30}$ plus and minus this error lie strictly between
$-3/8$ and zero. This proves (1) on all indices.
Changing $\eta$ reflects $c_m$, so $|c_m|<3/8$ for both signs.

These are inequalities for rational affine coefficients. No real
series is identified with the compatible dyadic bank.

## Gaussian rescaling

The clocks give

$$
A_{s+i+10j}=\frac{A_{s+i}A_{s+10j}}{A_s}\nu^{ij}.
$$

Positive row and column rescaling therefore changes the pencil to
$MK+C$, where

$$
K_{ij}=\nu^{-(i-j)^2/2},\qquad
C_{ij}=K_{ij}c_{s+i+10j}.
$$

The product of the removed scales is
$\mathcal A=\prod_{i<n}A_{s+11i}$.
Put $\tau=2\sum_{k\ge1}\nu^{-k^2/2}$. At $a=3$,
$\nu>64/9$ and $\nu>7$. The first term is less than $3/4$;
the rest is less than
$2(1/49)/(1-1/49)=1/24$ (successive squared exponents increase
by more than two). Thus $\tau<19/24$.

The real symmetric matrix $K$ has eigenvalues between
$1-\tau$ and $1+\tau$, as follows also from the maximum-coordinate
proof of diagonal dominance applied to $K-\lambda I$.
Both the maximum row sum and maximum column sum of $|C|$
are at most $(3/8)(1+\tau)$, giving the same upper bound on
its Euclidean operator norm. Hence

$$
\|K^{-1}C\|_2\le\frac{3(1+\tau)}{8(1-\tau)}<129/40.
$$

The roots of $D_{n,s}$ are the negatives of eigenvalues of
$K^{-1}C$ and satisfy the stated bound. Its degree is $n$ because
$\det K>0$.

Every nonconstant derivative has its roots in the same open disk.
For $|z|\ge129/40$ and a root $r$ in the disk,
$\Re(z/(z-r))=\Re(1/(1-r/z))>0$. Summing over roots shows
$zP'(z)/P(z)\ne0$; iterate the argument.
The only positive integers inside the disk are $1,2,3$.
For each sign they fail

$$
3^{10}M+15\eta\equiv0\pmod{2^{15}},
$$

the first reset. This proves integer nonvanishing at every compatible
bank, including for the derivatives. For $\eta=1$ there is also a
direct check at every real $M\ge2$: the diagonal-dominance gap
exceeds $M-3/8-(M+1/1024)19/24$, which is positive at two
and increasing.

## Complete coefficient norm

The leading coefficient is $\mathcal A\det K\ge
\mathcal A(5/24)^n$, giving the lower norm bound.
For the upper bound, expand in permutations and use
$\|M+c_m\|_1<11/8$. The permanent of $K$ is no larger than the
product of its row sums, at most $(43/24)^n$. Consequently

$$
\|D_{n,s}\|_1\le\mathcal A(11/8)^n(43/24)^n
              =\mathcal A(473/192)^n.
$$

This estimates every coefficient, not only the leading one.
For $s=-cn+O(1)$, fixed $c\ge0$, and $\alpha=\log_2 3$, it implies

$$
\log_2\|D_{n,s}\|_1
=\left(\frac{\alpha}{2}-\frac{13}{20}\right)
  (c^2-11c+121/3)n^3+O(n^2).
$$

The statement is specialized to multiplier three. At multiplier five
the negative-index normalized affine terms can exceed $8\cdot10^8$
in magnitude. The correct integer charts and constant-depth cycles
remain controls; a constant-depth sequence does not have this growing
clock factorization and can give a rank-one determinant.
