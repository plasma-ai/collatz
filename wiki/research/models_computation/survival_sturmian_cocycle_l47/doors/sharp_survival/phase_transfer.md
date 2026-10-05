---
name: research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/phase_transfer
desc: |
  Exact first-crossing transform between the length and weight phase
  profiles. Reversing the phase requires left limits and ceiling crossing
  lengths; the empty seed accounts for a separate half-mass correction.
tags: []
sources: []
created: 2026-09-15T09:55:00Z
updated: 2026-09-15T09:55:00Z
---

# research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/phase_transfer

***

Use the counts, empty conventions and author standing of the
[[research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/_index|sharp-survival argument]].
Put

$$
\lambda=1/\beta,\quad v=1-\beta,\quad
r=2^{H(\beta)},\quad R=r^{1/\beta},\quad
\rho=r/2,\quad \chi=\rho^{1/\beta},\quad
g=(2\pi\beta v)^{-1/2}.
$$

Here $1/2<\beta<1$ is irrational, so $0<\rho,\chi<1$.
The functions $\Phi_N,\Phi_W$ are the specific periodic,
right-continuous profiles in [fluctuations.md](fluctuations.md).
Write $f(x-)$ for the left limit of a periodic function, including
its circular left limit at an integer.

**Author theorem.** For every $0\le t<1$, set $\delta=1-t$.
Then

$$
\boxed{\displaystyle
\Phi_N(t)=\frac1{R\beta^{3/2}}
\sum_{j\ge0}R^{\delta+j}
2^{-\lceil\lambda(\delta+j)\rceil}
\Phi_W\bigl(\lambda(\delta+j-1)-\bigr).}                 \tag{1}
$$

The sum converges uniformly. Both the ceiling and the left limit are
essential at the exceptional phases. Thus the weight and length
profiles are linked by an exact positive transform, with specified
values at every jump. This is stronger than a conversion of their
two-sided orders or an identity only at continuity phases.

## The finite first-crossing identity

Put $t_d=\lceil\lambda d\rceil$, $d\ge1$, and
$\nu(k)=\lfloor\beta k\rfloor+1$. A first failure after a first bit 1
has some weight $d$, occurs at length $t_d$, and ends in zero.
The [crossing bijection](renewal_profiles.md) gives its count

$$
X_d=G_\beta(t_d-1,d)=W_\beta(d-1),\qquad d\ge1.          \tag{2}
$$

It appends 1 and enough zeros to a positive word of weight $d-1$;
deleting the last 1 and its terminal zero block is the inverse.
The formal convention $W_\beta(0)=1$ includes the word 10 at $d=1$.
This differs from the source's nonempty weight count at zero, as
recorded in the
[[../library/hikawa_2026_parity_vector_structures/_index|Hikawa convention account, with its exact-version limitation]].

At each length $j\ge2$, the loss $2N_\beta(j-1)-N_\beta(j)$ is
$X_d$ if $j=t_d$ and zero otherwise. For $K>k\ge1$ this gives

$$
\frac{N_\beta(k)}{2^k}
=\frac{N_\beta(K)}{2^K}
+\sum_{k<t_d\le K}2^{-t_d}W_\beta(d-1).                  \tag{3}
$$

The sharp order, or just the entropy upper bound, makes the terminal
remainder tend to zero. Since $t_d>k$ is equivalent to $d\ge\nu(k)$,

$$
N_\beta(k)=2^k\sum_{d\ge\nu(k)}2^{-t_d}W_\beta(d-1),
\qquad k\ge1.                                            \tag{4}
$$

In particular, the $k=1$ case says

$$
\sum_{d\ge1}2^{-t_d}W_\beta(d-1)=\frac12.                 \tag{5}
$$

The missing half consists of the word 0, which fails at the first
letter. Equation (4) does not extend to $k=0$ with $N_\beta(0)=1$.
No loss or empty-word exception is hidden in the normalization below.

## Normalize before passing to phases

For $s\ge1$ write
$\widehat W_s=s^{3/2}W_\beta(s)/R^s$, and put
$\delta_k=\nu(k)-\beta k\in(0,1)$.
Substitute $d=\nu(k)+j$ into (4). Since
$t_d=k+\lceil\lambda(\delta_k+j)\rceil$, the exact identity is

$$
\frac{k^{3/2}N_\beta(k)}{r^k}
=\frac1R\sum_{j\ge0}
\left(\frac{k}{\nu(k)+j-1}\right)^{3/2}
R^{\delta_k+j}2^{-\lceil\lambda(\delta_k+j)\rceil}
\widehat W_{\nu(k)+j-1},\qquad k\ge2.                    \tag{6}
$$

Here every weight subscript is positive. The phase of the last factor
is exactly
$\lambda(\nu(k)+j-1)\equiv\lambda(\delta_k+j-1)\pmod1$.
For these actual phases $\lambda(\delta_k+j)$ is never an integer.

Define the following auxiliary function for $0\le\delta\le1$:

$$
F(\delta)=\frac1{R\beta^{3/2}}
\sum_{j\ge0}R^{\delta+j}
2^{-\lfloor\lambda(\delta+j)\rfloor-1}
\Phi_W\bigl(\lambda(\delta+j-1)\bigr).                    \tag{7}
$$

The coefficient in each summand lies between
$\chi^{\delta+j}/2$ and $\chi^{\delta+j}$ before the fixed
prefactor. Thus the series and its tails are uniformly controlled by
a geometric series. Each summand is right-continuous in $\delta$ and
has bounded variation on $[0,1]$. Their variation bounds are summable:
composition traverses at most three period pieces of the weight profile, and
the smooth factor and the finitely many floor jumps have bounds
independent of $j$ after extracting $\chi^j$.
Consequently $F$ is right-continuous with one-sided limits.

The weight asymptotic has a uniform $O(s^{-1/2})$ error. Also, uniformly
in $j\ge0$ and $k\ge2$, after enlarging constants at small $k$,

$$
\left|\left(\frac{k}{\nu(k)+j-1}\right)^{3/2}
-\beta^{-3/2}\right|\le C\frac{j+1}{k}.
$$

For large $k$ this follows by the mean value theorem on
$s\ge\beta k/2$; the remaining lengths have positive denominators.
Summing these errors with the geometric weight in (6) gives

$$
\frac{k^{3/2}N_\beta(k)}{r^k}
=F(\delta_k)+O(k^{-1/2}).                                  \tag{8}
$$

This justifies passage through the infinite sum. It does not yet
identify the chosen values of either profile at jumps.

## Reverse the one-sided convention too

Let $H(\delta)=\Phi_N(1-\delta)$ for $0<\delta\le1$.
The length asymptotic and (8) show
$H(\delta_k)-F(\delta_k)=O(k^{-1/2})$ on a dense irrational orbit.
At any point where both functions are continuous, choose a subsequence
of that orbit approaching it. This proves equality there.
The common continuity points are dense, since both functions have
bounded variation and hence at most countably many discontinuities.

The function $H$ is left-continuous in $\delta$, whereas $F$ is
right-continuous. Taking limits from below through common continuity
points therefore proves

$$
\Phi_N(1-\delta)=F(\delta-),\qquad0<\delta\le1.           \tag{9}
$$

Uniform convergence permits the left limit to enter (7). For any real
$x$, the left limit of $2^{-\lfloor x\rfloor-1}$ is
$2^{-\lceil x\rceil}$. The left limit of the other factor is the
left limit of $\Phi_W$, since its argument increases with $\delta$.
Equation (9) is therefore exactly (1).

The natural values in (7) instead satisfy

$$
F(1-t)=\Phi_N(t-),\qquad0<t<1.                            \tag{10}
$$

At the circular endpoint the correction is different:

$$
F(1)=\Phi_N(0)+\frac g2.                                  \tag{11}
$$

To check (11), every weight argument in (7) at $\delta=1$ is
$\lambda j$, the jump of its $j$th weight summand. No floor factor
jumps there. The weight jump is
$\beta(2\pi v)^{-1/2}W_\beta(j)/R^j$.
The resulting total jump of $F$ is exactly
$g\sum_{j\ge0}2^{-t_{j+1}}W_\beta(j)=g/2$ by (5).
Its left limit is $\Phi_N(0)$ by (9).

For an interior length jump $t=\{\beta s\}$, $s\ge1$, (10) and
the length jump formula give

$$
F(1-t)-\Phi_N(t)=g\frac{N_\beta(s)}{r^s}.                 \tag{12}
$$

At all other interior phases the difference is zero. In particular,
at the actual observation phase $t=\{\beta k\}$ the discrepancy is
$O(k^{-3/2})$, smaller than the $O(k^{-1/2})$ error in (8).
Thus the asymptotic along integer lengths alone does not select between
these two one-sided profile values. The exact series and (1) do.

### Cancellation of apparent crossing jumps

There is a useful direct check on the ceiling convention. At
$\delta=\{\beta\ell\}$, $\ell\ge1$, set
$m=\lfloor\beta\ell\rfloor$. The $j=m$ floor factor in (7)
jumps. The renewal formula gives
$\Phi_W(-\lambda)=R\beta^{3/2}g$, so that jump contributes
$-g\rho^\ell/2$.

The weight factors with $j=m+1+d$, $d\ge0$, jump at the same
phase. Their total contribution is

$$
g\rho^\ell\sum_{d\ge0}2^{-t_{d+1}}W_\beta(d)
=\frac g2\rho^\ell.
$$

They cancel exactly. These phases are not jumps of the length profile:
otherwise irrationality would give $\beta(\ell+s)\in\mathbb Z$
for some $s\ge0$. Ignoring either the rounding jump or the full
future-loss mass would create a spurious discontinuity.

## What the transform supplies

The [conditional first-failure law](residual_life.md) interprets each
positive summand in (1) as a limiting first-crossing probability, after
division by $\Phi_N(t)$. This gives a precise consequence of the
length/weight dictionary, including its boundary values.

These formulas concern coefficient-surviving words. They do not contain
the affine carry or the integer residue of a word. The
[arithmetic interface](arithmetic.md) remains necessary to interpret
actual descent. All conclusions here are author-recorded; the finite
evidence checks exact losses, empty mass and jump-cancellation inputs,
while the uniform asymptotic and one-sided arguments are analytic.
