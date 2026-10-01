---
name: research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/fluctuations
desc: |
  Explicit phase profiles for normalized length and weight survival counts,
  with O(k^(-1/2)) errors and controlled truncation tails. The bounded
  profiles have nonzero jumps, so neither normalization has a constant
  asymptotic prefactor.
tags: []
sources: []
created: 2026-09-15T06:53:01Z
updated: 2026-09-15T06:53:01Z
---

# research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/fluctuations

***

The notation and author standing are those of the
[[research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/_index|sharp-order argument]].
In particular $1/2<\beta<1$ is irrational,
$q=(1-\beta)/\beta$, $r=2^{H(\beta)}$, and $R=r^{1/\beta}$.
This page proves a refinement; a fixed constant prefactor would lose real
endpoint information.

## A convolution lemma that preserves oscillations

Let $p>1$, $a_0=0$, $0\le a_n\le Cn^{-p}$ for $n\ge1$, and suppose

$$
a_n=n^{-p}b_n+o(n^{-p}),
$$

where $(b_n)_{n\in\mathbb Z}$ is bounded. Its values at nonpositive
indices may be chosen arbitrarily subject to boundedness. Define
$c_n=[z^n]\exp(\sum_{j\ge1}a_jz^j)$. Then

$$
n^pc_n-\sum_{s\ge0}c_sb_{n-s}\longrightarrow0.               \tag{1}
$$

The series is absolutely convergent, since
$\sum c_s=\exp(\sum a_j)<\infty$. No assumption that
$b_{n-s}/b_n$ tends to one is made.

**Proof.** For a fixed positive integer $\ell$, consider a composition
$n=i_1+\cdots+i_\ell$ with all $i_j\ge1$. Fix $M$ and take $n>2M$.
There can be at most one coordinate at least $n-M$. Its contribution to
$a^{*\ell}_n$ is exactly

$$
\ell\sum_{s=0}^M a^{*(\ell-1)}_s a_{n-s}.
$$

In the remaining compositions a largest coordinate is at least $n/\ell$,
and the sum of the others exceeds $M$. Choosing a largest coordinate
(overcounting is harmless) bounds the remainder, after multiplication by
$n^p$, by

$$
C\ell^{p+1}\sum_{s>M}a^{*(\ell-1)}_s.
$$

For fixed $\ell$ this tends to zero with $M$, because $a$ is summable.
For each fixed $s$, $n^pa_{n-s}-b_{n-s}\to0$: the ratio
$(n/(n-s))^p$ tends to one and $b$ is bounded. First let $n$ tend to
infinity with $M$ fixed, and then let $M$ tend to infinity. The bounded
tail of $b$ gives

$$
n^pa^{*\ell}_n
-\ell\sum_{s\ge0}a^{*(\ell-1)}_sb_{n-s}\longrightarrow0.
                                                                    \tag{2}
$$

Use $a^{*0}_s=1$ at $s=0$ and zero elsewhere. The coefficient bound in
the sharp-order argument gives
$n^pa^{*\ell}_n\le C^\ell K_p^{\ell-1}$, uniformly in $n$.
The second term in (2) is bounded in modulus by
$\ell\|b\|_\infty(\sum a_j)^{\ell-1}$. After division by $\ell!$ both
bounds are summable in $\ell$. Thus one may sum (2), first over finitely
many $\ell$ and then over the uniformly bounded tail. Absolute convergence
allows the sum over $s$ to be interchanged, producing (1).

### A rate when the input remainder is uniform

For the expansions used here, $p=3/2$ and the input error is
$O(n^{-5/2})$. In that case the conclusion improves to

$$
n^{3/2}c_n=\sum_{s\ge0}c_sb_{n-s}+O(n^{-1/2}).             \tag{2a}
$$

Here is a direct bound. Suppose $a_n\le A n^{-3/2}$,
$c_n\le K n^{-3/2}$ for $n\ge1$, $\sum c_n\le S$,
$|b_j|\le B$ for all integer $j$, and
$|n^{3/2}a_n-b_n|\le D/n$. Then, for $n\ge2$,

$$
\left|n^{3/2}c_n-\sum_{s\ge0}c_sb_{n-s}\right|
\le\frac{(4A+6B)K}{\sqrt n}+\frac{3DS}{n}.                \tag{2b}
$$

Indeed the coefficient recurrence gives exactly

$$
n^{3/2}c_n=
\sum_{s=0}^{n-1}c_s\sqrt{\frac n{n-s}}\,
\bigl((n-s)^{3/2}a_{n-s}\bigr).
$$

For $s\le n/2$, the square-root factor differs from one by at most
$\sqrt2 s/n$. Since $\sum_{1\le s\le n/2}s c_s\le K\sqrt{2n}$,
the resulting contribution is at most $2BK/\sqrt n$; the input
remainder contributes at most $2\sqrt2 DS/n<3DS/n$.
For $n/2<s<n$, use $c_s\le K s^{-3/2}$ and
$a_{n-s}\le A(n-s)^{-3/2}$ directly. This part of the recurrence
is at most $4AK/\sqrt n$. Finally, the omitted profile tail is at
most $B\sum_{s>n/2}c_s\le4BK/\sqrt n$: for $n\ge2$,
$\lfloor n/2\rfloor\ge n/3$, and the integral tail is
$2BK/\sqrt{\lfloor n/2\rfloor}<4BK/\sqrt n$.
These estimates prove (2b) without imposing regularity on $b_j$.

The uniform Stirling remainders in the sharp-order argument supply $D$,
and its coefficient bounds supply $K,S$. At $\beta=\log_3 2$ the
[effective bounds](effective_bounds.md) give $K=32,S=8,A=B=2$ for
the length profile, so (2b) is at most
$640/\sqrt n+24D/n$. A numerical value for the Stirling remainder
constant $D$ is not certified here.

Truncating the profile sum after $s=M$ adds at most $2BK/\sqrt M$
for $M\ge1$. Thus a finite profile approximation has separate and
controlled errors from the observation length and from truncation.

## Length profile

Write $c_s=N_\beta(s)/r^s$, and define the periodic function
$h_N(x)=q^{1-\{x\}}$, including $h_N(0)=q$. Let

$$
\Phi_N(x)=A_N\sum_{s\ge0}c_s h_N(x-\beta s),\qquad
A_N=\frac1{(1-q)\sqrt{2\pi\beta(1-\beta)}}.
$$

The series converges uniformly. The sharp-order page's binomial expansion
has $a_k=B_k/(kr^k)=k^{-3/2}A_Nh_N(\beta k)+O(k^{-5/2})$.
The lemma therefore gives the asymptotic along the full integer sequence

$$
\boxed{\displaystyle
\frac{k^{3/2}N_\beta(k)}{r^k}=\Phi_N(\beta k)+O(k^{-1/2}).}  \tag{3}
$$

Both the error statement and the uniform convergence of the profile are
proved; this is not a fit to a subsequence. If
$C_N=\sum_{s\ge0}c_s$, then
$A_NqC_N\le\Phi_N(x)\le A_NC_N$.

Each summand is right-continuous, has one-sided limits, and has bounded
variation on the circle. The total variation bounds are summable, so the
same properties hold for $\Phi_N$. At $x=\{\beta s\}$ only the $s$th
summand has a jump: irrationality keeps all these phases distinct, and the
uniformly convergent sum of the other summands is continuous there. Thus

$$
\Phi_N(\beta s+)-\Phi_N(\beta s-)
=-A_N(1-q)c_s.                                               \tag{4}
$$

In particular the jump at zero is
$-1/\sqrt{2\pi\beta(1-\beta)}$. The irrational rotation $\{\beta k\}$
has subsequences approaching zero from either side. Equations (3) and
(4), with the one-sided limits, show that the normalized counts have
two distinct subsequential limits. There is no constant $C$ for which
$N_\beta(k)\sim Ck^{-3/2}r^k$.

## Weight profile

Write $v_s=W_\beta(s)/R^s$ and
$h_W(x)=(1-\beta)^{\{x\}}$, with $h_W(0)=1$. Define

$$
\Phi_W(x)=A_W\sum_{s\ge0}v_s h_W(x-s/\beta),\qquad
A_W=\frac1{\sqrt{2\pi(1-\beta)}}.
$$

The same argument applied to the weight generating identity gives

$$
\boxed{\displaystyle
\frac{d^{3/2}W_\beta(d)}{R^d}=\Phi_W(d/\beta)+O(d^{-1/2}).}  \tag{5}
$$

This profile is also uniformly convergent, bounded above and away from
zero, right-continuous, and of bounded variation. Its jump at
$x=\{s/\beta\}$ is $A_W\beta v_s>0$. In particular the jump at zero
is $\beta/\sqrt{2\pi(1-\beta)}$, so the fixed-weight normalization
also has no single limiting constant. The two profiles use different
rotations and different endpoint weights; one is not obtained by replacing
the argument letter in the other.

## Average constants

These bounded-variation profiles are Riemann integrable. Equidistribution
of an irrational rotation, together with the uniform series and the
$O(n^{-1/2})$ errors, gives the Cesaro limits

$$
\lim_{K\to\infty}\frac1K\sum_{k=1}^K
\frac{k^{3/2}N_\beta(k)}{r^k}
=\frac{C_N}{\log(\beta/(1-\beta))\sqrt{2\pi\beta(1-\beta)}},
$$

$$
\lim_{D\to\infty}\frac1D\sum_{d=1}^D
\frac{d^{3/2}W_\beta(d)}{R^d}
=\frac{\beta C_W}{-\log(1-\beta)\sqrt{2\pi(1-\beta)}},
\qquad C_W=\sum_{s\ge0}v_s.
$$

The elementary integrals are
$\int_0^1q^{1-x}\,dx=(1-q)/(-\log q)$ and
$\int_0^1(1-\beta)^x\,dx=\beta/(-\log(1-\beta))$.
The constants $C_N$ and $C_W$ are the convergent exponential sums given
by the two generating identities at their respective exponential radii.

The endpoint phases therefore survive in pointwise counts even though
averaging removes them. Nothing in this argument records the affine
residue attached to a word; that information is supplied separately by
the [arithmetic interface](arithmetic.md).

## A common renewal interpretation

The [renewal profiles](renewal_profiles.md) identify both functions exactly
through one ascending-height renewal measure. The length profile sums its
strict height potential at $1-t+e$ with weights $q^{1-t+e}$; the weight
profile samples its non-strict potential at $\beta\{t+1/\beta\}$.
The proof reproduces the crossing bijection, includes the formal empty
word, and verifies the phase reset using total renewal mass
$U_+(\beta)=1/(1-\beta)$. It preserves every right-continuous value
specified here. The [local toolkit](positive_walk_toolkit.md) also gives
a quantitative approximation to each endpoint probability and to the
whole phase-dependent excess law.

The [first-crossing transform](phase_transfer.md) gives a direct positive
series from $\Phi_W$ to $\Phi_N$, including all jumps. Reversing the phase
also reverses its one-sided convention: the formula uses left limits of
$\Phi_W$ and ceiling crossing times. Its empty-phase correction explains
why a leading asymptotic along integer indices alone does not fix every
chosen profile value.
