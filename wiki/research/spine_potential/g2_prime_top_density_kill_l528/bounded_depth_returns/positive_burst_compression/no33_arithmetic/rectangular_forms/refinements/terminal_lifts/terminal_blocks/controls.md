---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/terminal_blocks/controls
title: "Alternative certificates, formal limits and controls"
desc: "The evaluated-pair identity survives, while arbitrary binary words need not admit a fixed finite q-difference system."
tags: []
sources: []
created: 2026-10-28T08:15:24Z
updated: 2026-10-28T08:15:24Z
---

# Alternative certificates, formal limits and controls

***

## A finite evaluated-pair certificate

For two local relations $r,r'$, put $\Delta=P_rQ_{r'}-P_{r'}Q_r$ and
$t=q^Mz$, $T=54n+7$. Cancellation of $Q_rQ_{r'}F$ gives

$$\Delta(z)=z^{M+n+1}q^{\binom M2+C_M+M(n+1)}
 \sum_{i=0}^{n-1}E_it^i,$$

$$E_i=\sum_{k=0}^i
 (r_km_{n+1+i-k}(r')-r'_km_{n+1+i-k}(r)).$$

The determinant polynomial has degree at most $M+2n$ and vanishes through
$M+n$, proving the finite truncation. A unique minimum of
$v_2(E_i)+iT$ gives evaluated rank two. This certifies a supplied pair;
it does not produce a small pair. The weighted single-vector criterion
provides a distinct sufficient condition.

## Why direct Gaussian inheritance is insufficient

The exact row recurrence is

$$m_{i+1}(r)=q^i\sum_kq^{-k}r_kq^{u_{i-k}}
 +(q-1)q^i\sum_k\epsilon_{M+i-k}q^{-k}r_kq^{u_{i-k}}.$$

The second term is absent on the zero word. For the Thue--Morse and
period-ten words at $n=4,8,16,32$, its coefficient matrix has rank $n$,
even after subtracting either constant background. Stacking their local
matrix with the zero-word matrix has rank $2n$, so the two kernels intersect
in dimension one. Maximal rank modulo 65537 certifies these assertions over
$\mathbb Q$. An arithmetic map between the two kernels is still possible,
but its height cannot be inferred from inherited directions of bounded
codimension.

There is also a formal binary word admitting no nontrivial rational
finite q-difference equation

$$\sum_{h=0}^r P_h(X)F(q^hX)=P(X),\qquad P_h,P\in\mathbb Q[X].$$

Choose a word in which each finite binary word occurs infinitely often,
for example concatenate all binary words of length one, then two, and so
on. Put $D=\max_h\deg P_h$. For large $j$, divide the coefficient of
$X^j$ by $q^{\binom j2+C_j}$ to obtain

$$\sum_{\ell=-D}^r q^{\ell j}S_\ell(w_j)=0,$$

$$S_\ell(w)=\sum_{k:0\le k+\ell\le r}
 p_{k+\ell,k}q^{k(k+1)/2-(k+\ell)k}q^{-s_k(w)},$$

where $w_j$ is the preceding $D$-bit word and $s_k$ its last-$k$ sum.
Fix $w$ and use its infinitely many occurrences. Multiplication by
$q^{Dj}$ makes a polynomial in the infinitely many distinct values $q^j$,
so every $S_\ell(w)$ vanishes. The functions $q^{-s_k(w)}$, $0\le k\le D$,
are independent: evaluate at the zero word and the $D$ singleton-one words,
subtract the zero row and obtain a triangular determinant
$(q^{-1}-1)^D\ne0$. Hence all $p_{h,k}$ vanish, a contradiction.
Rational functions in $X$ reduce to this case by clearing their polynomial
denominators. This is a formal-word obstruction, not an ordinary integer
orbit or an obstruction to nonstationary constructions.

The parameter in
[[../library/vaananen_wallisser_1989_tschakaloff_independence/satz|the published p-adic Tschakaloff statement]]
for $Q=9/8$, $p=2$ is
$\gamma=1-\log8/\log9$, approximately 0.053605. It is below
$(3-\sqrt5)/2$ and below $\Gamma(9,0)$, but above $\Gamma(10,0)$
in that statement. This is consistent with the separately derived
period-nine result L4475. A real-place logarithmic ratio cannot replace
this parameter. This is a statement-level scope comparison, not an
import of the source's unexamined proof or a premise for arbitrary words.

## Controls and original integrality

All local graph, weighted-tail and parity calculations transport to $q=8/25$.
The complete consumer distinguishes multipliers through
$2^{524}>3^{330}$ but $2^{524}<5^{330}$. Its multiplier-five paid
leading coefficient is negative, so the same budget excludes no such source.

Exact shortcut cycles retained by the evidence are

- $3x-1$: $(1)$, $(5,7,10)$,
  $(17,25,37,55,82,41,61,91,136,68,34)$;
- $5x+1$: $(1,3,8,4,2)$, $(13,33,83,208,104,52,26)$,
  $(17,43,108,54,27,68,34)$.

Their bounded periodic schedules lie outside growing binary ramps.
Reflection changes the original source from $1+b_0$ to $1-b_0$.
The positive ordinary integer is used at the same-source series identity
and at the final nonzero-integer size/divisibility contradiction. A formal
word, a changing set of finite prefixes or a real convergence statement
cannot substitute for that input.
