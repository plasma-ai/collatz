---
name: theory/models_computation/burst_compression/L4486_terminal_block_parity/_proof
title: "A cofinal terminal-block parity class: proof"
desc: "Convex Toeplitz minors identify the exact first-tail character at orders divisible by three."
tags: []
sources: []
created: 2026-10-28T08:15:24Z
updated: 2026-10-28T08:15:24Z
---

# A cofinal terminal-block parity class: proof

***

## Determinantal image ideals

For any full-row-rank rational matrix $A$ with integral kernel $\Lambda$,
let $\mu$ be the minimum two-adic valuation of its maximal minors.
Let $\mu_k$ be the corresponding minimum after deleting column $k$, and
$\mu_f$ that for the matrix with an additional functional row $f$.
Empty nonzero-minor sets have minimum $+\infty$. Then

$$\min_{r\in\Lambda,r_k\ne0}v_2(r_k)=\mu_k-\mu,\qquad
 \min_{r\in\Lambda,f(r)\ne0}v_2(f(r))=\mu_f-\mu.$$

To see this, take a maximal two-adic pivot. Its free-coordinate graph is
integral over $\mathbb Z_2$. Elementary row operations over $\mathbb Q_2$
reduce the matrix to $[I\ H]$; the additional maximal minors are the
coordinates of the functional restricted to this graph, multiplied by the
pivot determinant. Their least valuation gives the image ideal. Apply this
to $e_k$ or $f$. Clearing rational rows and using integer Smith form shows
$\Lambda\otimes\mathbb Z_2=\ker_{\mathbb Z_2}A$: no odd denominator in the
ordinary lattice is being waived. In particular

$$\alpha=\min_k(3u_{n+1-k}+\mu_k)-\mu,\qquad\beta=\mu_f-\mu.$$

All these minima are attained on some member of any integer basis, by the
nonarchimedean inequality.

## Consecutive minors

The increments of $u$ satisfy
$u_{j+1}-u_j=j+\epsilon_{M+j}$ and
$u_{j+1}-2u_j+u_{j-1}=1+\epsilon_{M+j}-\epsilon_{M+j-1}\in\{0,1,2\}$.
Set $s=u_{h+1}-u_h$ and $B_\ell=u_{h+\ell}-u_h-s\ell\ge0$.
For an $r$-square consecutive block with diagonal offset $h$,

$$\det(q^{u_{h+i-j}})_{0\le i,j<r}
 =q^{ru_h}\det(q^{B_{i-j}})_{0\le i,j<r}.$$

The zero set of $B$ is $\{0,1\}$, $\{0,1,2\}$ or $\{-1,0,1\}$:
two successive zero second differences are impossible for binary increments.
Modulo two the normalized matrix is unit lower triangular or tridiagonal
with all three diagonals one. In the latter case its determinants satisfy
$d_0=d_1=1$, $d_r=d_{r-1}+d_{r-2}$, and vanish exactly for $r=2\pmod3$.
Thus both $r=n$ and $r=n+1$ have normalized determinant a unit.

Convexity gives the Monge inequality: uncrossing an assignment never
increases its exponent sum. In every $n$-column minor on $S$, sorted columns
$k_i\ge c+i-1$ give $i-k_i\le h\le0$. The sequence $u$ is nonincreasing
up to zero, so every assignment costs at least $nu_h$. The first $n$
columns attain valuation $3nu_h$. The same argument for $n+1$ rows gives
$\mu_f=3(n+1)u_h$. Hence $\beta=3u_h$ and the rank is $b$.

Each product of a first-tail entry and a complementary $n$-minor is an
assignment for $n+1$ rows, so its exponent cost is at least $(n+1)u_h$.
For $k=c+n$, the first $n$ columns attain equality. The image-ideal formula
therefore gives $\alpha=3u_h$.

## The actual coordinate character

Use columns $c,\ldots,c+n-1$ as the two-adically maximal pivot. For free
coordinate $c+n$, the augmented-minor quotient has valuation $\beta$ and
odd normalized unit. For free coordinate $c+n+j$, $j\ge1$, its assignment
cost is at least $nu_h+u_{h-j}>(n+1)u_h$, because $h<0$.
All these later normalized coefficients are even. Consequently, on the
actual integer lattice,

$$2^{-\beta}m_{n+1}(r)\equiv r_{c+n}\pmod2.$$

The free-coordinate image over $\mathbb Z_2$ is full, so this character is
nonzero on the integer lattice. If the coordinate is odd, the first-tail
valuation equals $\beta$. Since $\beta\le a(r)\le v_2(m_{n+1}(r))$, its
excess is zero. [[theory/models_computation/burst_compression/L4485_weighted_tail_certificate/_index|The weighted tail criterion]] now gives nonvanishing of the entire remainder.

An odd common denominator $d$ for the tail functional and the full integer
image generator $g=\gcd(d m_{n+1}(\Lambda))$ give the same character
$d m_{n+1}/g\pmod2$. All prime factors of $g$ and all graph denominators
remain in the ordinary lattice. The proof bounds no representative's height.
