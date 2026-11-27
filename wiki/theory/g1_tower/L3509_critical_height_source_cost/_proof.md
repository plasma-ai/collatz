---
name: theory/g1_tower/L3509_critical_height_source_cost/_proof
title: "Cheap nonzero source images at critical coefficient height: proof"
desc: Degree twenty supplies paid nonzero images for the critical coefficient growth forced by every divergent positive integer orbit; root separation remains separate.
tags: []
sources: []
created: 2026-10-27T12:05:55Z
updated: 2026-10-27T12:05:55Z
---

# Cheap nonzero source images at critical coefficient height: proof

***

For an odd multiplier $p$, put $q=2/p$ and

$$W_{L,b}(P)=\sum_{i,k}|P_{ik}|2^ip^{L-i}b^k.$$

If $R(z)=p^LP(q,z)\ne0$, write $g>0$ for its full coefficient gcd.
For a certified order $T$ of $R(f(q))$, the primitive paid gain is

$$\mathcal G_b=\frac{2^{T-v_2(g)}g}{W_{L,b}(P)}
=\frac{2^Tg_{\rm odd}}{W_{L,b}(P)}. \tag{1}$$

All evaluations of $f$ in this proof are dyadic; integer coefficients
ensure convergence. Real coefficient sums are used only to bound the
finite source norm. In particular, no real value is identified with an
integer bank.

## Counting complete sources

First take $p=3$, $D=20$, $N=2L$, and use every coefficient of
$A_1,\ldots,A_D$ of degree at most $L$ as an integer variable. Impose

$$[\sum_{k=1}^D A_kf^k]_n=0\quad(L<n\le N). \tag{2}$$

There are $n_0=D(L+1)$ variables and at most $m_0=L$ equations. For
fixed $k\le D$, convolution and the hypothesis give

$$|[f^k]_n|q^n\le(N+1)^{k-1}2^{kE(N)}=2^{o(N)}\quad(n\le N).$$

Thus every integer entry of (2) has absolute value at most
$C_N=(3/2)^N2^{o(N)}$. Among vectors in $\{0,\ldots,H\}^{n_0}$,
each equation takes at most $2n_0C_NH+1$ values. Taking
$H^{n_0-m_0}>(3n_0C_N)^{m_0}$ produces a nonzero difference vector
in the kernel, and hence nonzero polynomials $A_k$ with height

$$\log_2 H\le\left(\frac{2(\log_2 3-1)}{19}+o(1)\right)L
<\left(\frac1{15}+o(1)\right)L. \tag{3}$$

Set $B=[\sum A_kf^k]_{\le L}$ and
$P=\sum A_kz^k-B$. This is a nonzero polynomial and has formal
contact at least $2L+1$. Weighted coefficient sums of each $f^k$
through degree $L$ are $2^{o(L)}$. Also
$\sum_{i=0}^Lq^i\le3$. Consequently the full source, including
every coefficient of $B$, satisfies

$$W_{L,b}(P)\le3^LH2^{o(L)}. \tag{4}$$

The implied sublinear terms may depend on $f$ and the fixed $b$.
Nothing in (2)--(4) prescribes the direction of the evaluated polynomial.

## Removing zero specialization at its full cost

Let $m$ be the largest common power of $3x-2$ in the components of
$P$. Some $A_k$ is nonzero, so its height bound, rather than the
possibly larger unweighted height of $B$, gives $3^m\le H$. Since
$\log_2 3>3/2$, (3) gives

$$m/L\le2/45+o(1)<1/20$$

for large $L$. The
[[theory/g1_tower/L3508_paid_specialization_deflation/_index|paid deflation inequality]] gives an integral quotient $Q$ of ambient degree
$\ell=L-m$, with nonzero image, unchanged formal contact, and

$$W_{\ell,b}(Q)\le\binom Lm6^{-m}W_{L,b}(P). \tag{5}$$

Use $\log_2 3<8/5$ and
$\log_2\binom Lm\le L H_2(1/20)<3L/10$. The last strict entropy
bound is exactly $20^{20}<2^6 19^{19}$. Discarding the favorable
$6^{-m}$ in (5) yields

$$\log_2W_{\ell,b}(Q)\le
\left(\frac85+\frac1{15}+\frac3{10}\right)L+o(L)
=\frac{59}{30}L+o(L).$$

The integral formal residual starts at degree $2L+1$, so its value
at $2/3$ has dyadic order at least $2L+1$. Multiplication by $3^\ell$
does not alter that order. Formula (1) and $g_{\rm odd}\ge1$ prove
the gain bound, including full primitive content. If the residual is
zero, this is a certified lower order, not a finite exact valuation.

## Other odd multipliers

For fixed $p$, fix $c>\log_2p$ and put $N=\lfloor cL\rfloor$.
Use $D$ full coefficient blocks, where $D>c-1$. The same counting
argument gives a height exponent

$$\kappa_D=\frac{c(c-1)\log_2(p/2)}{D-c+1}+o(1).$$

It tends to zero as $D\to\infty$. The weighted cost before division
has exponent at most $\log_2p+\kappa_D$. The common specialization
multiplicity is at most $(\kappa_D/\log_2p+o(1))L$. By L3508, its
additional cost is at most the entropy of this fraction times $L$;
the factor $(2p)^{-m}$ can again be discarded. Both additional exponents
tend to zero. Choose fixed $D$ large enough that their sum is less
than $c-\log_2p$. Formal contact supplies the asserted growing gain.

## The critical bound on one actual orbit

For an odd starting point, write its infinite parity word as
$\prod_{j\ge0}1^{d_j}0^{g_j}$. Put
$S_j=\sum_{i<j}d_i$, $G_j=\sum_{i<j}g_i$, and

$$f(x)=1+\sum_{j\ge1}2^{G_{j-1}}(2^{g_{j-1}}-1)x^{S_j}. \tag{6}$$

On a positive integer orbit tending to infinity, an odd step has
logarithmic increment
$\log_2(p/2)+\log_2(1+e/(px_t))$, and an even step has increment
$-1$. There are infinitely many odd steps, since an eventually even
positive integer orbit cannot diverge. The odd-step errors tend to zero,
so their sum through $S$ odd steps is $o(S)$. Therefore

$$\log_2x_t=\log_2x_0+(\log_2p-1)S-G+o(S).$$

Positivity and integrality give $\log_2x_t\ge0$. At a block boundary,
$G_j\le(\log_2p-1)S_j+o(S_j)$, and the coefficient in (6) is
less than $2^{G_j}$. Hence $\log_2\max(1,|f_n|q^n)=o(n)$ on
the nonzero support. Taking the maximum up to $N$ preserves $o(N)$:
separate any fixed finite initial segment and bound every later term
by $\varepsilon N$.

An initial finite even prefix of length $r$ multiplies the subsequent
series by $2^r$, retaining the original bank. This changes the critical
bound by a constant. The counting proof allowed arbitrary integer $f_0$,
so no restart is required. Other fixed prefixes likewise change neither
the asymptotic bound nor the need to retain their full coefficients.

## Integer ceiling and controls

For completeness, put $Y_j=(p-2)x_j+e$ at the block boundaries.
An odd step multiplies $Y$ by $p/2$, while an even step sends it to
$(Y+e)/2$. A whole block therefore gives

$$\frac{2^{S_j+G_j}}{p^{S_j}}Y_j
=(p-2)x_0+e\left(1+\sum_{i=1}^j
2^{G_{i-1}}(2^{g_{i-1}}-1)(2/p)^{S_i}\right).$$

The left side tends to zero dyadically because $Y_j$ is an integer
and $S_j+G_j$ tends to infinity. This proves
$f(2/p)=-e(p-2)x_0$ for the same positive integer realizing the
whole word. Let $Z=(p-2)x_0$ and use the image $R(-eZ)$. Its full
content remains $g$. If its value is nonzero and $Z\le b$, that
ordinary integer is divisible by $2^T$ and $g_{\rm odd}$ while its
absolute value is at most $W$. Thus every good image must vanish at
the original bank. The theorem asserts that the image polynomial is
nonzero; it does not assert that its value at this bank is nonzero.

The bounded digit series with dyadic value $-7$ in
[[theory/g1_tower/L3511_prescribed_direction_guard/_proof|the prescribed-direction control]] satisfies the critical hypothesis, so it is a direct
counterexample to adding a general root-separation conclusion. Both
offsets and multiplier five obey the same counting and integer-ceiling
arguments. H1 is not used beyond assuming a divergent orbit; an H1-specific
root-separation estimate is still required to prove L527.
