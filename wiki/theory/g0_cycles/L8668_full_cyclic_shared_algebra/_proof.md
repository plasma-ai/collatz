---
name: theory/g0_cycles/L8668_full_cyclic_shared_algebra/_proof
desc: Coefficient telescoping, odd-denominator integrality, and the exact loss under noncoprime field projection.
created: 2026-10-28T08:32:06Z
updated: 2026-10-28T08:32:06Z
---

# theory/g0_cycles/L8668_full_cyclic_shared_algebra/_proof

The coefficient of $z^{K-1-j}$ in $(z-m)Q$ is
$2^{S_j}(2^{e_j}x_{j+1}-mx_j)=c2^{S_j}$, with cyclic wrap using
$z^K=2^E$. For a path, that wrap contributes the extra constant
$2^E(x_0-x_K)$.

Composing the affine rows gives $D_mx_0=cC_m$, and rotating gives the
other values with denominators dividing the same odd $D_m$. The displayed
basis coordinates of $Q$ are $2^{S_j}x_j$. They are dyadic iff the
$x_j$ are integers, since those values have odd denominators. This is
integrality of the same shared values, not a separately integral matching.

Evaluation $z=m$ gives
$A/(z-m)=\mathbb Z[1/2]/(m^K-2^E)=\mathbb Z/|D_m|\mathbb Z$,
and $P(m)=C_m$. Multiplication by $\beta$ is invertible in
$\mathbb Q[z]/(z^K-2^E)$ because $D_m\ne0$. Thus $D_m\mid cC_m$
iff $cP\in\beta A$ iff the unique $Q$ lies in $A$.

For $\gcd(K,E)=1$, choose integers $a,b$ with $aK+bE=1$.
Both $z$ and $\alpha$ are units over $\mathbb Z[1/2]$,
and $\alpha=2^az^b$ supplies the inverse of $z=\alpha^E$.
The degree of $\mathbb Q(\alpha^E)$ is $K/g$ for $g=\gcd(K,E)$:
write $K=gk,E=ge$, so $\alpha^E=(2^{1/k})^e$ and
$\gcd(k,e)=1$ recovers $2^{1/k}$. Eisenstein gives degree $k$.
For $g>1$ the image therefore has smaller rank. Each conjugate of
$2^{e/k}$ occurs $g$ times in the $K$-dimensional field norm, giving
$|N(\alpha^E-m)|=|2^e-m^k|^g$.

The primitive word $(1,1,1,1,1,5)$ has $D=295,C=665$ and unit values
$(133,229,373,589,913,1399)/59$. Its projected shared-value element
$\sum_jx_j\alpha^{-(jE-KS_j)}$ has coordinates
$(19/4,0,31/8,0,49/16,0)$. They are dyadic although the original
values are not integral. The projected norm 25 therefore cannot replace
the full denominator 295. All native signed and changed-forcing rows
satisfy the original identity with their own $m,c$.
