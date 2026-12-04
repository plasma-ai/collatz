---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/closure
desc: Exact signed closure, positive splitting and the limits of least-residue descriptions.
tags: []
sources: []
created: 2026-10-27T23:44:25Z
updated: 2026-10-27T23:44:25Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/closure

***

Let $(q,s)$ be $(3,1),(3,-1)$ or $(5,1)$, and let
$2^{K_i}m_{i+1}=q^{D_i}m_i+sC_i$, with positive exponents and
positive tolls prime to $2q$. Put
$$
\Delta=2^N-q^D,\qquad
S=\sum_iq^{D_{i+1}+\cdots+D_{t-1}}
       2^{K_0+\cdots+K_{i-1}}C_i.
$$
Composition gives $\Delta m_0=sS$. Consequently a positive integer
cycle exists exactly when $s\Delta>0$ and $|\Delta|\mid S$.

For sufficiency, propagate the rational recurrence from
$m_0=S/|\Delta|$. At each rotation its bank is a positive numerator
$S_i/|\Delta|$. Propagation places it in $\mathbb Z[1/2]$ and the
rotation formula in $\Delta^{-1}\mathbb Z$; since $\Delta$ is odd,
it is integral. Each $S_i$ is odd, proving oddness. Reduction of each
incoming edge modulo $q$ proves that its arriving bank is prime to $q$.
This proves sufficiency with all positive integer constraints.

## Splitting and ordered grids

An edge splits into exponents $(d,k),(D-d,K-k)$ exactly when
$$
C=q^{D-d}x+2^ky
$$
for positive tolls $x,y$ prime to $2q$. The intermediate bank is
$(q^dm+sx)/2^k$. Integrality follows by reducing the composed identity
modulo $2^k$. For the negative sign, $x<C/q^{D-d}<q^dm$ proves
positivity. Coprimalities follow from the two edge equations.

For fixed $d,k$, write
$$
x=x_0+2^kz,\qquad y=y_0-q^{D-d}z.
$$
The product is concave on the positive segment. Thus endpoint
minimization is complete for this single split. It is not complete
when remaining splits also vary; the
[[theory/g1_tower/L8481_endpoint_tree_completeness/_index|fixed-exponent counterexample]]
makes that distinction exact.

More generally, set
$$
p_i=\frac{q^{D_0+\cdots+D_{i-1}}}{2^{K_0+\cdots+K_{i-1}}},
\qquad y_i=m_i/p_i.
$$
Then
$$
y_{i+1}-y_i=\frac{sC_i}{q^{D_i}p_i}.
$$
The $y_i$ are ordered points on specified rational grids, increasing
for $s=1$ and decreasing for $s=-1$. For fixed exponents, the toll
product is a fixed factor times the product of the gap magnitudes.
Discarding these integer grids discards the arithmetic problem.

## Large tolls cannot be removed

For a native positive edge,
$$
.99K-\log_2C-.01(\log_2n-\log_2m)
 =K-\log_2C-.01\log_2(3^D+C/m).
$$
This telescopes on every cycle. However,
$C=(-3^Dm\bmod2^K)$ requires $C<2^K$. The self-loop
$4\cdot5=3\cdot5+5$ violates that hypothesis; multiplying its banks
and toll by powers of $5$ makes the discrepancy unbounded.
Likewise $16=3+13$ refutes the ternary least-residue description
unless $C<3^D$.

The unconditional dual identity is
$$
.99N-\tau
 =\sum_i\left[.99D_i\log_2 3-\log_2C_i
     +.99\log_2\left(1+\frac{C_i}{3^{D_i}m_i}\right)\right].
$$
Since $\log_2(1+C/(3^Dm))\le1+\log_2C$, it implies
$.99N-\tau\le .99D\log_2 3+.99t$.
Unbounded means therefore require unbounded average $D$ as well as
unbounded average $K$.

## Common-power lift

Raising the two sides of a positive edge to a common integer power
$r$ changes its toll from $C=x-y$ to
$C_r=C\sum_{j=0}^{r-1}x^{r-1-j}y^j$, where
$x=2^Kn$ and $y=q^Dm$. The term $x^{r-1}$ gives
$$
\log_2 C_r\ge\log_2 C+(r-1)(K+\log_2n).
$$
For a native cycle this yields
$$
\mu_r\le\mu-(r-1)\left(\frac{N}{100t}
                     +\frac{\sum_i\log_2m_i}{t}\right).
$$
Its fixed-period mean decreases. Splitting the lifted toll can change
the period and is outside this inequality's conclusion; it must be
charged with its entire new toll product.
