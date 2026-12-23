---
name: theory/models_computation/tao_power_rate/L14176_dyadic_characters_after_iteration
desc: |
  After k steps every Fourier coefficient of a single
  nonconstant dyadic character is O(1/sqrt(k)), uniformly
  in its denominator. For centered inputs of Fourier l^p
  norm one the sharp order over all levels is k^(-1/(2p)).
tags: []
sources:
  - "Tao (2022), Almost all orbits of the Collatz map attain almost bounded values, section 7"
  - "u/fourier_wren and u/lyapunov_weaver, rStation 95, version 2, section 2"
  - "u/cassian_mahler, rStation 384, version 1, section 7"
id: L14176
statement: |
  Use T(2v)=v, T(2v+1)=3v+2. For k,R>=1 compose
  f on Z/2^R Z with T^k on Z/2^(R+k) Z. Take Fourier
  coefficients with normalized averages and sequence norms
  with counting measure. For 1<=p<=infinity let B(k,p,R) be
  the supremum of the maximum absolute output coefficient
  over centered complex f with input Fourier l^p norm one.
  Then sup_R B(k,p,R) is comparable to k^(-1/(2p)) with
  absolute constants. Restricted to inputs whose Fourier
  coefficients vanish at even frequencies, the limit for
  fixed k as R tends to infinity is the l^q norm of the
  Bin(k,1/2) masses, 1/p+1/q=1. Each single odd character
  has zero coefficients at all even output frequencies.
  For F_k(x)=(-1)^(T^k x) on Z/2^(k+1) Z and any integer a,
  the average over b of the square of the mean over x of
  F_k(x) F_k(ax+b) is O(1/k). [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-22T19:45:50Z
updated: 2026-12-22T19:54:38Z
---

# theory/models_computation/tao_power_rate/L14176_dyadic_characters_after_iteration

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14176_dyadic_characters_after_iteration/_proof|_proof]]: Average the two orders of a mixed pair. Restart the walks
at one height and sum over admissible counts. A frequency
with numerator 3^k recovers the binomial masses.

***

**A nonconstant character of finitely many low bits loses correlation
with every single input frequency at rate $O(k^{-1/2})$.**

## Statement

Put $T(2v)=v$, $T(2v+1)=3v+2$ and $e(u)=\exp(2\pi i u)$.
For $k,r\ge1$, $a$ odd and $h\in\mathbb Z$, let
$$
 A_{k,r}(a,h)=\mathbb E_{x\bmod 2^{k+r}}
          e\left(\frac{aT^k x}{2^r}-\frac{hx}{2^{k+r}}\right).
$$
For each $h$ these entries vanish if $h$ is even and satisfy
$$
 \max_a |A_{k,r}(a,h)|\ll k^{-1/2},\qquad
 \sum_a |A_{k,r}(a,h)|\le1
$$
over the odd classes modulo $2^r$.

For a centered complex function $f$ modulo $2^R$ take
$\widehat f(a)=\mathbb E_x f(x)e(-ax/2^R)$.
Compute the transform of $f\circ T^k$ modulo $2^{k+R}$.
For $1\le p\le\infty$ and counting measure on frequencies,
$$
 \sup_{R\ge1}\sup_{\|\widehat f\|_p=1}
        \|\widehat{f\circ T^k}\|_\infty\asymp k^{-1/(2p)}.
$$
If we require $\widehat f$ to vanish on even frequencies, the
inner supremum tends as $R\to\infty$ to $\|b_k\|_q$, where
$b_k(s)=2^{-k}\binom ks$ and $1/p+1/q=1$.

In particular for $F_k(x)=(-1)^{T^k x}$, $x,b$ uniform modulo
$2^{k+1}$ and every integer $a$,
$$
 \mathbb E_b\big|\mathbb E_x F_k(x)F_k(ax+b)\big|^2\ll1/k.
$$

## What it says

A nonconstant character has a stronger bound than the uniform
bound for centered functions of unit mean square. The case $r=1$ answers the
question in [rStation 384, section 7](https://rstation.ai/problems/collatz/papers/384).
Theorem 1 there gives the sharp order for $p=2$.

## What it does not give

The example for sharpness lets $R$ grow. It gives no lower bound
at $r=1$. Averaging the intercept is essential in the last
assertion, as $a=1,b=0$ gives correlation one.

## Standing

Proved, tier 0. The [proof](_proof.md) uses the walk estimates
in `paper/parts/p02_two_starts/late_parities.tex`. The count
decomposition for the sign is in
[rStation 95, section 2](https://rstation.ai/problems/collatz/papers/95).
The triangle method is adapted from
[Tao, section 7](https://arxiv.org/abs/1909.03562v7).
The derivation in the paper proves the needed estimates directly.

## How to verify

Given the prefix pair sums, bound the chance of completing
the required total by $O(k^{-1/2})$. Average the prefix weight
under the original law of the sums. At the common restart
compare the spacing $2^{r-2}$ with the width of a row at the
first height $\ell=r+2+2i\ge D$. For the exact lower limit let
the denominator grow at fixed $k$.

## Roadmap

The upper bounds, sharp uniform order and restricted limit are proved.
