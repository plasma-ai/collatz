---
name: theory/g0_cycles/L13114_ordinary_firing_prefix_bound/_proof
desc: "An integral stabilizing script bounds every legal prefix; terminal height at a minimum is too small."
tags: []
sources: []
created: 2026-10-30T07:50:00Z
updated: 2026-10-30T07:50:00Z
---

# theory/g0_cycles/L13114_ordinary_firing_prefix_bound/_proof

***

All indices are cyclic modulo $K$. Put $A=\sum_i e_i$ and
$D=2^A-3^K$. Multiplying the source rows shows $D>0$. In original
coordinates define $(Mu)_i=p_i u_{i+1}-3u_i$. Its inverse is

$$
(M^{-1}B)_i=\frac1D\sum_{j=0}^{K-1}
  3^{K-1-j}2^{\sum_{r=0}^{j-1}e_{i+r}}B_{i+j}.
$$

It has strictly positive entries. The shift $v_i=u_{i+1}$ gives
$Lv=Mu$, so $L^{-1}$ also preserves nonnegativity. For the source shift
$y_i=x_{i+1}$, we have $Ly=\mathbf1$.

Let $v=L^{-1}C$ and set

$$z=v-y=L^{-1}(C-\mathbf1).$$

Both $v$ and $y$ are integral, and $C\ge\mathbf1$, so $z$ is a
nonnegative integer vector. Moreover $C-Lz=\mathbf1$, which is stable
because $p_i\ge2$.

Suppose some legal firing prefix first exceeds $z$ at site $i$.
Immediately before that firing its counts satisfy $n_i=z_i$ and
$n_{i-1}\le z_{i-1}$. The current charge there is at most

$$C_i-p_i z_i+3z_{i-1}=1<p_i,$$

contradicting legality. Thus every prefix satisfies $n\le z$, and

$$L^{-1}(C-Ln)=v-n\ge y.$$

This also bounds the total number of legal firings by $\sum_i z_i$,
so every continuation that fires whenever possible eventually stabilizes.
The proof does not require that the stabilizing script $z$ itself be legal.

For a reached charge $C'_i=2^{H_i}-1$, $H_i\ge0$, define
$u_i=(L^{-1}C')_{i-1}$. The proved bound says $u_i\ge x_i$.
When $f_i=e_i+H_{i+1}-H_i\ge1$, the literal candidate is

$$Y_i=\frac{x_i+u_i}{2^{H_i}}.$$

At the minimum phase, $Y_0<m=x_0$ requires $H_0\ge2$.
If $m>1$, then $e_0=1$: otherwise
$x_1=(3m+1)/2^{e_0}\le(3m+1)/4<m$.
For a stable charge, $2^{H_0}-1<p_0=2$, hence $H_0\le1$.
Such a charge cannot lower the minimum.

## Stable-carry decoder and repetition

For any positive rational source satisfying $Mx=\mathbf1$, an integral
carry has stable charge $0\le Mu<p$ exactly when

$$u_{i+1}=\left\lceil\frac{3u_i}{p_i}\right\rceil.$$

Since $M\mathbf1=p-3\mathbf1$, positivity of the inverse gives

$$0\le u\le M^{-1}(p-\mathbf1)=\mathbf1+2x.$$

Thus integer starts from zero through $\lfloor1+2x_0\rfloor$, followed
by the ceiling recurrence and its return test, enumerate all stable
integral carries. The full-word ceiling map is nondecreasing. A
nondecreasing map on the integers has no periodic orbit longer than one:
if its first image is larger or smaller, all subsequent defined images
cannot return to the start. Repeating the source word therefore creates
no new stable-carry period. This statement concerns stable charges only.

## Integrality and controls

The prefix bound uses an actual ordinary integer source in making $z$
integral. On a native rational source, an admitted integral carry need not
give an integral $z$, and the first-overfire argument is unavailable.
The complete native examples in the shared evidence respect this distinction.

Positive $3x-1$ cycles have $2^A<3^K$ and do not satisfy the positive
inverse hypothesis with unit positive forcing. Negative $3x+1$ cycles
violate source positivity. The execution calculus also exists for
$5x+1$, but its nonbase minimum need not have $e_0=1$. Accordingly the
terminal minimum conclusion here does not exclude the multiplier-five
cycles through thirteen or seventeen.
